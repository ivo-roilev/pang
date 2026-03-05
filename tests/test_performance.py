import unittest
import sys
import os
import time
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from entities.ball import Ball
from entities.ball_manager import BallManager
from entities.rope import Rope
from entities.field import Field
from physics.collision import Collision
from config import CONFIG


class TestPerformance(unittest.TestCase):
    """Performance tests for ball splitting and multi-ball scenarios."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.manager = BallManager()
        self.field = Field(
            CONFIG["FIELD_WIDTH"], 
            CONFIG["FIELD_HEIGHT"], 
            CONFIG["WALL_THICKNESS"]
        )
        self.collision = Collision()
        self.target_frame_time = 1.0 / CONFIG["TARGET_FPS"]  # 1/60 second
    
    def test_performance_with_10_balls(self):
        """Test performance maintains 60 FPS with 10 balls."""
        # Add 10 balls
        for i in range(10):
            ball = Ball(100 + i * 60, 100 + i * 20, 15)
            self.manager.add_ball(ball)
        
        # Measure update performance
        start_time = time.time()
        frames = 60  # Simulate 1 second at 60 FPS
        
        for _ in range(frames):
            self.manager.update_all(0.016)
            
            # Check collisions for all balls
            for ball in self.manager.get_all_balls():
                self.collision.check_ball_boundaries(ball, self.field)
        
        end_time = time.time()
        actual_time = end_time - start_time
        avg_frame_time = actual_time / frames
        
        # Should maintain close to target frame time (allow some tolerance)
        self.assertLess(avg_frame_time, self.target_frame_time * 2, 
                       f"Average frame time {avg_frame_time:.4f}s should be less than {self.target_frame_time * 2:.4f}s")
    
    def test_splitting_performance(self):
        """Test performance during ball splitting operations."""
        # Start with several large balls
        for i in range(5):
            ball = Ball(100 + i * 100, 200, 30)  # Large balls that can split
            self.manager.add_ball(ball)
        
        start_time = time.time()
        
        # Perform multiple split operations
        all_balls = self.manager.get_all_balls().copy()
        split_operations = 0
        
        for ball in all_balls:
            if ball.can_split():
                self.manager.split_ball(ball)
                split_operations += 1
        
        end_time = time.time()
        split_time = end_time - start_time
        
        # Splitting should be fast
        self.assertLess(split_time, 0.01, f"Splitting {split_operations} balls should take less than 0.01s, took {split_time:.4f}s")
        
        # Should have more balls after splitting
        self.assertGreater(self.manager.get_ball_count(), 5, "Should have more balls after splitting")
    
    def test_collision_detection_performance(self):
        """Test collision detection performance with multiple balls."""
        # Add 15 balls
        for i in range(15):
            ball = Ball(100 + i * 40, 100 + (i % 3) * 50, 12)
            self.manager.add_ball(ball)
        
        # Create rope for collision testing
        rope = Rope(400, self.field.get_ground_y(), 0)
        rope.active = True
        rope.extent = 300
        
        start_time = time.time()
        
        # Test collision detection multiple times
        for _ in range(100):  # 100 iterations
            # Check rope-ball collisions
            self.collision.check_rope_ball_splitting_collision(rope, self.manager)
            
            # Check boundary collisions for all balls
            for ball in self.manager.get_all_balls():
                self.collision.check_ball_boundaries(ball, self.field)
        
        end_time = time.time()
        collision_time = end_time - start_time
        avg_collision_time = collision_time / 100
        
        # Collision detection should be efficient
        self.assertLess(avg_collision_time, 0.001, 
                       f"Average collision time {avg_collision_time:.4f}s should be less than 0.001s")
    
    def test_memory_usage_stability(self):
        """Test that memory usage remains stable during extended play."""
        # This is a basic test - in a real scenario you'd use memory profiling tools
        initial_ball_count = 0
        
        # Simulate extended play by adding and removing many balls
        for cycle in range(10):
            # Add balls
            for i in range(5):
                ball = Ball(100 + i * 50, 100, 20)
                self.manager.add_ball(ball)
            
            current_count = self.manager.get_ball_count()
            self.assertGreaterEqual(current_count, initial_ball_count, 
                                   f"Ball count should not decrease unexpectedly in cycle {cycle}")
            
            # Split some balls
            all_balls = self.manager.get_all_balls().copy()
            for ball in all_balls[:2]:  # Split first 2 balls
                if ball.can_split():
                    self.manager.split_ball(ball)
            
            # Remove some balls (simulate small balls being destroyed)
            all_balls = self.manager.get_all_balls().copy()
            for ball in all_balls[:3]:  # Remove first 3 balls
                if ball.radius <= CONFIG["MIN_BALL_RADIUS"]:
                    self.manager.remove_ball(ball)
        
        # Final check - manager should still be functional
        final_count = self.manager.get_ball_count()
        self.assertIsInstance(final_count, int, "Ball count should be integer")
        self.assertGreaterEqual(final_count, 0, "Ball count should be non-negative")
    
    def test_rendering_performance(self):
        """Test rendering performance with multiple balls."""
        # Mock renderer for performance testing
        class MockRenderer:
            def __init__(self):
                self.draw_calls = 0
            
            def draw_circle(self, x, y, radius, color):
                self.draw_calls += 1
        
        renderer = MockRenderer()
        
        # Add 20 balls
        for i in range(20):
            ball = Ball(100 + i * 30, 100 + (i % 4) * 30, 10)
            self.manager.add_ball(ball)
        
        start_time = time.time()
        
        # Render multiple frames
        for _ in range(60):  # 60 frames
            renderer.draw_calls = 0
            self.manager.render_all(renderer)
            self.assertEqual(renderer.draw_calls, 20, "Should render all 20 balls each frame")
        
        end_time = time.time()
        render_time = end_time - start_time
        avg_frame_time = render_time / 60
        
        # Rendering should be fast
        self.assertLess(avg_frame_time, self.target_frame_time, 
                       f"Average render time {avg_frame_time:.4f}s should be less than target {self.target_frame_time:.4f}s")
    
    def test_maximum_ball_scenario(self):
        """Test performance with maximum expected ball count."""
        # Create a scenario with many balls (simulate worst case)
        max_balls = 25  # Reasonable maximum for performance
        
        for i in range(max_balls):
            ball = Ball(
                50 + (i % 10) * 70,  # Spread across width
                50 + (i // 10) * 100,  # Spread across height
                8 + (i % 3) * 4  # Varying sizes
            )
            self.manager.add_ball(ball)
        
        self.assertEqual(self.manager.get_ball_count(), max_balls, f"Should have {max_balls} balls")
        
        # Measure full game loop performance
        start_time = time.time()
        
        for frame in range(30):  # 30 frames (0.5 second)
            # Update all balls
            self.manager.update_all(0.016)
            
            # Check all collisions
            for ball in self.manager.get_all_balls():
                self.collision.check_ball_boundaries(ball, self.field)
            
            # Check win condition
            self.manager.check_win_condition()
        
        end_time = time.time()
        total_time = end_time - start_time
        avg_frame_time = total_time / 30
        
        # Should maintain reasonable performance even with max balls
        self.assertLess(avg_frame_time, self.target_frame_time * 3, 
                       f"Frame time with {max_balls} balls should be reasonable: {avg_frame_time:.4f}s")
    
    def test_worst_case_xl_split_collision_profile(self):
        """
        Profile collision detection for the worst-case Phase 5 scenario:
        an XL ball (size_level=5) fully split produces 16 XS balls.
        
        This is the hardest load the collision system will face in normal play.
        """
        # Simulate 16 XS balls spread across the field (post-split scenario)
        for i in range(16):
            ball = Ball(
                50 + (i % 8) * 90,
                100 + (i // 8) * 150,
                size_level=1,  # XS — smallest tier
                x_direction=1 if i % 2 == 0 else -1
            )
            self.manager.add_ball(ball)
        
        # Create an active rope in the middle of the field
        rope = Rope(400, self.field.get_ground_y(), CONFIG["PLAYER_HEIGHT"])
        rope.active = True
        rope.extent = 300
        
        frames = 60
        boundary_times = []
        rope_collision_times = []
        gravity_times = []
        
        for _ in range(frames):
            # Profile gravity application
            t0 = time.time()
            for ball in self.manager.get_all_balls():
                Collision.apply_gravity(ball, 0.016)
            gravity_times.append(time.time() - t0)
            
            # Profile boundary collision checks
            t0 = time.time()
            for ball in self.manager.get_all_balls():
                Collision.check_ball_boundaries(ball, self.field)
            boundary_times.append(time.time() - t0)
            
            # Profile rope-ball collision checks
            t0 = time.time()
            Collision.check_rope_ball_splitting_collision(rope, self.manager)
            rope_collision_times.append(time.time() - t0)
            
            # Update positions
            self.manager.update_all(0.016)
        
        avg_boundary = sum(boundary_times) / frames
        avg_rope = sum(rope_collision_times) / frames
        avg_gravity = sum(gravity_times) / frames
        total_per_frame = avg_boundary + avg_rope + avg_gravity
        
        # Log profiling results (visible in verbose test output)
        print(f"\n--- Collision Profile (16 XS balls, {frames} frames) ---")
        print(f"  Gravity:           {avg_gravity * 1000:.3f} ms/frame")
        print(f"  Boundary checks:   {avg_boundary * 1000:.3f} ms/frame")
        print(f"  Rope-ball checks:  {avg_rope * 1000:.3f} ms/frame")
        print(f"  Total collision:   {total_per_frame * 1000:.3f} ms/frame")
        print(f"  Budget (16.67ms):  {total_per_frame / self.target_frame_time * 100:.1f}% used")
        
        # Total collision work must fit well within one frame budget (16.67ms)
        self.assertLess(total_per_frame, self.target_frame_time,
                       f"Collision total {total_per_frame * 1000:.3f}ms exceeds frame budget")
    
    def test_cascading_split_performance(self):
        """
        Profile the full cascade: start with one XL ball, split repeatedly
        until only XS balls remain. Measures split + collision cost combined.
        """
        # Start with a single XL ball (size_level=5 → radius 80)
        xl_ball = Ball(400, 200, size_level=5, x_direction=1)
        self.manager.add_ball(xl_ball)
        
        split_time_total = 0
        
        # Cascade splits until no ball can split further
        while any(b.can_split() for b in self.manager.get_all_balls()):
            splittable = [b for b in self.manager.get_all_balls() if b.can_split()]
            for ball in splittable:
                t0 = time.time()
                self.manager.split_ball(ball)
                split_time_total += time.time() - t0
        
        final_count = self.manager.get_ball_count()
        
        # After full cascade from size 5: 2^4 = 16 XS balls
        self.assertEqual(final_count, 16,
                        f"Full XL cascade should produce 16 XS balls, got {final_count}")
        
        # Now profile one second of collision work at max ball count
        start = time.time()
        for _ in range(60):
            for ball in self.manager.get_all_balls():
                Collision.apply_gravity(ball, 0.016)
                Collision.check_ball_boundaries(ball, self.field)
            self.manager.update_all(0.016)
        elapsed = time.time() - start
        
        print(f"\n--- Cascading Split Profile ---")
        print(f"  Split cascade time: {split_time_total * 1000:.3f} ms")
        print(f"  Final ball count:   {final_count}")
        print(f"  60-frame sim time:  {elapsed * 1000:.1f} ms")
        print(f"  Avg frame time:     {elapsed / 60 * 1000:.3f} ms")
        
        # Full simulation at max load should still be fast
        self.assertLess(elapsed / 60, self.target_frame_time,
                       f"Avg frame time {elapsed / 60 * 1000:.3f}ms exceeds budget")


if __name__ == '__main__':
    unittest.main()
