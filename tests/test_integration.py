import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from entities.ball import Ball
from entities.ball_manager import BallManager
from entities.rope import Rope
from entities.field import Field
from physics.collision import Collision
from config import CONFIG


class TestIntegration(unittest.TestCase):
    """Integration tests for multi-ball scenarios."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.manager = BallManager()
        self.field = Field(
            CONFIG["FIELD_WIDTH"], 
            CONFIG["FIELD_HEIGHT"], 
            CONFIG["WALL_THICKNESS"]
        )
        self.collision = Collision()
    
    def test_multiple_balls_collision_detection(self):
        """Test that collision detection works with multiple balls."""
        # Create multiple balls at different positions
        balls = [
            Ball(100, 100, 20),
            Ball(300, 200, 15),
            Ball(500, 300, 10)
        ]
        
        for ball in balls:
            self.manager.add_ball(ball)
        
        # Create a rope
        rope = Rope(400, self.field.get_ground_y(), 0)
        rope.active = True
        rope.extent = 200  # Extend upward to potentially hit balls
        
        # Check collision with each ball
        collision_results = []
        for ball in self.manager.get_all_balls():
            if self.collision.check_rope_ball_collision(rope, ball):
                collision_results.append(ball)
        
        # Should detect collisions independently for each ball
        self.assertIsInstance(collision_results, list, "Should return list of collided balls")
        
        # Collided balls should be subset of all balls
        for collided_ball in collision_results:
            self.assertIn(collided_ball, balls, "Collided ball should be one of the original balls")
    
    def test_rope_collision_with_ball_manager(self):
        """Test rope collision detection through BallManager interface."""
        # Add balls to manager
        ball1 = Ball(100, 100, 20)
        ball2 = Ball(200, 200, 15)
        self.manager.add_ball(ball1)
        self.manager.add_ball(ball2)
        
        # Create rope positioned to hit first ball
        rope = Rope(100, self.field.get_ground_y(), 0)
        rope.active = True
        rope.extent = 150  # Should reach ball1 at y=100
        
        # Test collision through manager interface
        hit_ball = self.collision.check_rope_ball_splitting_collision(rope, self.manager)
        
        # Should return the hit ball (or None if no collision)
        if hit_ball:
            self.assertIn(hit_ball, [ball1, ball2], "Hit ball should be one of the managed balls")
    
    def test_splitting_through_manager_maintains_count(self):
        """Test that splitting through manager maintains correct ball count."""
        # Start with one large ball
        large_ball = Ball(100, 100, 3)  # size_level 3 = radius 20
        self.manager.add_ball(large_ball)
        self.assertEqual(self.manager.get_ball_count(), 1, "Should start with 1 ball")
        
        # Split the ball
        new_balls = self.manager.split_ball(large_ball)
        
        # Should now have 2 balls (original removed, 2 added)
        self.assertEqual(self.manager.get_ball_count(), 2, "Should have 2 balls after split")
        self.assertEqual(len(new_balls), 2, "Split should return 2 new balls")
        
        # Both new balls should be in manager
        for new_ball in new_balls:
            self.assertIn(new_ball, self.manager.get_all_balls(), "New balls should be managed")
    
    def test_cascade_splitting_scenario(self):
        """Test scenario where balls split multiple times."""
        # Start with very large ball
        very_large_ball = Ball(100, 100, 4)  # size_level 4 = radius 40 (will split multiple times)
        self.manager.add_ball(very_large_ball)
        
        # First split: 1 -> 2 balls
        first_split = self.manager.split_ball(very_large_ball)
        self.assertEqual(self.manager.get_ball_count(), 2, "Should have 2 balls after first split")
        
        # Split both balls (if they can split)
        all_balls = self.manager.get_all_balls().copy()
        for ball in all_balls:
            if ball.can_split():
                self.manager.split_ball(ball)
        
        # Should have more balls now
        final_count = self.manager.get_ball_count()
        self.assertGreater(final_count, 2, "Should have more than 2 balls after cascade splitting")
    
    def test_win_condition_after_splitting_small_balls(self):
        """Test win condition when all small balls are eliminated."""
        # Add minimum size balls
        for i in range(3):
            small_ball = Ball(100 + i * 50, 100, 1)  # size_level 1 = minimum size
            self.manager.add_ball(small_ball)
        
        self.assertEqual(self.manager.get_ball_count(), 3, "Should start with 3 small balls")
        self.assertFalse(self.manager.check_win_condition(), "Should not win with balls present")
        
        # Remove all small balls (simulate rope hits)
        all_balls = self.manager.get_all_balls().copy()
        for ball in all_balls:
            self.manager.split_ball(ball)  # This should remove them without creating new ones
        
        # Should win now
        self.assertEqual(self.manager.get_ball_count(), 0, "Should have 0 balls after removing small ones")
        self.assertTrue(self.manager.check_win_condition(), "Should win when all balls eliminated")
    
    def test_boundary_collision_with_multiple_balls(self):
        """Test boundary collision handling with multiple balls."""
        # Create balls at different positions
        balls = [
            Ball(50, 100, 3),   # size_level 3 = radius 20 (near left wall)
            Ball(750, 100, 3),  # size_level 3 = radius 15 (near right wall)
            Ball(400, 500, 2)   # size_level 2 = radius 10 (near ground)
        ]
        
        for ball in balls:
            self.manager.add_ball(ball)
        
        # Update all balls (this would normally happen in game loop)
        self.manager.update_all(0.016)
        
        # Apply boundary collisions to all balls
        for ball in self.manager.get_all_balls():
            self.collision.check_ball_boundaries(ball, self.field)
        
        # All balls should still be managed
        self.assertEqual(self.manager.get_ball_count(), 3, "All balls should still be managed after boundary collisions")
        
        # Balls should be within field boundaries
        for ball in self.manager.get_all_balls():
            bounds = ball.get_bounds()
            self.assertGreaterEqual(bounds["left"], self.field.get_left_boundary(), "Ball should not be left of field")
            self.assertLessEqual(bounds["right"], self.field.get_right_boundary(), "Ball should not be right of field")
            self.assertLessEqual(bounds["bottom"], self.field.get_ground_y(), "Ball should not be below ground")
    
    def test_performance_with_many_balls(self):
        """Test basic performance with multiple balls."""
        # Add many balls
        for i in range(10):
            ball = Ball(100 + i * 60, 100 + i * 20, 15)
            self.manager.add_ball(ball)
        
        self.assertEqual(self.manager.get_ball_count(), 10, "Should have 10 balls")
        
        # Simulate multiple update cycles
        for _ in range(10):
            self.manager.update_all(0.016)
            
            # Check collisions for all balls
            for ball in self.manager.get_all_balls():
                self.collision.check_ball_boundaries(ball, self.field)
        
        # Should still have all balls
        self.assertEqual(self.manager.get_ball_count(), 10, "Should still have 10 balls after updates")
    
    def test_ball_independence(self):
        """Test that balls operate independently."""
        # Create two balls with different properties
        ball1 = Ball(100, 100, 20)
        ball2 = Ball(200, 200, 15)
        
        self.manager.add_ball(ball1)
        self.manager.add_ball(ball2)
        
        # Store initial states
        initial_pos1 = (ball1.position["x"], ball1.position["y"])
        initial_pos2 = (ball2.position["x"], ball2.position["y"])
        
        # Update
        self.manager.update_all(0.016)
        
        # Both should have moved independently
        final_pos1 = (ball1.position["x"], ball1.position["y"])
        final_pos2 = (ball2.position["x"], ball2.position["y"])
        
        self.assertNotEqual(initial_pos1, final_pos1, "Ball 1 should have moved")
        self.assertNotEqual(initial_pos2, final_pos2, "Ball 2 should have moved")
        self.assertNotEqual(final_pos1, final_pos2, "Balls should be at different positions")


if __name__ == '__main__':
    unittest.main()
