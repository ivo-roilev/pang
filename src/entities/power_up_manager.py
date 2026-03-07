"""
Power-up manager that orchestrates the complete power-up lifecycle.

Effect categories (Phase 7 stacking system):
- Rope effects: MULTI_ROPE and ANCHOR_ROPE are mutually exclusive — collecting one
  replaces the other. They are permanent (no timer) until the level ends or
  another rope power-up is collected.
- Timed effects: SPEED_BOOST, SHIELD, SLOW_TIME, FREEZE all stack independently.
  Each has its own timer. Collecting the same type refreshes its timer.

Multiple power-ups can exist on the field simultaneously (no one-at-a-time guard).
"""

import random
import time
from typing import Dict, List, Optional

from config import CONFIG
from entities.power_up import PowerUp, PowerUpType

# Rope effects are mutually exclusive; all others are timed and stack freely.
ROPE_EFFECT_TYPES = {PowerUpType.MULTI_ROPE, PowerUpType.ANCHOR_ROPE}


class PowerUpManager:
    """Manages power-up spawning, collection, effects, and expiration.
    
    State:
        rope_effect: The currently active rope mode (MULTI_ROPE or ANCHOR_ROPE),
                     or None. Only one rope mode can be active at a time.
        timed_effects: Dict mapping each active timed effect type to metadata
                       {start_time, duration}. Effects expire independently.
    """
    
    def __init__(self):
        """Initialize the power-up manager."""
        self.power_ups: List[PowerUp] = []
        self.current_level = 1
        
        # Rope mode: MULTI_ROPE or ANCHOR_ROPE — permanent, no timer
        self.rope_effect: Optional[PowerUpType] = None
        
        # Timed effects that stack independently, each with its own timer
        self.timed_effects: Dict[PowerUpType, dict] = {}
        
        # Effects that expired this frame — drained by game.py to remove entity state
        self._recently_expired: List[PowerUpType] = []
        
    def set_level(self, level: int) -> None:
        """Set the current level for unlock calculations.
        
        Args:
            level: The current game level
        """
        self.current_level = level
    
    def update(self, delta_time: float) -> None:
        """Update all power-ups and handle timed-effect expiration.
        
        Rope effects never expire here — only timed effects are checked.
        Expired effect types are stored in _recently_expired for game.py to drain.
        
        Args:
            delta_time: Time elapsed since last update in seconds
        """
        # Update falling/bobbing power-up entities; remove expired/collected ones
        for power_up in self.power_ups[:]:
            power_up.update(delta_time)
            if power_up.is_expired() or power_up.collected:
                if power_up in self.power_ups:
                    self.power_ups.remove(power_up)
        
        # Check each timed effect for expiration
        now = time.time()
        for effect_type in list(self.timed_effects.keys()):
            entry = self.timed_effects[effect_type]
            if now - entry["start_time"] >= entry["duration"]:
                del self.timed_effects[effect_type]
                self._recently_expired.append(effect_type)
    
    def spawn_from_ball(self, ball_x: float, ball_y: float) -> Optional[PowerUp]:
        """Attempt to spawn a power-up from a destroyed ball.
        
        Different types of power-ups can coexist on the field and as active
        effects simultaneously. However, a given type cannot spawn again while
        an instance of that same type is already on the field (falling or
        resting) or active as an effect on the player.
        
        Args:
            ball_x: X position of the destroyed ball
            ball_y: Y position of the destroyed ball
            
        Returns:
            The spawned power-up if successful, None otherwise
        """
        # Debug override: force a specific power-up type on every ball pop
        forced_type = CONFIG.get("DEBUG_FORCE_POWER_UP")
        if forced_type is not None:
            power_up_type = PowerUpType(forced_type)
        else:
            # Normal path: roll spawn chance and select weighted type.
            # _select_power_up_type already excludes in-play types from the pool.
            if not self._roll_spawn_chance():
                return None
            
            power_up_type = self._select_power_up_type()
            if power_up_type is None:
                return None
        
        # Per-type uniqueness guard: re-roll if this type is already in play
        # (covers both the debug path and any edge cases in the normal path).
        if power_up_type in self._get_active_types():
            # Try to re-roll for a different power-up type
            max_attempts = 3  # Prevent infinite loops
            for attempt in range(max_attempts):
                new_type = self._select_power_up_type()
                if new_type is None:
                    return None  # No other types available
                if new_type not in self._get_active_types():
                    # Found a different type, use it
                    power_up_type = new_type
                    break
            else:
                # All attempts exhausted, no suitable power-up found
                return None
        
        # Add random horizontal offset to avoid stacking on the same spot
        offset_x = random.uniform(-CONFIG["POWER_UP_SPAWN_OFFSET"], CONFIG["POWER_UP_SPAWN_OFFSET"])
        
        power_up = PowerUp(ball_x + offset_x, ball_y, power_up_type)
        self.power_ups.append(power_up)
        
        return power_up
    
    def check_collection(self, player_bounds: tuple) -> Optional[PowerUp]:
        """Check if the player collides with any power-up.
        
        Marks the power-up as collected and returns it. The caller (game.py)
        is responsible for calling activate_effect() to update manager state,
        and PowerUpEffects.apply_effect() to modify entity state.
        
        Args:
            player_bounds: Tuple of (x, y, width, height) for player collision bounds
            
        Returns:
            The collected power-up if any, None otherwise
        """
        player_x, player_y, player_w, player_h = player_bounds
        
        for power_up in self.power_ups:
            if power_up.collected:
                continue
                
            power_up_x, power_up_y, power_up_w, power_up_h = power_up.get_collision_bounds()
            
            # AABB collision detection
            if (player_x < power_up_x + power_up_w and
                player_x + player_w > power_up_x and
                player_y < power_up_y + power_up_h and
                player_y + player_h > power_up_y):
                
                power_up.collect()
                return power_up
        
        return None
    
    def activate_effect(self, power_up_type: PowerUpType) -> Optional[PowerUpType]:
        """Register a newly collected power-up effect.
        
        For rope effects: stores the new rope mode and returns whatever rope mode
        was active before (caller should call PowerUpEffects.remove_effect on it).
        
        For timed effects: adds/refreshes the independent timer; returns None.
        
        Args:
            power_up_type: The type of power-up that was collected
            
        Returns:
            The replaced rope effect type, or None if nothing was replaced
        """
        if power_up_type in ROPE_EFFECT_TYPES:
            # Replace the current rope mode (if any) with the new one
            replaced = self.rope_effect
            self.rope_effect = power_up_type
            return replaced
        else:
            # Timed effect — add or refresh its independent timer
            duration = CONFIG["POWER_UP_TYPES"][power_up_type.value]["duration"]
            if duration:
                self.timed_effects[power_up_type] = {
                    "start_time": time.time(),
                    "duration": duration
                }
            return None
    
    def get_and_clear_expired_effects(self) -> List[PowerUpType]:
        """Return all effects that expired since the last call, then clear the list.
        
        Caller should call PowerUpEffects.remove_effect() for each returned type.
        
        Returns:
            List of expired effect types (may be empty)
        """
        expired = self._recently_expired[:]
        self._recently_expired.clear()
        return expired
    
    def force_expire_effect(self, effect_type: PowerUpType) -> None:
        """Immediately remove a timed effect mid-duration.
        
        Used when an effect is consumed by a gameplay event rather than running
        out of time (e.g. the shield absorbing a ball hit). Unlike normal expiry
        this does NOT add the type to _recently_expired — the caller is responsible
        for calling PowerUpEffects.remove_effect() directly to clean up entity state.
        
        Args:
            effect_type: The timed effect to immediately remove
        """
        if effect_type in self.timed_effects:
            del self.timed_effects[effect_type]
    
    def get_freeze_remaining(self) -> float:
        """Return seconds remaining on the active Freeze effect, or 0.0 if not active."""
        if PowerUpType.FREEZE not in self.timed_effects:
            return 0.0
        entry = self.timed_effects[PowerUpType.FREEZE]
        remaining = entry["duration"] - (time.time() - entry["start_time"])
        return max(0.0, remaining)

    def get_rope_effect(self) -> Optional[PowerUpType]:
        """Return the active rope mode, or None if no rope power-up is active."""
        return self.rope_effect
    
    def get_timed_effects(self) -> Dict[PowerUpType, dict]:
        """Return a snapshot of all active timed effects with their metadata."""
        return dict(self.timed_effects)
    
    def get_effect_progress(self, effect_type: PowerUpType) -> float:
        """Get remaining progress for a timed effect as a 0.0–1.0 ratio.
        
        Returns 1.0 at start (full time remaining), 0.0 when expired.
        Returns 0.0 if the effect is not active.
        
        Args:
            effect_type: The timed effect type to query
        """
        if effect_type not in self.timed_effects:
            return 0.0
        
        entry = self.timed_effects[effect_type]
        elapsed = time.time() - entry["start_time"]
        remaining_ratio = 1.0 - (elapsed / entry["duration"])
        return max(0.0, remaining_ratio)
    
    def should_show_expiry_warning(self, effect_type: PowerUpType) -> bool:
        """Check if the given timed effect is within its expiry warning window.
        
        Args:
            effect_type: The timed effect type to query
            
        Returns:
            True if remaining time is within POWER_UP_EXPIRY_WARNING seconds
        """
        if effect_type not in self.timed_effects:
            return False
        
        entry = self.timed_effects[effect_type]
        elapsed = time.time() - entry["start_time"]
        remaining_time = entry["duration"] - elapsed
        return remaining_time <= CONFIG["POWER_UP_EXPIRY_WARNING"]
    
    def clear_all_power_ups(self) -> None:
        """Clear all power-ups and effects (used on level transitions and game restart)."""
        self.power_ups.clear()
        self.rope_effect = None
        self.timed_effects.clear()
        self._recently_expired.clear()
    
    def _get_active_types(self) -> set:
        """Return the set of power-up types currently in play.
        
        A type is "in play" if it is on the field (falling or resting, not yet
        collected) or currently active as an effect on the player (rope mode or
        timed effect). Used to prevent duplicate spawns of the same type.
        
        Returns:
            Set of PowerUpType values that should not spawn again yet
        """
        active = set()
        # Active rope mode (permanent effect)
        if self.rope_effect is not None:
            active.add(self.rope_effect)
        # Active timed effects
        active.update(self.timed_effects.keys())
        # Entities currently on the field
        for power_up in self.power_ups:
            if not power_up.collected:
                active.add(power_up.type)
        return active

    def _roll_spawn_chance(self) -> bool:
        """Roll for power-up spawn chance based on current level.
        
        Returns:
            True if spawn should occur, False otherwise
        """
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
        
        Types that are already in play (on field or active as an effect) are
        excluded from the pool, preventing duplicate spawns of the same type.
        
        Returns:
            Selected power-up type, or None if no eligible types are available
        """
        active_types = self._get_active_types()
        unlocked_types = []
        weights = []
        
        for type_name, config in CONFIG["POWER_UP_TYPES"].items():
            if config["unlock_level"] <= self.current_level:
                power_up_type = PowerUpType(type_name)
                # Skip types that are already on the field or active as effects
                if power_up_type not in active_types:
                    unlocked_types.append(power_up_type)
                    weights.append(config["spawn_weight"])
        
        if not unlocked_types:
            return None
        
        return random.choices(unlocked_types, weights=weights)[0]
    
    def get_power_ups(self) -> List[PowerUp]:
        """Return a copy of all active power-up entities on the field."""
        return self.power_ups.copy()
