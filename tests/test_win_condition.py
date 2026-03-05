import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from entities.ball import Ball
from entities.ball_manager import BallManager
from config import CONFIG


class TestWinCondition(unittest.TestCase):
    """Tests for win condition detection."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.manager = BallManager()
    
    def test_empty_manager_wins_immediately(self):
        """Test that empty manager satisfies win condition."""
        self.assertTrue(self.manager.check_win_condition(), "Empty manager should win")
        self.assertEqual(self.manager.get_ball_count(), 0, "Empty manager should have 0 balls")
    
    def test_single_ball_no_win(self):
        """Test that single ball does not satisfy win condition."""
        ball = Ball(100, 100, 20)
        self.manager.add_ball(ball)
        
        self.assertFalse(self.manager.check_win_condition(), "Manager with balls should not win")
        self.assertEqual(self.manager.get_ball_count(), 1, "Should have 1 ball")
    
    def test_multiple_balls_no_win(self):
        """Test that multiple balls do not satisfy win condition."""
        # Add multiple balls
        for i in range(5):
            ball = Ball(100 + i * 50, 100, 15)
            self.manager.add_ball(ball)
        
        self.assertFalse(self.manager.check_win_condition(), "Manager with multiple balls should not win")
        self.assertEqual(self.manager.get_ball_count(), 5, "Should have 5 balls")
    
    def test_win_after_removing_last_ball(self):
        """Test win condition after removing last ball."""
        # Add balls
        for i in range(3):
            ball = Ball(100 + i * 50, 100, 20)
            self.manager.add_ball(ball)
        
        self.assertFalse(self.manager.check_win_condition(), "Should not win with 3 balls")
        
        # Remove balls one by one
        all_balls = self.manager.get_all_balls().copy()
        
        # Remove first ball
        self.manager.remove_ball(all_balls[0])
        self.assertFalse(self.manager.check_win_condition(), "Should not win with 2 balls")
        
        # Remove second ball
        self.manager.remove_ball(all_balls[1])
        self.assertFalse(self.manager.check_win_condition(), "Should not win with 1 ball")
        
        # Remove last ball
        self.manager.remove_ball(all_balls[2])
        self.assertTrue(self.manager.check_win_condition(), "Should win with 0 balls")
        self.assertEqual(self.manager.get_ball_count(), 0, "Should have 0 balls")
    
    def test_win_after_splitting_small_balls(self):
        """Test win condition after splitting all small balls."""
        # Add 4 small balls (minimum size)
        for i in range(4):
            small_ball = Ball(100 + i * 40, 100, 1)  # size_level 1 = minimum size
            self.manager.add_ball(small_ball)
        
        self.assertFalse(self.manager.check_win_condition(), "Should not win with small balls")
        self.assertEqual(self.manager.get_ball_count(), 4, "Should have 4 small balls")
        
        # Split all small balls (they should disappear)
        all_balls = self.manager.get_all_balls().copy()
        for ball in all_balls:
            new_balls = self.manager.split_ball(ball)
            self.assertEqual(len(new_balls), 0, "Small ball split should return no balls")
        
        self.assertTrue(self.manager.check_win_condition(), "Should win after removing all small balls")
        self.assertEqual(self.manager.get_ball_count(), 0, "Should have 0 balls")
    
    def test_no_win_after_splitting_large_balls(self):
        """Test that splitting large balls doesn't trigger win condition."""
        # Add large balls
        for i in range(2):
            large_ball = Ball(100 + i * 100, 100, 4)  # size_level 4 = radius 40 (closest to 25)
            self.manager.add_ball(large_ball)
        
        self.assertFalse(self.manager.check_win_condition(), "Should not win with large balls")
        
        # Split large balls (should create more balls)
        all_balls = self.manager.get_all_balls().copy()
        for ball in all_balls:
            new_balls = self.manager.split_ball(ball)
            self.assertEqual(len(new_balls), 2, "Large ball split should return 2 balls")
        
        self.assertFalse(self.manager.check_win_condition(), "Should not win after splitting large balls")
        self.assertGreater(self.manager.get_ball_count(), 0, "Should have balls after splitting")
    
    def test_mixed_scenario_win_condition(self):
        """Test win condition with mixed ball sizes."""
        # Add mix of large and small balls
        large_ball = Ball(100, 100, 4)  # size_level 4 = radius 40 (closest to 25)
        small_ball = Ball(200, 100, 1)  # size_level 1 = minimum size
        medium_ball = Ball(300, 100, 3)  # size_level 3 = radius 20 (closest to 15)
        
        self.manager.add_ball(large_ball)
        self.manager.add_ball(small_ball)
        self.manager.add_ball(medium_ball)
        
        self.assertEqual(self.manager.get_ball_count(), 3, "Should start with 3 balls")
        self.assertFalse(self.manager.check_win_condition(), "Should not win with mixed balls")
        
        # Remove small ball
        self.manager.split_ball(small_ball)
        self.assertEqual(self.manager.get_ball_count(), 2, "Should have 2 balls after removing small")
        self.assertFalse(self.manager.check_win_condition(), "Should not win with 2 balls")
        
        # Split medium ball
        self.manager.split_ball(medium_ball)
        self.assertGreater(self.manager.get_ball_count(), 2, "Should have more balls after splitting medium")
        self.assertFalse(self.manager.check_win_condition(), "Should not win after splitting medium")
        
        # Split large ball and then all resulting balls until none remain
        all_balls = self.manager.get_all_balls().copy()
        for ball in all_balls:
            if ball.can_split():
                self.manager.split_ball(ball)
        
        # Continue splitting until all balls are minimum size
        while True:
            all_balls = self.manager.get_all_balls().copy()
            splittable_balls = [b for b in all_balls if b.can_split()]
            
            if not splittable_balls:
                break
            
            for ball in splittable_balls:
                self.manager.split_ball(ball)
        
        # Now remove all remaining minimum size balls
        all_balls = self.manager.get_all_balls().copy()
        for ball in all_balls:
            self.manager.split_ball(ball)  # This should remove them
        
        self.assertTrue(self.manager.check_win_condition(), "Should win after removing all balls")
        self.assertEqual(self.manager.get_ball_count(), 0, "Should have 0 balls")
    
    def test_clear_all_triggers_win(self):
        """Test that clear_all triggers win condition."""
        # Add balls
        for i in range(5):
            ball = Ball(100 + i * 30, 100, 12)
            self.manager.add_ball(ball)
        
        self.assertFalse(self.manager.check_win_condition(), "Should not win with 5 balls")
        
        # Clear all balls
        self.manager.clear_all()
        
        self.assertTrue(self.manager.check_win_condition(), "Should win after clearing all balls")
        self.assertEqual(self.manager.get_ball_count(), 0, "Should have 0 balls after clear")
    
    def test_win_condition_persistence(self):
        """Test that win condition persists once achieved."""
        # Start with empty manager (should win)
        self.assertTrue(self.manager.check_win_condition(), "Empty manager should win")
        
        # Check multiple times
        for i in range(5):
            self.assertTrue(self.manager.check_win_condition(), f"Win condition should persist on check {i+1}")
        
        # Add a ball (should stop winning)
        ball = Ball(100, 100, 3)  # size_level 3 = radius 20
        self.manager.add_ball(ball)
        self.assertFalse(self.manager.check_win_condition(), "Should not win after adding ball")
        
        # Remove ball (should win again)
        self.manager.remove_ball(ball)
        self.assertTrue(self.manager.check_win_condition(), "Should win after removing ball")
    
    def test_ball_count_accuracy(self):
        """Test that ball count is accurate for win condition."""
        # Test various counts
        for count in [0, 1, 5, 10]:
            # Clear manager
            self.manager.clear_all()
            
            # Add exact number of balls
            for i in range(count):
                ball = Ball(100 + i * 20, 100, 2)  # size_level 2 = radius 10
                self.manager.add_ball(ball)
            
            self.assertEqual(self.manager.get_ball_count(), count, f"Should have {count} balls")
            
            # Win condition should only be true for count 0
            if count == 0:
                self.assertTrue(self.manager.check_win_condition(), f"Should win with {count} balls")
            else:
                self.assertFalse(self.manager.check_win_condition(), f"Should not win with {count} balls")


if __name__ == '__main__':
    unittest.main()
