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
        # Create a large ball (radius > MIN_BALL_RADIUS) using normal constructor
        large_ball = Ball(100, 100, 20)
        
        # Verify initial ball has standard velocities
        self.assertEqual(large_ball.velocity["x"], CONFIG["BALL_SPEED_X"], 
                           f"Initial ball should have BALL_SPEED_X {CONFIG['BALL_SPEED_X']}")
        self.assertEqual(large_ball.velocity["y"], CONFIG["BALL_SPEED_Y"], 
                           f"Initial ball should have BALL_SPEED_Y {CONFIG['BALL_SPEED_Y']}")
        
        # Split the ball
        new_balls = large_ball.split()
        
        # Verify results
        self.assertEqual(len(new_balls), 2, "Should create exactly 2 balls")
        
        # Check that both balls have half the radius
        for ball in new_balls:
            self.assertEqual(ball.radius, 10, "New balls should have half the radius")
        
        # Check that both balls have constant velocities (not inherited from parent)
        for ball in new_balls:
            self.assertEqual(ball.velocity["x"], CONFIG["SPLIT_HORIZONTAL_VELOCITY"], 
                           f"Split balls should have constant horizontal velocity {CONFIG['SPLIT_HORIZONTAL_VELOCITY']}")
            self.assertEqual(ball.velocity["y"], CONFIG["SPLIT_UPWARD_VELOCITY"], 
                           f"Split balls should have constant upward velocity {CONFIG['SPLIT_UPWARD_VELOCITY']}")
        
        # Check that balls have opposite horizontal directions
        self.assertEqual(new_balls[0].velocity["x"], -CONFIG["SPLIT_HORIZONTAL_VELOCITY"], 
                           f"Left ball should have negative horizontal velocity {-CONFIG['SPLIT_HORIZONTAL_VELOCITY']}")
        self.assertEqual(new_balls[1].velocity["x"], CONFIG["SPLIT_HORIZONTAL_VELOCITY"], 
                           f"Right ball should have positive horizontal velocity {CONFIG['SPLIT_HORIZONTAL_VELOCITY']}")
    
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


if __name__ == '__main__':
    unittest.main()
