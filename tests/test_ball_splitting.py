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
        large_ball = Ball(100, 100, 3)  # Size level 3 (M ball with 20px radius)
        
        # Split the ball
        new_balls = large_ball.split()
        
        # Verify results
        self.assertEqual(len(new_balls), 2, "Should create exactly 2 balls")
        
        # Check that both balls have half the radius (20px -> 10px)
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
        # Create a minimum size ball (size level 1)
        small_ball = Ball(100, 100, 1)
        
        # Split the ball
        new_balls = small_ball.split()
        
        # Should return empty list (no new balls)
        self.assertEqual(len(new_balls), 0, "Minimum size ball should not split")
    
    def test_multi_tier_splitting_xl_to_l(self):
        """Test XL ball splitting into L balls."""
        # Create XL ball (size_level 5)
        xl_ball = Ball(100, 100, 5)
        
        self.assertEqual(xl_ball.size_level, 5, "XL ball should have size_level 5")
        self.assertTrue(xl_ball.can_split(), "XL ball should be able to split")
        
        new_balls = xl_ball.split()
        
        # Should split into 2 L balls (size_level 4)
        self.assertEqual(len(new_balls), 2, "XL ball should split into 2 balls")
        for ball in new_balls:
            self.assertEqual(ball.size_level, 4, "Child balls should be L size (level 4)")
            # L balls should have half the radius (80px -> 40px)
            self.assertEqual(ball.radius, 40, "L balls should have half the radius")

    def test_multi_tier_splitting_l_to_m(self):
        """Test L ball splitting into M balls."""
        # Create L ball (size_level 4)
        l_ball = Ball(100, 100, 4)
        
        self.assertEqual(l_ball.size_level, 4, "L ball should have size_level 4")
        self.assertTrue(l_ball.can_split(), "L ball should be able to split")
        
        new_balls = l_ball.split()
        
        # Should split into 2 M balls (size_level 3)
        self.assertEqual(len(new_balls), 2, "L ball should split into 2 balls")
        for ball in new_balls:
            self.assertEqual(ball.size_level, 3, "Child balls should be M size (level 3)")
            self.assertEqual(ball.radius, 20, "M balls should have half the radius")

    def test_multi_tier_splitting_m_to_s(self):
        """Test M ball splitting into S balls."""
        # Create M ball (size_level 3)
        m_ball = Ball(100, 100, 3)
        
        self.assertEqual(m_ball.size_level, 3, "M ball should have size_level 3")
        self.assertTrue(m_ball.can_split(), "M ball should be able to split")
        
        new_balls = m_ball.split()
        
        # Should split into 2 S balls (size_level 2)
        self.assertEqual(len(new_balls), 2, "M ball should split into 2 balls")
        for ball in new_balls:
            self.assertEqual(ball.size_level, 2, "Child balls should be S size (level 2)")
            self.assertEqual(ball.radius, 10, "S balls should have half the radius")

    def test_multi_tier_splitting_s_to_xs(self):
        """Test S ball splitting into XS balls."""
        # Create S ball (size_level 2)
        s_ball = Ball(100, 100, 2)
        
        self.assertEqual(s_ball.size_level, 2, "S ball should have size_level 2")
        self.assertTrue(s_ball.can_split(), "S ball should be able to split")
        
        new_balls = s_ball.split()
        
        # Should split into 2 XS balls (size_level 1)
        self.assertEqual(len(new_balls), 2, "S ball should split into 2 balls")
        for ball in new_balls:
            self.assertEqual(ball.size_level, 1, "Child balls should be XS size (level 1)")
            self.assertEqual(ball.radius, 5, "XS balls should have half the radius")

    def test_xs_ball_cannot_split(self):
        """Test XS balls cannot split further."""
        # Create XS ball (size_level 1)
        xs_ball = Ball(100, 100, 1)
        
        self.assertEqual(xs_ball.size_level, 1, "XS ball should have size_level 1")
        self.assertFalse(xs_ball.can_split(), "XS ball should not be able to split")
        
        new_balls = xs_ball.split()
        self.assertEqual(len(new_balls), 0, "XS ball split should return empty list")

    def test_opposite_direction_splitting(self):
        """Test that split balls move in opposite directions."""
        # Create a ball with left direction
        left_ball = Ball(100, 100, 3, x_direction=-1)  # M ball moving left
        new_balls = left_ball.split()
        
        # First child should move left, second should go right (split balls always go opposite directions)
        self.assertEqual(new_balls[0].velocity["x"], -CONFIG["BALL_SPEED_X"], "First child should move left")
        self.assertEqual(new_balls[1].velocity["x"], CONFIG["BALL_SPEED_X"], "Second child should move right")
        
        # Create a ball with right direction
        right_ball = Ball(100, 100, 3, x_direction=1)  # M ball moving right
        new_balls = right_ball.split()
        
        # Split balls always go opposite directions regardless of parent direction
        self.assertEqual(new_balls[0].velocity["x"], -CONFIG["BALL_SPEED_X"], "First child should move left")
        self.assertEqual(new_balls[1].velocity["x"], CONFIG["BALL_SPEED_X"], "Second child should move right")

    def test_size_level_hierarchy_consistency(self):
        """Test that size levels follow consistent hierarchy."""
        # Test each size level has correct properties
        size_configs = [
            (5, 80, "XL"),  # XL ball: 5 * 2^4 = 80
            (4, 40, "L"),   # L ball: 5 * 2^3 = 40  
            (3, 20, "M"),   # M ball: 5 * 2^2 = 20
            (2, 10, "S"),    # S ball: 5 * 2^1 = 10
            (1, 5, "XS")    # XS ball: 5 * 2^0 = 5
        ]
        
        for size_level, expected_radius, expected_category in size_configs:
            ball = Ball(100, 100, size_level)
            
            # Check size level is set correctly
            self.assertEqual(ball.size_level, size_level, f"Size level should be {size_level}")
            
            # Check radius matches expected
            self.assertEqual(ball.radius, expected_radius, f"Radius should be {expected_radius}")
            
            # Check can_split is correct (only XS cannot split)
            expected_can_split = size_level > 1
            self.assertEqual(ball.can_split(), expected_can_split, f"Size level {size_level} can_split should be {expected_can_split}")

    def test_cascading_split_chain(self):
        """Test complete splitting chain from XL to disappearance."""
        # Start with XL ball
        xl_ball = Ball(100, 100, 5)
        
        all_balls = [xl_ball]
        split_generations = []
        
        # Split until all balls are gone
        while all_balls:
            current_generation = []
            next_generation = []
            
            for ball in all_balls:
                if ball.can_split():
                    new_balls = ball.split()
                    current_generation.extend(new_balls)
                    next_generation.extend(new_balls)
            
            # Only count generations that have balls
            if current_generation:
                split_generations.append(current_generation)
            all_balls = next_generation
            
            # Prevent infinite loop
            if len(split_generations) > 10:
                break
        
        # Should have 4 generations (XL→L, L→M, M→S, S→XS)
        self.assertEqual(len(split_generations), 4, "Should have 4 splitting generations")
        
        # Check generation sizes
        self.assertEqual(len(split_generations[0]), 2, "First generation should have 2 L balls")
        self.assertEqual(len(split_generations[1]), 4, "Second generation should have 4 M balls")
        self.assertEqual(len(split_generations[2]), 8, "Third generation should have 8 S balls")
        self.assertEqual(len(split_generations[3]), 16, "Fourth generation should have 16 XS balls")
        
        # All balls in final generation should be XS and unable to split
        for ball in split_generations[3]:
            self.assertEqual(ball.size_level, 1, "Final generation balls should be XS")
            self.assertFalse(ball.can_split(), "XS balls should not split")
    
    def test_can_split_method(self):
        """Test the can_split method."""
        # Test various size levels
        test_cases = [
            (1, False),  # XS cannot split
            (2, True),   # S can split
            (3, True),   # M can split
            (4, True),   # L can split
            (5, True),   # XL can split
        ]
        
        for size_level, expected_can_split in test_cases:
            ball = Ball(100, 100, size_level)
            self.assertEqual(ball.can_split(), expected_can_split, 
                           f"Size level {size_level} can_split should be {expected_can_split}")
    
    def test_medium_ball_splitting(self):
        """Test splitting behavior for medium-sized balls."""
        medium_radius = (CONFIG["MIN_BALL_RADIUS"] + 20) // 2  # Average between min and medium
        # Find size level that gives us medium radius
        medium_ball = Ball(100, 100, 3)  # Size level 3 gives 20px radius
        
        self.assertTrue(medium_ball.can_split(), "Medium ball should be able to split")
        
        new_balls = medium_ball.split()
        self.assertEqual(len(new_balls), 2, "Medium ball should split into 2")
        
        # Child balls should be smaller
        for ball in new_balls:
            self.assertLess(ball.radius, medium_ball.radius, "Child balls should be smaller")
            self.assertEqual(ball.size_level, 2, "Child balls should be size level 2")
    
    def test_large_ball_categorization(self):
        """Test that balls larger than MIN_BALL_RADIUS are categorized as large."""
        large_ball = Ball(100, 100, 3)  # 20px radius > 5px MIN_BALL_RADIUS
        
        self.assertTrue(large_ball.can_split(), "Ball larger than MIN_BALL_RADIUS should be able to split")
        self.assertGreater(large_ball.size_level, 1, "Large ball should have size_level > 1")
    
    def test_very_small_ball_cannot_split(self):
        """Test that ball smaller than minimum radius cannot split."""
        # Create smallest possible ball
        tiny_ball = Ball(100, 100, 1)  # Size level 1 = 5px radius (MIN_BALL_RADIUS)
        
        self.assertFalse(tiny_ball.can_split(), "Ball at minimum radius should not split")
    
    def test_ball_size_category(self):
        """Test ball size category determination."""
        # Test large ball
        large_ball = Ball(100, 100, 4)  # 40px radius
        self.assertGreater(large_ball.radius, CONFIG["MIN_BALL_RADIUS"], "Large ball should be bigger than minimum")
        
        # Test medium ball
        medium_ball = Ball(100, 100, 3)  # 20px radius
        self.assertGreater(medium_ball.radius, CONFIG["MIN_BALL_RADIUS"], "Medium ball should be bigger than minimum")
        
        # Test small ball
        small_ball = Ball(100, 100, 2)  # 10px radius
        self.assertGreater(small_ball.radius, CONFIG["MIN_BALL_RADIUS"], "Small ball should be bigger than minimum")
        
        # Test minimum ball
        min_ball = Ball(100, 100, 1)  # 5px radius
        self.assertEqual(min_ball.radius, CONFIG["MIN_BALL_RADIUS"], "Minimum ball should equal MIN_BALL_RADIUS")


if __name__ == '__main__':
    unittest.main()
