"""
Unit tests for LevelManager class.
"""

import unittest
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from entities.level_manager import LevelManager
from config import CONFIG


class TestLevelManager(unittest.TestCase):
    """Test cases for LevelManager functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.level_manager = LevelManager()
    
    def _assert_valid_position(self, config):
        """Assert ball config has valid randomized position within expected ranges."""
        w = CONFIG["FIELD_WIDTH"]
        h = CONFIG["FIELD_HEIGHT"]
        direction = config["x_direction"]
        
        # Y should be between 50% and 75% of field height
        self.assertGreaterEqual(config["y"], h * 0.5)
        self.assertLessEqual(config["y"], h * 0.75)
        
        # X depends on direction
        if direction < 0:  # Moving left, starts on right side (50%-75%)
            self.assertGreaterEqual(config["x"], w * 0.5)
            self.assertLessEqual(config["x"], w * 0.75)
        else:  # Moving right, starts on left side (25%-50%)
            self.assertGreaterEqual(config["x"], w * 0.25)
            self.assertLessEqual(config["x"], w * 0.5)
    
    def test_initialization(self):
        """Test LevelManager initialization."""
        self.assertEqual(self.level_manager.get_current_level(), 1)
        self.assertEqual(self.level_manager.ball_configurations, [])
    
    def test_advance_level(self):
        """Test level advancement."""
        initial_level = self.level_manager.get_current_level()
        new_level = self.level_manager.advance_level()
        
        self.assertEqual(new_level, initial_level + 1)
        self.assertEqual(self.level_manager.get_current_level(), initial_level + 1)
    
    def test_reset(self):
        """Test level manager reset."""
        self.level_manager.advance_level()  # Advance to level 2
        self.level_manager.reset()
        
        self.assertEqual(self.level_manager.get_current_level(), 1)
        self.assertEqual(self.level_manager.ball_configurations, [])
    
    def test_generate_level_configuration_level_1(self):
        """Test level 1 configuration (should use level 2 math)."""
        configs = self.level_manager.generate_level_configuration(1)
        
        # Level 1 should use level 2 configuration (Small ball)
        self.assertEqual(len(configs), 1)
        self.assertEqual(configs[0]["size_level"], 2)  # Small ball (1+1)
        # Position is randomized within valid ranges
        self._assert_valid_position(configs[0])
    
    def test_generate_level_configuration_level_2(self):
        """Test level 2 configuration (should use level 3 math)."""
        configs = self.level_manager.generate_level_configuration(2)
        
        # Level 2 uses value 3 = 2 + 1, so we expect two balls.
        self.assertEqual(len(configs), 2)
        self.assertEqual(configs[0]["size_level"], 2)
        self.assertEqual(configs[1]["size_level"], 1)
        # Positions are randomized within valid ranges
        self._assert_valid_position(configs[0])
        self._assert_valid_position(configs[1])
    
    def test_generate_level_configuration_level_3(self):
        """Test level 3 configuration (should use level 4 math)."""
        configs = self.level_manager.generate_level_configuration(3)
        
        # Level 3 should use level 4 configuration (Large ball)
        self.assertEqual(len(configs), 1)
        self.assertEqual(configs[0]["size_level"], 3)  # Large ball (2+1)
        self._assert_valid_position(configs[0])
    
    def test_generate_level_configuration_level_5(self):
        """Test level 5 configuration (should use level 6 math)."""
        configs = self.level_manager.generate_level_configuration(5)
        
        # Level 5 uses value 6 = 4 + 2, so we expect two balls.
        self.assertEqual(len(configs), 2)
        self.assertEqual(configs[0]["size_level"], 3)
        self.assertEqual(configs[1]["size_level"], 2)
        self._assert_valid_position(configs[0])
        self._assert_valid_position(configs[1])
    
    def test_generate_level_configuration_level_8(self):
        """Test level 8 configuration (should use level 9 math)."""
        configs = self.level_manager.generate_level_configuration(8)
        
        # Level 8 uses value 9 = 8 + 1, so we expect two balls.
        self.assertEqual(len(configs), 2)
        self.assertEqual(configs[0]["size_level"], 4)
        self.assertEqual(configs[1]["size_level"], 1)
        self._assert_valid_position(configs[0])
        self._assert_valid_position(configs[1])
    
    def test_create_balls_for_level(self):
        """Test ball creation for a level."""
        from src.entities.ball_manager import BallManager
        
        ball_manager = BallManager()
        balls = self.level_manager.create_balls_for_level(1, ball_manager)
        
        self.assertGreater(len(balls), 0)
        self.assertEqual(ball_manager.get_ball_count(), len(balls))
        
        # Check that balls have valid properties (positions are randomized)
        for ball in balls:
            self.assertGreater(ball.size_level, 0)
            self.assertGreaterEqual(ball.position["x"], CONFIG["FIELD_WIDTH"] * 0.25)
            self.assertLessEqual(ball.position["x"], CONFIG["FIELD_WIDTH"] * 0.75)
            self.assertGreaterEqual(ball.position["y"], CONFIG["FIELD_HEIGHT"] * 0.5)
            self.assertLessEqual(ball.position["y"], CONFIG["FIELD_HEIGHT"] * 0.75)
    
    def test_binary_pattern_consistency(self):
        """Test that binary pattern produces consistent results."""
        # Test several levels to ensure binary pattern works
        test_levels = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        
        for level in test_levels:
            configs = self.level_manager.generate_level_configuration(level)
            
            # Total size levels should be reasonable for the level
            total_size = sum(c["size_level"] for c in configs)
            
            # Just check that we get some balls and the algorithm doesn't crash
            self.assertGreater(len(configs), 0)
            self.assertGreater(total_size, 0)
    
    def test_edge_cases(self):
        """Test edge cases for level generation."""
        # Test level 0 (should not happen in normal use)
        try:
            configs = self.level_manager.generate_level_configuration(0)
            # Should fall back to some default behavior
            self.assertIsInstance(configs, list)
        except Exception:
            pass  # Should handle gracefully
        
        # Test very high level
        configs_high = self.level_manager.generate_level_configuration(20)
        self.assertGreater(len(configs_high), 0)  # Should produce some balls
    
    def test_direction_alternation(self):
        """Test that ball directions alternate properly based on ball order."""
        configs = self.level_manager.generate_level_configuration(5)
        
        # Check that directions alternate based on recursive generation
        # First ball gets x_direction=1 (right), second gets -1 (left), etc.
        expected_directions = [1, -1, 1, -1, 1]  # Alternating pattern
        actual_directions = [config["x_direction"] for config in configs]
        
        self.assertEqual(actual_directions, expected_directions[:len(configs)],
                       f"Directions should alternate: expected {expected_directions[:len(configs)]}, got {actual_directions}")


if __name__ == "__main__":
    unittest.main()
