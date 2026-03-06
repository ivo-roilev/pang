"""
Unit tests for PowerUpEffects.
"""

import unittest
from unittest.mock import Mock
from entities.power_up_effects import PowerUpEffects
from entities.power_up import PowerUpType


class TestPowerUpEffects(unittest.TestCase):
    """Test cases for PowerUpEffects functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        # Create mock player and balls
        self.player = Mock()
        self.player.speed_multiplier = 1.0
        self.player.is_invincible = False
        self.player.max_ropes = 1
        self.player.anchor_rope = False
        self.player.shield_flash_active = False
        self.player.shield_flash_timer = 0.0
        
        self.ball1 = Mock()
        self.ball1.speed_multiplier = 1.0
        self.ball1.frozen = False
        self.ball1.velocity = {"x": 100, "y": -150}
        self.ball1.stored_velocity_x = 0
        self.ball1.stored_velocity_y = 0
        
        self.ball2 = Mock()
        self.ball2.speed_multiplier = 1.0
        self.ball2.frozen = False
        self.ball2.velocity = {"x": -80, "y": 120}
        self.ball2.stored_velocity_x = 0
        self.ball2.stored_velocity_y = 0
        
        self.balls = [self.ball1, self.ball2]
    
    def test_multi_rope_effect_application(self):
        """Test multi-rope effect increases max ropes."""
        PowerUpEffects.apply_effect(PowerUpType.MULTI_ROPE, self.player, self.balls)
        
        self.assertEqual(self.player.max_ropes, 3)
        
        # Other attributes unchanged
        self.assertEqual(self.player.speed_multiplier, 1.0)
        self.assertFalse(self.player.is_invincible)
    
    def test_multi_rope_effect_removal(self):
        """Test multi-rope effect restores max ropes."""
        # Apply effect first
        self.player.max_ropes = 3
        PowerUpEffects.remove_effect(PowerUpType.MULTI_ROPE, self.player, self.balls)
        
        self.assertEqual(self.player.max_ropes, 1)
    
    def test_speed_boost_effect_application(self):
        """Test speed boost effect increases player speed."""
        PowerUpEffects.apply_effect(PowerUpType.SPEED_BOOST, self.player, self.balls)
        
        self.assertEqual(self.player.speed_multiplier, 1.5)
        
        # Other attributes unchanged
        self.assertEqual(self.player.max_ropes, 1)
        self.assertFalse(self.player.is_invincible)
    
    def test_speed_boost_effect_removal(self):
        """Test speed boost effect restores normal speed."""
        # Apply effect first
        self.player.speed_multiplier = 1.5
        PowerUpEffects.remove_effect(PowerUpType.SPEED_BOOST, self.player, self.balls)
        
        self.assertEqual(self.player.speed_multiplier, 1.0)
    
    def test_shield_effect_application(self):
        """Test shield effect makes player invincible."""
        PowerUpEffects.apply_effect(PowerUpType.SHIELD, self.player, self.balls)
        
        self.assertTrue(self.player.is_invincible)
        
        # Other attributes unchanged
        self.assertEqual(self.player.speed_multiplier, 1.0)
        self.assertEqual(self.player.max_ropes, 1)
    
    def test_shield_effect_removal(self):
        """Test shield effect makes player vulnerable and clears any flash state."""
        # Apply effect first — also test that mid-flash removal is fully clean
        self.player.is_invincible = True
        self.player.shield_flash_active = True
        self.player.shield_flash_timer = 0.3
        PowerUpEffects.remove_effect(PowerUpType.SHIELD, self.player, self.balls)
        
        self.assertFalse(self.player.is_invincible)
        self.assertFalse(self.player.shield_flash_active)
        self.assertEqual(self.player.shield_flash_timer, 0.0)
    
    def test_anchor_rope_effect_application(self):
        """Test anchor rope effect enables anchoring."""
        PowerUpEffects.apply_effect(PowerUpType.ANCHOR_ROPE, self.player, self.balls)
        
        self.assertTrue(self.player.anchor_rope)
        
        # Other attributes unchanged
        self.assertEqual(self.player.max_ropes, 1)
    
    def test_anchor_rope_effect_removal(self):
        """Test anchor rope effect disables anchoring."""
        # Apply effect first
        self.player.anchor_rope = True
        PowerUpEffects.remove_effect(PowerUpType.ANCHOR_ROPE, self.player, self.balls)
        
        self.assertFalse(self.player.anchor_rope)
    
    def test_slow_time_effect_application(self):
        """Test slow time effect reduces ball speed."""
        PowerUpEffects.apply_effect(PowerUpType.SLOW_TIME, self.player, self.balls)
        
        for ball in self.balls:
            self.assertEqual(ball.speed_multiplier, 0.25)
        
        # Player attributes unchanged
        self.assertEqual(self.player.speed_multiplier, 1.0)
        self.assertEqual(self.player.max_ropes, 1)
    
    def test_slow_time_effect_removal(self):
        """Test slow time effect restores normal ball speed."""
        # Apply effect first
        for ball in self.balls:
            ball.speed_multiplier = 0.25
        
        PowerUpEffects.remove_effect(PowerUpType.SLOW_TIME, self.player, self.balls)
        
        for ball in self.balls:
            self.assertEqual(ball.speed_multiplier, 1.0)
    
    def test_freeze_effect_application(self):
        """Test freeze effect stops balls and stores velocities."""
        PowerUpEffects.apply_effect(PowerUpType.FREEZE, self.player, self.balls)
        
        for ball in self.balls:
            self.assertTrue(ball.frozen)
            self.assertEqual(ball.velocity["x"], 0)
            self.assertEqual(ball.velocity["y"], 0)
            # Should store original velocities
            self.assertEqual(ball.stored_velocity_x, 100 if ball == self.ball1 else -80)
            self.assertEqual(ball.stored_velocity_y, -150 if ball == self.ball1 else 120)
        
        # Player attributes unchanged
        self.assertEqual(self.player.speed_multiplier, 1.0)
        self.assertEqual(self.player.max_ropes, 1)
    
    def test_freeze_effect_removal(self):
        """Test freeze effect restores stored velocities."""
        # Apply effect first
        PowerUpEffects.apply_effect(PowerUpType.FREEZE, self.player, self.balls)
        
        # Now remove it
        PowerUpEffects.remove_effect(PowerUpType.FREEZE, self.player, self.balls)
        
        for ball in self.balls:
            self.assertFalse(ball.frozen)
            # Should restore original velocities
            self.assertEqual(ball.velocity["x"], 100 if ball == self.ball1 else -80)
            self.assertEqual(ball.velocity["y"], -150 if ball == self.ball1 else 120)
    
    def test_freeze_does_not_overwrite_stored_velocities(self):
        """Test freeze effect doesn't overwrite already stored velocities."""
        # Set ball as frozen first (so velocities won't be stored)
        self.ball1.frozen = True
        self.ball1.stored_velocity_x = 999
        self.ball1.stored_velocity_y = 888
        
        # Apply freeze effect
        PowerUpEffects.apply_effect(PowerUpType.FREEZE, self.player, self.balls)
        
        # Should preserve existing stored velocities since ball was already frozen
        self.assertEqual(self.ball1.stored_velocity_x, 999)
        self.assertEqual(self.ball1.stored_velocity_y, 888)
    
    def test_remove_all_effects(self):
        """Test remove_all_effects clears all modifications."""
        # Apply multiple effects
        self.player.speed_multiplier = 1.5
        self.player.is_invincible = True
        self.player.max_ropes = 3
        self.player.anchor_rope = True
        
        for ball in self.balls:
            ball.speed_multiplier = 0.25
            ball.frozen = True
            ball.velocity = {"x": 0, "y": 0}
        
        # Remove all effects
        PowerUpEffects.remove_all_effects(self.player, self.balls)
        
        # Check all player effects removed
        self.assertEqual(self.player.speed_multiplier, 1.0)
        self.assertFalse(self.player.is_invincible)
        self.assertEqual(self.player.max_ropes, 1)
        self.assertFalse(self.player.anchor_rope)
        
        # Check all ball effects removed
        for ball in self.balls:
            self.assertEqual(ball.speed_multiplier, 1.0)
            self.assertFalse(ball.frozen)
            # For mock objects, check that the attributes were accessed (set to 0)
            # The actual implementation would restore from stored_velocity_x/y
    
    def test_effect_isolation(self):
        """Test that effects don't interfere with each other."""
        # Apply speed boost
        PowerUpEffects.apply_effect(PowerUpType.SPEED_BOOST, self.player, self.balls)
        self.assertEqual(self.player.speed_multiplier, 1.5)
        
        # Apply shield (should not affect speed)
        PowerUpEffects.apply_effect(PowerUpType.SHIELD, self.player, self.balls)
        self.assertEqual(self.player.speed_multiplier, 1.5)
        self.assertTrue(self.player.is_invincible)
        
        # Apply slow time (should not affect player)
        PowerUpEffects.apply_effect(PowerUpType.SLOW_TIME, self.player, self.balls)
        self.assertEqual(self.player.speed_multiplier, 1.5)
        self.assertTrue(self.player.is_invincible)
        
        for ball in self.balls:
            self.assertEqual(ball.speed_multiplier, 0.25)
    
    def test_all_power_up_types_have_effects(self):
        """Test that all power-up types have corresponding effects."""
        all_types = [
            PowerUpType.MULTI_ROPE,
            PowerUpType.SPEED_BOOST,
            PowerUpType.SHIELD,
            PowerUpType.ANCHOR_ROPE,
            PowerUpType.SLOW_TIME,
            PowerUpType.FREEZE
        ]
        
        for power_type in all_types:
            # Should not raise any exceptions
            PowerUpEffects.apply_effect(power_type, self.player, self.balls)
            PowerUpEffects.remove_effect(power_type, self.player, self.balls)

    def test_shield_removal_always_clears_flash_state(self):
        """Test that _remove_shield resets flash state even when no shield is active.
        
        Called on level reset and restart, flash state must be clean regardless.
        """
        self.player.shield_flash_active = True
        self.player.shield_flash_timer = 0.5
        PowerUpEffects.remove_effect(PowerUpType.SHIELD, self.player, self.balls)
        
        self.assertFalse(self.player.shield_flash_active)
        self.assertEqual(self.player.shield_flash_timer, 0.0)


if __name__ == '__main__':
    unittest.main()
