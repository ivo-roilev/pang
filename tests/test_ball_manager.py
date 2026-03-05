import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from entities.ball import Ball
from entities.ball_manager import BallManager
from config import CONFIG


class TestBallManager(unittest.TestCase):
    """Unit tests for BallManager functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.manager = BallManager()
    
    def test_initial_manager_is_empty(self):
        """Test that new manager starts with no balls."""
        self.assertEqual(self.manager.get_ball_count(), 0, "New manager should have 0 balls")
        self.assertTrue(self.manager.check_win_condition(), "Empty manager should satisfy win condition")
    
    def test_add_ball_increases_count(self):
        """Test adding balls increases count correctly."""
        ball = Ball(100, 100, 3)  # size_level 3 = radius 20
        initial_count = self.manager.get_ball_count()
        
        self.manager.add_ball(ball)
        
        self.assertEqual(self.manager.get_ball_count(), initial_count + 1, "Ball count should increase by 1")
        self.assertFalse(self.manager.check_win_condition(), "Manager with balls should not satisfy win condition")
    
    def test_remove_ball_decreases_count(self):
        """Test removing balls decreases count correctly."""
        ball = Ball(100, 100, 3)  # size_level 3 = radius 20
        self.manager.add_ball(ball)
        initial_count = self.manager.get_ball_count()
        
        self.manager.remove_ball(ball)
        
        self.assertEqual(self.manager.get_ball_count(), initial_count - 1, "Ball count should decrease by 1")
    
    def test_remove_nonexistent_ball(self):
        """Test removing a ball that doesn't exist in manager."""
        ball = Ball(100, 100, 3)  # size_level 3 = radius 20
        # Don't add the ball, just try to remove it
        try:
            self.manager.remove_ball(ball)
            # Should not raise an exception
        except Exception:
            self.fail("Removing non-existent ball should not raise an exception")
    
    def test_split_large_ball_creates_two_balls(self):
        """Test splitting a large ball creates two smaller balls."""
        large_ball = Ball(100, 100, 3)  # size_level 3 = radius 20
        self.manager.add_ball(large_ball)
        initial_count = self.manager.get_ball_count()
        
        new_balls = self.manager.split_ball(large_ball)
        
        # Original ball removed, 2 new balls added = net +1 ball
        self.assertEqual(self.manager.get_ball_count(), initial_count + 1, "Split should increase ball count by 1")
        self.assertEqual(len(new_balls), 2, "Split should return 2 new balls")
        
        # Verify new balls are in manager
        for new_ball in new_balls:
            self.assertIn(new_ball, self.manager.get_all_balls(), "New balls should be in manager")
    
    def test_split_minimum_size_ball_removes_it(self):
        """Test splitting minimum size ball removes it without creating new ones."""
        small_ball = Ball(100, 100, 1)  # size_level 1 = minimum size
        self.manager.add_ball(small_ball)
        initial_count = self.manager.get_ball_count()
        
        new_balls = self.manager.split_ball(small_ball)
        
        # Original ball removed, no new balls added = net -1 ball
        self.assertEqual(self.manager.get_ball_count(), initial_count - 1, "Splitting small ball should decrease count by 1")
        self.assertEqual(len(new_balls), 0, "Splitting small ball should return no new balls")
    
    def test_clear_all_removes_all_balls(self):
        """Test clear_all removes all balls."""
        # Add multiple balls
        for i in range(5):
            self.manager.add_ball(Ball(100 + i * 50, 100, 20))
        
        self.assertEqual(self.manager.get_ball_count(), 5, "Should have 5 balls")
        
        self.manager.clear_all()
        
        self.assertEqual(self.manager.get_ball_count(), 0, "Clear should remove all balls")
        self.assertTrue(self.manager.check_win_condition(), "Empty manager should satisfy win condition")
    
    def test_get_all_balls_returns_copy(self):
        """Test get_all_balls returns a copy, not reference."""
        ball = Ball(100, 100, 20)
        self.manager.add_ball(ball)
        
        balls = self.manager.get_all_balls()
        balls.clear()  # Modify the returned list
        
        self.assertEqual(self.manager.get_ball_count(), 1, "Modifying returned list should not affect manager")
    
    def test_update_all_calls_update_on_each_ball(self):
        """Test update_all calls update on all balls."""
        balls = [
            Ball(100, 100, 20),
            Ball(200, 100, 15),
            Ball(300, 100, 10)
        ]
        
        for ball in balls:
            self.manager.add_ball(ball)
        
        # Store initial positions
        initial_positions = [(ball.position["x"], ball.position["y"]) for ball in balls]
        
        # Update with small delta time
        self.manager.update_all(0.016)  # ~60 FPS
        
        # Positions should have changed (balls moved)
        for i, ball in enumerate(balls):
            new_pos = (ball.position["x"], ball.position["y"])
            self.assertNotEqual(initial_positions[i], new_pos, f"Ball {i} should have moved")
    
    def test_win_condition_with_multiple_balls(self):
        """Test win condition behavior with multiple balls."""
        # Add balls
        for i in range(3):
            self.manager.add_ball(Ball(100 + i * 50, 100, 20))
        
        self.assertFalse(self.manager.check_win_condition(), "Should not win with balls present")
        self.assertEqual(self.manager.get_ball_count(), 3, "Should have 3 balls")
        
        # Remove balls one by one
        all_balls = self.manager.get_all_balls().copy()
        for ball in all_balls[:-1]:  # Remove all but last
            self.manager.remove_ball(ball)
            self.assertFalse(self.manager.check_win_condition(), f"Should not win with {self.manager.get_ball_count()} balls")
        
        # Remove last ball
        self.manager.remove_ball(all_balls[-1])
        self.assertTrue(self.manager.check_win_condition(), "Should win with no balls")
        self.assertEqual(self.manager.get_ball_count(), 0, "Should have 0 balls")


if __name__ == '__main__':
    unittest.main()
