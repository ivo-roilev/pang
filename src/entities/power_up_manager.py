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

        Each unlocked type is rolled independently.  If multiple types win their
        roll, the one with the highest unlock_level drops (tiebreak: lowest
        spawn_weight).  Only the active rope mode is excluded from dropping.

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
            # Normal path: independent per-type Bernoulli rolls.
            power_up_type = self._roll_all_types()
            if power_up_type is None:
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
        """Return the set of power-up types that are blocked from dropping.

        A type is blocked if it is currently active as an effect on the player
        OR if an uncollected power-up of that type is already on the field.
        This prevents duplicate drops of any type while one is already present.

        Returns:
            Set of PowerUpType values that should not be rolled this pop
        """
        blocked = set()
        # Block the active rope mode
        if self.rope_effect is not None:
            blocked.add(self.rope_effect)
        # Block all currently active timed effects
        blocked.update(self.timed_effects.keys())
        # Block any type already on the field (dropped but uncollected)
        for pu in self.power_ups:
            if not pu.collected:
                blocked.add(pu.type)
        return blocked

    def _roll_all_types(self) -> Optional[PowerUpType]:
        """Roll independently for every unlocked type; return the single winner.

        Each unlocked, eligible type is evaluated with its own Bernoulli trial
        (random.random() < spawn_weight).  If multiple types win, the one with
        the highest unlock_level drops.  Ties are broken by lowest spawn_weight
        (rarer type takes precedence).  Returns None when no types win.

        Returns:
            The winning PowerUpType, or None if no types rolled a hit
        """
        blocked = self._get_active_types()
        winners = []

        for type_name, cfg in CONFIG["POWER_UP_TYPES"].items():
            if cfg["unlock_level"] > self.current_level:
                continue  # Not yet unlocked
            power_up_type = PowerUpType(type_name)
            if power_up_type in blocked:
                continue  # Active rope mode — skip
            if random.random() < cfg["spawn_weight"]:
                winners.append((power_up_type, cfg["unlock_level"], cfg["spawn_weight"]))

        if not winners:
            return None

        # Pick the winner: highest unlock_level; tiebreak by lowest spawn_weight
        winners.sort(key=lambda w: (-w[1], w[2]))
        return winners[0][0]
    
    def get_power_ups(self) -> List[PowerUp]:
        """Return a copy of all active power-up entities on the field."""
        return self.power_ups.copy()
