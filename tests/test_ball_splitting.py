import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from entities.ball import Ball
from config import CONFIG


class TestBallSplitting(unittest.TestCase):
    """Unit tests for ball splitting logic."""
    
    def test_large_ball_splits_into_two_smaller_balls(self):
        """Test that large ball splits into two smaller balls."""
        large_ball = Ball(100, 100, 20)
        
        # Split the ball
        new_balls = large_ball.split()
        
        # Verify results
        self.assertEqual(len(new_balls), 2, "Should create exactly 2 balls")
        
        # Check that both balls have half the radius
        for ball in new_balls:
            self.assertEqual(ball.radius, 10, "New balls should have half the radius")
        
        # Check velocities use unified config values
        self.assertEqual(new_balls[0].velocity["x"], -CONFIG["BALL_SPEED_X"],
                           "Left ball should move left")
        self.assertEqual(new_balls[0].velocity["y"], CONFIG["BALL_SPEED_Y"],
                           "Left ball should have upward kick")
        self.assertEqual(new_balls[1].velocity["x"], CONFIG["BALL_SPEED_X"],
                           "Right ball should move right")
        self.assertEqual(new_balls[1].velocity["y"], CONFIG["BALL_SPEED_Y"],
                           "Right ball should have upward kick")
    
    def test_minimum_size_ball_disappears(self):
        """Test that minimum size ball disappears without splitting."""
        # Create a minimum size ball
        small_ball = Ball(100, 100, CONFIG["MIN_BALL_RADIUS"])
        
        # Split the ball
        new_balls = small_ball.split()
        
        # Should return empty list (no new balls)
        self.assertEqual(len(new_balls), 0, "Minimum size ball should not split")
    
    def test_ball_size_category(self):
        """Test ball size category determination."""
        # Test large ball
        large_ball = Ball(100, 100, 30)
        self.assertEqual(large_ball.size_category, "large", "Ball radius > BALL_RADIUS should be large")
        
        # Test medium ball
        medium_ball = Ball(100, 100, 10)
        self.assertEqual(medium_ball.size_category, "medium", "Ball radius between MIN_BALL_RADIUS and BALL_RADIUS should be medium")
        
        # Test small ball
        small_ball = Ball(100, 100, CONFIG["MIN_BALL_RADIUS"])
        self.assertEqual(small_ball.size_category, "small", "Ball radius <= MIN_BALL_RADIUS should be small")
    
    def test_can_split_method(self):
        """Test the can_split method."""
        # Large ball should split
        large_ball = Ball(100, 100, 20)
        self.assertTrue(large_ball.can_split(), "Large ball should be able to split")
        
        # Minimum size ball should not split
        small_ball = Ball(100, 100, CONFIG["MIN_BALL_RADIUS"])
        self.assertFalse(small_ball.can_split(), "Minimum size ball should not be able to split")
    
    def test_split_balls_spawn_at_same_position(self):
        """Test that split balls spawn at the same position as original."""
        original_ball = Ball(100, 100, 20)
        
        new_balls = original_ball.split()
        
        # Both new balls should spawn at original position
        for ball in new_balls:
            self.assertEqual(ball.position["x"], 100, "New ball should spawn at original X position")
            self.assertEqual(ball.position["y"], 100, "New ball should spawn at original Y position")
    
    def test_split_velocity_configuration(self):
        """Test that split velocities use correct config values."""
        large_ball = Ball(100, 100, 20)
        
        new_balls = large_ball.split()
        
        # Verify velocities match config exactly
        expected_upward = CONFIG["BALL_SPEED_Y"]
        expected_horizontal = CONFIG["BALL_SPEED_X"]
        
        self.assertEqual(new_balls[0].velocity["y"], expected_upward, "Left ball should have configured upward velocity")
        self.assertEqual(new_balls[1].velocity["y"], expected_upward, "Right ball should have configured upward velocity")
        self.assertEqual(new_balls[0].velocity["x"], -expected_horizontal, "Left ball should move left with configured speed")
        self.assertEqual(new_balls[1].velocity["x"], expected_horizontal, "Right ball should move right with configured speed")
    
    def test_initial_ball_velocity_pattern(self):
        """Test that initial ball follows same velocity pattern as split balls."""
        # Test ball moving left (negative x_direction)
        left_ball = Ball(100, 100, 20, x_direction=-1)
        self.assertEqual(left_ball.velocity["x"], -CONFIG["BALL_SPEED_X"], "Initial ball should move left with configured speed")
        self.assertEqual(left_ball.velocity["y"], CONFIG["BALL_SPEED_Y"], "Initial ball should have configured upward velocity")
        
        # Test ball moving right (positive x_direction)
        right_ball = Ball(100, 100, 20, x_direction=1)
        self.assertEqual(right_ball.velocity["x"], CONFIG["BALL_SPEED_X"], "Initial ball should move right with configured speed")
        self.assertEqual(right_ball.velocity["y"], CONFIG["BALL_SPEED_Y"], "Initial ball should have configured upward velocity")
    
    def test_very_small_ball_cannot_split(self):
        """Test that ball smaller than minimum radius cannot split."""
        tiny_ball = Ball(100, 100, CONFIG["MIN_BALL_RADIUS"] - 1)
        
        self.assertFalse(tiny_ball.can_split(), "Ball smaller than minimum should not split")
        self.assertEqual(len(tiny_ball.split()), 0, "Tiny ball split should return empty list")
    
    def test_medium_ball_splitting(self):
        """Test splitting behavior for medium-sized balls."""
        # Create a ball between MIN_BALL_RADIUS and BALL_RADIUS
        medium_radius = (CONFIG["MIN_BALL_RADIUS"] + CONFIG["BALL_RADIUS"]) // 2
        medium_ball = Ball(100, 100, medium_radius)
        
        self.assertEqual(medium_ball.size_category, "medium", "Should be categorized as medium")
        self.assertTrue(medium_ball.can_split(), "Medium ball should be able to split")
        
        new_balls = medium_ball.split()
        self.assertEqual(len(new_balls), 2, "Medium ball should split into 2 balls")
        self.assertEqual(new_balls[0].radius, medium_radius // 2, "New balls should have half radius")
    
    def test_large_ball_categorization(self):
        """Test that balls larger than BALL_RADIUS are categorized as large."""
        large_ball = Ball(100, 100, CONFIG["BALL_RADIUS"] + 5)
        
        self.assertEqual(large_ball.size_category, "large", "Ball larger than BALL_RADIUS should be large")
        self.assertTrue(large_ball.can_split(), "Large ball should be able to split")


if __name__ == '__main__':
    unittest.main()
