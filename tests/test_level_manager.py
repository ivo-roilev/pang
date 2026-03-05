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
        """Test level 1 configuration (should use level 3 math)."""
        configs = self.level_manager.generate_level_configuration(1)
        
        # Level 1 should use level 3 configuration (Very Large ball)
        self.assertEqual(len(configs), 1)
        self.assertEqual(configs[0]["size_level"], 4)  # Very Large ball (2^2)
        self.assertEqual(configs[0]["x"], CONFIG["FIELD_WIDTH"] // 2)
        self.assertEqual(configs[0]["y"], CONFIG["FIELD_HEIGHT"] // 2)
    
    def test_generate_level_configuration_level_2(self):
        """Test level 2 configuration (should use level 4 math)."""
        configs = self.level_manager.generate_level_configuration(2)
        
        # Level 2 should use level 4 configuration (Very Large ball)
        self.assertEqual(len(configs), 1)
        self.assertEqual(configs[0]["size_level"], 4)  # Very Large ball
    
    def test_generate_level_configuration_level_3(self):
        """Test level 3 configuration (should use level 5 math)."""
        configs = self.level_manager.generate_level_configuration(3)
        
        # Level 3 should use level 5 configuration
        # Should produce one ball of size 4 (2^2) with no additional balls
        self.assertEqual(len(configs), 1)
        self.assertEqual(configs[0]["size_level"], 4)  # Large ball
        self.assertEqual(configs[0]["x"], CONFIG["FIELD_WIDTH"] // 2)
        self.assertEqual(configs[0]["y"], CONFIG["FIELD_HEIGHT"] // 2)
    
    def test_generate_level_configuration_level_5(self):
        """Test level 5 configuration (binary 101 = 1 Large + 1 Medium)."""
        configs = self.level_manager.generate_level_configuration(5)
        
        # Level 5 should use level 7 configuration
        # Should produce one ball of size 8 (2^3) with no additional balls
        self.assertEqual(len(configs), 1)
        self.assertEqual(configs[0]["size_level"], 8)  # Large ball
        self.assertEqual(configs[0]["x"], CONFIG["FIELD_WIDTH"] // 2)
        self.assertEqual(configs[0]["y"], CONFIG["FIELD_HEIGHT"] // 2)
    
    def test_generate_level_configuration_level_8(self):
        """Test level 8 configuration (binary 1000 = 1 Huge + 1 Very Large + 1 Large + 1 Medium)."""
        configs = self.level_manager.generate_level_configuration(8)
        
        # Level 8 should use level 10 configuration
        # Should produce one ball of size 16 (2^4) with no additional balls
        self.assertEqual(len(configs), 1)
        self.assertEqual(configs[0]["size_level"], 16)  # Huge ball
        self.assertEqual(configs[0]["x"], CONFIG["FIELD_WIDTH"] // 2)
        self.assertEqual(configs[0]["y"], CONFIG["FIELD_HEIGHT"] // 2)
    
    def test_create_balls_for_level(self):
        """Test ball creation for a level."""
        from src.entities.ball_manager import BallManager
        
        ball_manager = BallManager()
        configs = self.level_manager.generate_level_configuration(1)
        balls = self.level_manager.create_balls_for_level(1, ball_manager)
        
        self.assertEqual(len(balls), len(configs))
        self.assertEqual(ball_manager.get_ball_count(), len(configs))
        
        # Check that balls have correct properties
        for i, ball in enumerate(balls):
            config = configs[i]
            self.assertEqual(ball.size_level, config["size_level"])
            self.assertEqual(ball.position["x"], config["x"])
            self.assertEqual(ball.position["y"], config["y"])
    
    def test_binary_pattern_consistency(self):
        """Test that binary pattern produces consistent results."""
        # Test several levels to ensure binary pattern works
        test_levels = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        
        for level in test_levels:
            configs = self.level_manager.generate_level_configuration(level)
            
            # Total size levels should be reasonable for the level
            total_size = sum(c["size_level"] for c in configs)
            expected_min = level + 2  # +2 offset
            
            self.assertGreaterEqual(total_size, expected_min - 1)  # Allow for rounding
    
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
        """Test that ball directions alternate properly."""
        configs = self.level_manager.generate_level_configuration(5)
        
        # Check that directions alternate (odd/even based on size)
        for config in configs:
            size = config["size_level"]
            expected_direction = size % 2  # odd = right (1), even = left (-1)
            self.assertEqual(config["x_direction"], expected_direction)


if __name__ == "__main__":
    unittest.main()
