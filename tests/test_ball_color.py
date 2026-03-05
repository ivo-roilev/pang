"""
Unit tests for Ball color functionality.

Tests Ball.get_color() method for correct color per size level
and cap behavior for large sizes.
"""

import unittest
import sys
import os
from unittest.mock import patch
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from entities.ball import Ball


class TestBallColor(unittest.TestCase):
    """Test cases for Ball color functionality."""

    def setUp(self):
        """Set up test fixtures before each test."""
        # Mock CONFIG with test colors
        self.test_colors = [
            (255, 180, 180),  # Light pink (size level 1)
            (255, 100, 100),  # Salmon (size level 2)
            (255, 50, 50),    # Bright red (size level 3)
            (200, 0, 0),      # Deep red (size level 4)
            (140, 0, 0),      # Dark crimson (size level 5+)
        ]

    @patch('entities.ball.CONFIG')
    def test_color_by_size_level(self, mock_config):
        """Test correct color per size level."""
        mock_config.__getitem__.return_value = self.test_colors
        mock_config.__contains__ = lambda self, key: key == "BALL_COLORS"
        
        # Test each size level maps to correct color
        for size_level in range(1, 6):
            ball = Ball(0, 0, size_level)
            expected_color = self.test_colors[size_level - 1]
            actual_color = ball.get_color()
            self.assertEqual(actual_color, expected_color,
                           f"Size level {size_level} should have color {expected_color}")

    @patch('entities.ball.CONFIG')
    def test_color_cap_behavior(self, mock_config):
        """Test color caps at last entry for large sizes."""
        mock_config.__getitem__.return_value = self.test_colors
        mock_config.__contains__ = lambda self, key: key == "BALL_COLORS"
        
        # Test sizes beyond the list use the last color
        last_color = self.test_colors[-1]  # Dark crimson
        
        for size_level in [6, 7, 10, 20]:
            ball = Ball(0, 0, size_level)
            actual_color = ball.get_color()
            self.assertEqual(actual_color, last_color,
                           f"Size level {size_level} should cap to last color {last_color}")

    @patch('entities.ball.CONFIG')
    def test_single_color_list(self, mock_config):
        """Test behavior with only one color in list."""
        single_color = [(255, 0, 0)]  # Only red
        mock_config.__getitem__.return_value = single_color
        mock_config.__contains__ = lambda self, key: key == "BALL_COLORS"
        
        # All sizes should use the single color
        for size_level in [1, 2, 5, 10]:
            ball = Ball(0, 0, size_level)
            actual_color = ball.get_color()
            self.assertEqual(actual_color, single_color[0],
                           f"Size level {size_level} should use single color")

    @patch('entities.ball.CONFIG')
    def test_empty_color_list(self, mock_config):
        """Test behavior with empty color list."""
        mock_config.__getitem__.return_value = []
        mock_config.__contains__ = lambda self, key: key == "BALL_COLORS"
        
        ball = Ball(0, 0, 1)
        
        # Should handle gracefully (though this shouldn't happen in practice)
        with self.assertRaises(IndexError):
            ball.get_color()

    @patch('entities.ball.CONFIG')
    def test_color_consistency(self, mock_config):
        """Test color is consistent for same size level."""
        mock_config.__getitem__.return_value = self.test_colors
        mock_config.__contains__ = lambda self, key: key == "BALL_COLORS"
        
        size_level = 3
        ball1 = Ball(0, 0, size_level)
        ball2 = Ball(100, 50, size_level)
        
        color1 = ball1.get_color()
        color2 = ball2.get_color()
        
        self.assertEqual(color1, color2,
                       "Same size level should always return same color")

    @patch('entities.ball.CONFIG')
    def test_color_after_split(self, mock_config):
        """Test color changes correctly after ball splitting."""
        mock_config.__getitem__.return_value = self.test_colors
        mock_config.__contains__ = lambda self, key: key == "BALL_COLORS"
        
        # Create a large ball
        large_ball = Ball(0, 0, 4)
        large_color = large_ball.get_color()
        
        # Split it
        split_balls = large_ball.split()
        
        # Split balls should have smaller size level and different color
        for split_ball in split_balls:
            self.assertEqual(split_ball.size_level, 3)
            split_color = split_ball.get_color()
            self.assertNotEqual(split_color, large_color,
                              "Split ball should have different color")
            self.assertEqual(split_color, self.test_colors[2],
                              "Split ball should use color for size level 3")

    @patch('entities.ball.CONFIG')
    def test_render_uses_get_color(self, mock_config):
        """Test render method uses get_color for color selection."""
        mock_config.__getitem__.return_value = self.test_colors
        mock_config.__contains__ = lambda self, key: key == "BALL_COLORS"
        
        # Mock renderer to capture color calls
        class MockRenderer:
            def __init__(self):
                self.last_color = None
            
            def draw_circle(self, x, y, radius, color):
                self.last_color = color
        
        renderer = MockRenderer()
        ball = Ball(50, 50, 2)
        
        # Render the ball
        ball.render(renderer)
        
        # Should use the color from get_color()
        expected_color = ball.get_color()
        self.assertEqual(renderer.last_color, expected_color,
                       "Render should use color from get_color()")

    @patch('entities.ball.CONFIG')
    def test_color_rgb_tuples(self, mock_config):
        """Test colors are returned as RGB tuples."""
        mock_config.__getitem__.return_value = self.test_colors
        mock_config.__contains__ = lambda self, key: key == "BALL_COLORS"
        
        ball = Ball(0, 0, 1)
        color = ball.get_color()
        
        # Should be a tuple of 3 integers
        self.assertIsInstance(color, tuple)
        self.assertEqual(len(color), 3)
        
        # All values should be integers in valid RGB range
        for component in color:
            self.assertIsInstance(component, int)
            self.assertGreaterEqual(component, 0)
            self.assertLessEqual(component, 255)


if __name__ == '__main__':
    unittest.main()
