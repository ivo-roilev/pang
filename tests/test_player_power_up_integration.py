"""
Unit tests for player power-up integration.
"""

import unittest
from unittest.mock import Mock
from src.entities.player import Player
from config import CONFIG


class TestPlayerPowerUpIntegration(unittest.TestCase):
    """Test cases for player power-up integration."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.player = Player(
            x=100,
            y=400,
            width=CONFIG["PLAYER_WIDTH"],
            height=CONFIG["PLAYER_HEIGHT"]
        )
    
    def test_initial_power_up_state(self):
        """Test player starts with default power-up state."""
        self.assertEqual(self.player.speed_multiplier, 1.0)
        self.assertFalse(self.player.is_invincible)
        self.assertEqual(self.player.max_ropes, 1)
        self.assertFalse(self.player.anchor_rope)
        self.assertFalse(self.player.shield_flash_active)
        self.assertEqual(self.player.shield_flash_timer, 0.0)
    
    def test_speed_multiplier_affects_movement(self):
        """Test speed multiplier affects player movement calculation."""
        # Create mock input handler
        input_handler = Mock()
        input_handler.is_left_pressed.return_value = False
        input_handler.is_right_pressed.return_value = True
        
        # Test normal speed
        self.player.speed_multiplier = 1.0
        initial_x = self.player.position["x"]
        self.player.update(0.1, input_handler)
        normal_distance = self.player.position["x"] - initial_x
        
        # Reset position
        self.player.position["x"] = initial_x
        
        # Test boosted speed
        self.player.speed_multiplier = 1.5
        self.player.update(0.1, input_handler)
        boosted_distance = self.player.position["x"] - initial_x
        
        # Boosted distance should be 1.5x normal distance
        self.assertAlmostEqual(boosted_distance, normal_distance * 1.5, places=1)
    
    def test_speed_multiplier_left_movement(self):
        """Test speed multiplier affects left movement."""
        input_handler = Mock()
        input_handler.is_left_pressed.return_value = True
        input_handler.is_right_pressed.return_value = False
        
        # Test boosted speed to the left
        self.player.speed_multiplier = 2.0
        initial_x = self.player.position["x"]
        self.player.update(0.1, input_handler)
        
        # Should move left (negative direction)
        self.assertLess(self.player.position["x"], initial_x)
        
        # Distance should be 2x base speed
        expected_distance = -CONFIG["PLAYER_SPEED"] * 2.0 * 0.1
        actual_distance = self.player.position["x"] - initial_x
        self.assertAlmostEqual(actual_distance, expected_distance, places=1)
    
    def test_no_movement_when_no_input(self):
        """Test player doesn't move when no input regardless of speed multiplier."""
        input_handler = Mock()
        input_handler.is_left_pressed.return_value = False
        input_handler.is_right_pressed.return_value = False
        
        # Set high speed multiplier
        self.player.speed_multiplier = 3.0
        initial_x = self.player.position["x"]
        
        self.player.update(0.1, input_handler)
        
        # Should not have moved
        self.assertEqual(self.player.position["x"], initial_x)
    
    def test_invincibility_flag_functionality(self):
        """Test invincibility flag can be set and unset."""
        # Initially not invincible
        self.assertFalse(self.player.is_invincible)
        
        # Set invincible
        self.player.is_invincible = True
        self.assertTrue(self.player.is_invincible)
        
        # Clear invincibility
        self.player.is_invincible = False
        self.assertFalse(self.player.is_invincible)
    
    def test_max_ropes_limit(self):
        """Test max_ropes can be modified."""
        # Initially 1 rope
        self.assertEqual(self.player.max_ropes, 1)
        
        # Increase to 3 ropes
        self.player.max_ropes = 3
        self.assertEqual(self.player.max_ropes, 3)
        
        # Reset to 1 rope
        self.player.max_ropes = 1
        self.assertEqual(self.player.max_ropes, 1)
    
    def test_anchor_rope_flag(self):
        """Test anchor rope flag functionality."""
        # Initially not anchor
        self.assertFalse(self.player.anchor_rope)
        
        # Set anchor
        self.player.anchor_rope = True
        self.assertTrue(self.player.anchor_rope)
        
        # Clear anchor
        self.player.anchor_rope = False
        self.assertFalse(self.player.anchor_rope)
    
    def test_multiple_power_up_states(self):
        """Test multiple power-up states can be active simultaneously."""
        # Set multiple power-up states
        self.player.speed_multiplier = 1.5
        self.player.is_invincible = True
        self.player.max_ropes = 3
        self.player.anchor_rope = True
        
        # All should be active
        self.assertEqual(self.player.speed_multiplier, 1.5)
        self.assertTrue(self.player.is_invincible)
        self.assertEqual(self.player.max_ropes, 3)
        self.assertTrue(self.player.anchor_rope)
    
    def test_power_up_state_persistence(self):
        """Test power-up states persist across updates."""
        # Set power-up states
        self.player.speed_multiplier = 2.0
        self.player.is_invincible = True
        self.player.max_ropes = 2
        
        # Update player multiple times
        input_handler = Mock()
        input_handler.is_left_pressed.return_value = False
        input_handler.is_right_pressed.return_value = True
        
        for _ in range(10):
            self.player.update(0.1, input_handler)
        
        # States should persist
        self.assertEqual(self.player.speed_multiplier, 2.0)
        self.assertTrue(self.player.is_invincible)
        self.assertEqual(self.player.max_ropes, 2)
    
    def test_player_dimensions_unchanged_by_power_ups(self):
        """Test power-ups don't affect player dimensions."""
        original_width = self.player.dimensions["width"]
        original_height = self.player.dimensions["height"]
        
        # Apply various power-up states
        self.player.speed_multiplier = 3.0
        self.player.is_invincible = True
        self.player.max_ropes = 5
        
        # Dimensions should be unchanged
        self.assertEqual(self.player.dimensions["width"], original_width)
        self.assertEqual(self.player.dimensions["height"], original_height)
    
    def test_speed_multiplier_extreme_values(self):
        """Test speed multiplier with extreme values."""
        input_handler = Mock()
        input_handler.is_left_pressed.return_value = False
        input_handler.is_right_pressed.return_value = True
        
        # Test zero speed multiplier
        self.player.speed_multiplier = 0.0
        initial_x = self.player.position["x"]
        self.player.update(0.1, input_handler)
        self.assertEqual(self.player.position["x"], initial_x)  # No movement
        
        # Reset position
        self.player.position["x"] = initial_x
        
        # Test very high speed multiplier
        self.player.speed_multiplier = 10.0
        self.player.update(0.1, input_handler)
        
        # Should move much faster than normal
        expected_distance = CONFIG["PLAYER_SPEED"] * 10.0 * 0.1
        actual_distance = self.player.position["x"] - initial_x
        self.assertAlmostEqual(actual_distance, expected_distance, places=1)

    def test_shield_flash_timer_advances_on_update(self):
        """Test shield flash timer advances with each update call."""
        input_handler = Mock()
        input_handler.is_left_pressed.return_value = False
        input_handler.is_right_pressed.return_value = False
        
        self.player.shield_flash_active = True
        self.player.shield_flash_timer = 0.0
        
        self.player.update(0.1, input_handler)
        
        self.assertAlmostEqual(self.player.shield_flash_timer, 0.1, places=5)
        self.assertTrue(self.player.shield_flash_active)  # not expired yet

    def test_shield_flash_clears_after_full_duration(self):
        """Test shield flash state clears automatically once duration elapses."""
        input_handler = Mock()
        input_handler.is_left_pressed.return_value = False
        input_handler.is_right_pressed.return_value = False
        
        self.player.shield_flash_active = True
        self.player.shield_flash_timer = 0.0
        
        # Advance past the full flash duration in one step
        self.player.update(CONFIG["SHIELD_FLASH_DURATION"] + 0.01, input_handler)
        
        self.assertFalse(self.player.shield_flash_active)
        self.assertEqual(self.player.shield_flash_timer, 0.0)


if __name__ == '__main__':
    unittest.main()
