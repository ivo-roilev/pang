"""
Power-up manager that orchestrates the complete power-up lifecycle.
"""

import random
import time
from typing import List, Optional

from config import CONFIG
from entities.power_up import PowerUp, PowerUpType


class PowerUpManager:
    """Manages power-up spawning, collection, effects, and expiration."""
    
    def __init__(self):
        """Initialize the power-up manager."""
        self.power_ups: List[PowerUp] = []
        self.current_effect_type: Optional[PowerUpType] = None
        self.current_effect_start_time: Optional[float] = None
        self.current_effect_duration: float = 0.0
        self.current_level = 1
        
    def set_level(self, level: int) -> None:
        """Set the current level for unlock calculations.
        
        Args:
            level: The current game level
        """
        self.current_level = level
    
    def update(self, delta_time: float) -> None:
        """Update all power-ups and handle expiration.
        
        Args:
            delta_time: Time elapsed since last update in seconds
        """
        # Update all power-ups
        for power_up in self.power_ups[:]:
            power_up.update(delta_time)
            
            # Remove expired or collected power-ups
            if power_up.is_expired() or power_up.collected:
                if power_up in self.power_ups:
                    self.power_ups.remove(power_up)
        
        # Check current effect expiration
        if self.current_effect_type is not None:
            if self.current_effect_duration > 0:
                elapsed = time.time() - self.current_effect_start_time
                if elapsed >= self.current_effect_duration:
                    self.remove_current_effect()
    
    def spawn_from_ball(self, ball_x: float, ball_y: float) -> Optional[PowerUp]:
        """Attempt to spawn a power-up from a destroyed ball.
        
        Only one power-up is allowed at a time — either falling, on the ground,
        or active as an effect on the player. Spawn is skipped if any exists.
        
        Args:
            ball_x: X position of the destroyed ball
            ball_y: Y position of the destroyed ball
            
        Returns:
            The spawned power-up if successful, None otherwise
        """
        # Limit: only one power-up at a time (on field or active effect)
        if len(self.power_ups) > 0 or self.current_effect_type is not None:
            return None
        
        # Debug override: force a specific power-up type on every ball pop
        forced_type = CONFIG.get("DEBUG_FORCE_POWER_UP")
        if forced_type is not None:
            power_up_type = PowerUpType(forced_type)
        else:
            # Normal path: roll spawn chance and select weighted type
            if not self._roll_spawn_chance():
                return None
            
            power_up_type = self._select_power_up_type()
            if power_up_type is None:
                return None
        
        # Add random horizontal offset
        offset_x = random.uniform(-CONFIG["POWER_UP_SPAWN_OFFSET"], CONFIG["POWER_UP_SPAWN_OFFSET"])
        
        # Create and add power-up
        power_up = PowerUp(ball_x + offset_x, ball_y, power_up_type)
        self.power_ups.append(power_up)
        
        return power_up
    
    def check_collection(self, player_bounds: tuple) -> Optional[PowerUp]:
        """Check if player collides with any power-up and handle collection.
        
        Args:
            player_bounds: Tuple of (x, y, width, height) for player collision bounds
            
        Returns:
            The collected power-up if any, None otherwise
        """
        player_x, player_y, player_w, player_h = player_bounds
        
        for power_up in self.power_ups:
            if power_up.collected:
                continue
                
            power_up_bounds = power_up.get_collision_bounds()
            power_up_x, power_up_y, power_up_w, power_up_h = power_up_bounds
            
            # AABB collision detection
            if (player_x < power_up_x + power_up_w and
                player_x + player_w > power_up_x and
                player_y < power_up_y + power_up_h and
                player_y + player_h > power_up_y):
                
                # Collect the power-up
                power_up.collect()
                self.activate_effect(power_up.type)
                
                return power_up
        
        return None
    
    def activate_effect(self, power_up_type: PowerUpType) -> None:
        """Activate a power-up effect.
        
        Args:
            power_up_type: The type of power-up to activate
        """
        # Remove current effect if any (non-stacking rule)
        if self.current_effect_type is not None:
            self.remove_current_effect()
        
        # Set new effect
        self.current_effect_type = power_up_type
        self.current_effect_start_time = time.time()
        
        # Get duration from config
        power_up_config = CONFIG["POWER_UP_TYPES"][power_up_type.value]
        self.current_effect_duration = power_up_config["duration"] or 0.0
    
    def remove_current_effect(self) -> None:
        """Remove the current active effect."""
        self.current_effect_type = None
        self.current_effect_start_time = None
        self.current_effect_duration = 0.0
    
    def get_current_effect_progress(self) -> float:
        """Get the progress of the current effect as a ratio.
        
        Returns:
            Progress ratio from 0.0 to 1.0, or 0.0 if no effect is active
        """
        if self.current_effect_type is None or self.current_effect_duration <= 0:
            return 0.0
        
        elapsed = time.time() - self.current_effect_start_time
        progress = min(elapsed / self.current_effect_duration, 1.0)
        return 1.0 - progress  # Return remaining time ratio
    
    def should_show_expiry_warning(self) -> bool:
        """Check if current effect should show expiry warning.
        
        Returns:
            True if in warning period, False otherwise
        """
        if self.current_effect_type is None or self.current_effect_duration <= 0:
            return False
        
        elapsed = time.time() - self.current_effect_start_time
        remaining_time = self.current_effect_duration - elapsed
        return remaining_time <= CONFIG["POWER_UP_EXPIRY_WARNING"]
    
    def clear_all_power_ups(self) -> None:
        """Clear all power-ups and effects (for level transitions)."""
        self.power_ups.clear()
        self.remove_current_effect()
    
    def _roll_spawn_chance(self) -> bool:
        """Roll for power-up spawn chance based on current level.
        
        Returns:
            True if spawn should occur, False otherwise
        """
        # Get spawn rate for current level range
        if self.current_level <= 2:
            spawn_rate = CONFIG["POWER_UP_SPAWN_RATES"]["level_1_2"]
        elif self.current_level <= 5:
            spawn_rate = CONFIG["POWER_UP_SPAWN_RATES"]["level_3_5"]
        elif self.current_level <= 8:
            spawn_rate = CONFIG["POWER_UP_SPAWN_RATES"]["level_6_8"]
        else:
            spawn_rate = CONFIG["POWER_UP_SPAWN_RATES"]["level_9_plus"]
        
        return random.random() < spawn_rate
    
    def _select_power_up_type(self) -> Optional[PowerUpType]:
        """Select a power-up type from unlocked types using weighted random.
        
        Returns:
            Selected power-up type, or None if no types are unlocked
        """
        # Get unlocked power-up types for current level
        unlocked_types = []
        weights = []
        
        for type_name, config in CONFIG["POWER_UP_TYPES"].items():
            if config["unlock_level"] <= self.current_level:
                power_up_type = PowerUpType(type_name)
                unlocked_types.append(power_up_type)
                weights.append(config["spawn_weight"])
        
        if not unlocked_types:
            return None
        
        # Weighted random selection
        return random.choices(unlocked_types, weights=weights)[0]
    
    def get_power_ups(self) -> List[PowerUp]:
        """Get all active power-up entities.
        
        Returns:
            List of power-up entities
        """
        return self.power_ups.copy()
    
    def get_current_effect_type(self) -> Optional[PowerUpType]:
        """Get the currently active effect type.
        
        Returns:
            Current effect type, or None if no effect is active
        """
        return self.current_effect_type
