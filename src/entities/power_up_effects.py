"""
Power-up effects module that applies and removes temporary modifications to game entities.
"""

from typing import List
from entities.power_up import PowerUpType


class PowerUpEffects:
    """Handles application and removal of power-up effects on game entities."""
    
    @staticmethod
    def apply_effect(effect_type: PowerUpType, player, balls: List) -> None:
        """Apply a power-up effect to the player and/or balls.
        
        Args:
            effect_type: The type of power-up effect to apply
            player: The player entity
            balls: List of ball entities
        """
        if effect_type == PowerUpType.MULTI_ROPE:
            PowerUpEffects._apply_multi_rope(player)
        elif effect_type == PowerUpType.SPEED_BOOST:
            PowerUpEffects._apply_speed_boost(player)
        elif effect_type == PowerUpType.SHIELD:
            PowerUpEffects._apply_shield(player)
        elif effect_type == PowerUpType.ANCHOR_ROPE:
            PowerUpEffects._apply_anchor_rope(player)
        elif effect_type == PowerUpType.SLOW_TIME:
            PowerUpEffects._apply_slow_time(balls)
        elif effect_type == PowerUpType.FREEZE:
            PowerUpEffects._apply_freeze(balls)
        elif effect_type == PowerUpType.BONUS_SCORE:
            PowerUpEffects._apply_bonus_score(player)
    
    @staticmethod
    def remove_effect(effect_type: PowerUpType, player, balls: List) -> None:
        """Remove a power-up effect from the player and/or balls.
        
        Args:
            effect_type: The type of power-up effect to remove
            player: The player entity
            balls: List of ball entities
        """
        if effect_type == PowerUpType.MULTI_ROPE:
            PowerUpEffects._remove_multi_rope(player)
        elif effect_type == PowerUpType.SPEED_BOOST:
            PowerUpEffects._remove_speed_boost(player)
        elif effect_type == PowerUpType.SHIELD:
            PowerUpEffects._remove_shield(player)
        elif effect_type == PowerUpType.ANCHOR_ROPE:
            PowerUpEffects._remove_anchor_rope(player)
        elif effect_type == PowerUpType.SLOW_TIME:
            PowerUpEffects._remove_slow_time(balls)
        elif effect_type == PowerUpType.FREEZE:
            PowerUpEffects._remove_freeze(balls)
    
    @staticmethod
    def remove_all_effects(player, balls: List) -> None:
        """Remove all active power-up effects from player and balls.
        
        Args:
            player: The player entity
            balls: List of ball entities
        """
        # Remove all player effects
        PowerUpEffects._remove_multi_rope(player)
        PowerUpEffects._remove_speed_boost(player)
        PowerUpEffects._remove_shield(player)
        PowerUpEffects._remove_anchor_rope(player)
        
        # Remove all ball effects
        PowerUpEffects._remove_slow_time(balls)
        PowerUpEffects._remove_freeze(balls)
    
    # Multi-Rope Effect
    @staticmethod
    def _apply_multi_rope(player) -> None:
        """Apply multi-rope effect - increase max ropes to 3."""
        player.max_ropes = 3
    
    @staticmethod
    def _remove_multi_rope(player) -> None:
        """Remove multi-rope effect - restore max ropes to 1."""
        player.max_ropes = 1
    
    # Speed Boost Effect
    @staticmethod
    def _apply_speed_boost(player) -> None:
        """Apply speed boost effect - increase player speed by 50%."""
        player.speed_multiplier = 1.5
    
    @staticmethod
    def _remove_speed_boost(player) -> None:
        """Remove speed boost effect - restore normal speed."""
        player.speed_multiplier = 1.0
    
    # Shield Effect
    @staticmethod
    def _apply_shield(player) -> None:
        """Apply shield effect - make player invincible."""
        player.is_invincible = True
    
    @staticmethod
    def _remove_shield(player) -> None:
        """Remove shield effect - make player vulnerable.
        
        Also cancels any active flash grace period — ensures a clean state
        on level transitions, restarts, or any other forced removal.
        """
        player.is_invincible = False
        player.shield_flash_active = False
        player.shield_flash_timer = 0.0
    
    # Anchor Rope Effect
    @staticmethod
    def _apply_anchor_rope(player) -> None:
        """Apply anchor rope effect - enable rope anchoring."""
        player.anchor_rope = True
    
    @staticmethod
    def _remove_anchor_rope(player) -> None:
        """Remove anchor rope effect - disable rope anchoring."""
        player.anchor_rope = False
    
    # Slow Time Effect
    @staticmethod
    def _apply_slow_time(balls: List) -> None:
        """Apply slow time effect - reduce ball speed to 25%."""
        for ball in balls:
            ball.speed_multiplier = 0.25
    
    @staticmethod
    def _remove_slow_time(balls: List) -> None:
        """Remove slow time effect - restore normal ball speed."""
        for ball in balls:
            ball.speed_multiplier = 1.0
    
    # Freeze Effect
    @staticmethod
    def _apply_freeze(balls: List) -> None:
        """Apply freeze effect - stop all balls and store their velocities."""
        for ball in balls:
            # Store current velocities if not already frozen
            if not ball.frozen:
                ball.stored_velocity_x = ball.velocity["x"]
                ball.stored_velocity_y = ball.velocity["y"]
            
            # Set velocities to zero and mark as frozen
            ball.velocity["x"] = 0
            ball.velocity["y"] = 0
            ball.frozen = True
    
    @staticmethod
    def _apply_bonus_score(player) -> None:
        """Apply bonus score effect - instant points, no duration."""
        # Bonus score power-ups are instant effects that don't modify player state
        # The score is handled by the ScoreManager when the power-up is collected
        # This method exists for consistency with other power-up effects
        pass
    
    @staticmethod
    def _remove_freeze(balls: List) -> None:
        """Remove freeze effect - restore stored ball velocities."""
        for ball in balls:
            if ball.frozen:
                # Restore stored velocities
                ball.velocity["x"] = getattr(ball, 'stored_velocity_x', 0)
                ball.velocity["y"] = getattr(ball, 'stored_velocity_y', 0)
                ball.frozen = False
