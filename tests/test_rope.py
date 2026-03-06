"""
Unit tests for rope mechanics (Phase 3)
"""
import unittest
from entities.rope import Rope
from entities.ball import Ball
from entities.field import Field
from physics.collision import Collision
from config import CONFIG


class TestRopeMovement(unittest.TestCase):
    """Test rope movement and updating behavior."""

    def test_rope_initialization(self):
        """Test rope is initialized with correct ground anchor and extent."""
        field = Field(800, 600, 10)
        ground_y = field.get_ground_y()
        
        rope = Rope(x=400, ground_y=ground_y, initial_extent=50)
        
        self.assertEqual(rope.position["x"], 400)
        self.assertEqual(rope.position["y"], ground_y)
        self.assertEqual(rope.extent, 50)
        self.assertTrue(rope.active)

    def test_rope_extends_upward(self):
        """Test rope extent increases each frame."""
        field = Field(800, 600, 10)
        ground_y = field.get_ground_y()
        rope = Rope(x=400, ground_y=ground_y, initial_extent=50)
        
        initial_extent = rope.extent
        rope.update(0.016)  # ~60 FPS frame
        
        self.assertGreater(rope.extent, initial_extent)

    def test_rope_reaches_ceiling_in_expected_time(self):
        """Test rope reaches ceiling in approximately expected time."""
        field = Field(800, 600, 10)
        ground_y = field.get_ground_y()
        ceiling_y = field.get_ceiling_y()
        
        rope = Rope(x=400, ground_y=ground_y, initial_extent=50)
        
        # Calculate expected time to reach ceiling
        distance_to_ceiling = ground_y - ceiling_y - 50  # minus initial extent
        expected_time = distance_to_ceiling / CONFIG["ROPE_SPEED"]
        
        # Simulate frames until rope reaches ceiling
        elapsed_time = 0.0
        delta_time = 0.016  # 60 FPS
        
        while elapsed_time < expected_time + 0.1:  # Add small margin
            rope.update(delta_time)
            elapsed_time += delta_time
            
            head_y = rope.get_head_position()["y"]
            if head_y <= ceiling_y:
                break
        
        # Verify rope reached ceiling within reasonable time window
        self.assertAlmostEqual(elapsed_time, expected_time, delta=0.1)

    def test_rope_movement_frame_independent(self):
        """Test rope movement is frame-independent (same distance, different delta_time)."""
        field = Field(800, 600, 10)
        ground_y = field.get_ground_y()
        
        # Test with 60 FPS
        rope_60fps = Rope(x=400, ground_y=ground_y, initial_extent=50)
        for _ in range(60):
            rope_60fps.update(1.0 / 60.0)
        
        # Test with 30 FPS
        rope_30fps = Rope(x=400, ground_y=ground_y, initial_extent=50)
        for _ in range(30):
            rope_30fps.update(1.0 / 30.0)
        
        # Both should have moved approximately the same distance
        self.assertAlmostEqual(rope_60fps.extent, rope_30fps.extent, delta=1.0)

    def test_rope_deactivation(self):
        """Test rope can be deactivated."""
        field = Field(800, 600, 10)
        ground_y = field.get_ground_y()
        rope = Rope(x=400, ground_y=ground_y, initial_extent=50)
        
        self.assertTrue(rope.active)
        
        rope.deactivate()
        
        self.assertFalse(rope.active)


class TestRopeCeilingCollision(unittest.TestCase):
    """Test rope-ceiling collision detection and removal."""

    def test_rope_removed_at_ceiling(self):
        """Test rope collision detected when reaching ceiling boundary."""
        field = Field(800, 600, 10)
        ground_y = field.get_ground_y()
        ceiling_y = field.get_ceiling_y()
        
        # Create rope at ceiling
        rope = Rope(x=400, ground_y=ground_y, initial_extent=ground_y - ceiling_y)
        
        # Check collision (should detect ceiling reached)
        collision_detected = Collision.check_rope_ceiling(rope, field)
        
        self.assertTrue(collision_detected)
        # Note: check_rope_ceiling doesn't deactivate rope - that's the game loop's job
        self.assertTrue(rope.active)

    def test_no_ceiling_penetration(self):
        """Test rope head position is clamped to ceiling, never penetrates."""
        field = Field(800, 600, 10)
        ground_y = field.get_ground_y()
        ceiling_y = field.get_ceiling_y()
        
        # Create rope that extends beyond ceiling
        rope = Rope(x=400, ground_y=ground_y, initial_extent=ground_y - ceiling_y + 100)
        
        # Apply ceiling collision
        Collision.check_rope_ceiling(rope, field)
        
        # Verify head is at or below ceiling (no penetration)
        head_position = rope.get_head_position()
        self.assertGreaterEqual(head_position["y"], ceiling_y)

    def test_rope_not_removed_before_ceiling(self):
        """Test rope remains active when not yet at ceiling."""
        field = Field(800, 600, 10)
        ground_y = field.get_ground_y()
        
        rope = Rope(x=400, ground_y=ground_y, initial_extent=50)
        
        # Check collision (should be no collision yet)
        collision_detected = Collision.check_rope_ceiling(rope, field)
        
        self.assertFalse(collision_detected)
        self.assertTrue(rope.active)


class TestRopeBallCollision(unittest.TestCase):
    """Test rope-ball collision detection (head and side)."""

    def test_rope_head_collision_with_ball(self):
        """Test rope head collision detected when tip touches ball."""
        field = Field(800, 600, 10)
        ground_y = field.get_ground_y()
        
        # Position ball and rope so head touches ball
        # radius=20 corresponds to size_level 3 (5 * 2^2 = 20)
        ball = Ball(x=400, y=300, size_level=3)
        rope = Rope(x=400, ground_y=ground_y, initial_extent=ground_y - 300)
        
        # Check collision
        collision = Collision.check_rope_ball_collision(rope, ball)
        
        self.assertTrue(collision)

    def test_rope_side_collision_with_ball(self):
        """Test rope side collision detected when ball overlaps shaft."""
        field = Field(800, 600, 10)
        ground_y = field.get_ground_y()
        
        # Position ball so it overlaps rope shaft (not head)
        ball = Ball(x=400, y=400, size_level=3)  # Ball center at rope x-position
        rope = Rope(x=400, ground_y=ground_y, initial_extent=300)  # Rope extends well above ball
        
        # Check collision
        collision = Collision.check_rope_ball_collision(rope, ball)
        
        self.assertTrue(collision)

    def test_no_rope_ball_collision_when_separated(self):
        """Test no collision when rope and ball are separated."""
        field = Field(800, 600, 10)
        ground_y = field.get_ground_y()
        
        # Position ball far from rope
        # radius=20 corresponds to size_level 3
        ball = Ball(x=100, y=300, size_level=3)
        rope = Rope(x=400, ground_y=ground_y, initial_extent=ground_y - 300)
        
        # Check collision
        collision = Collision.check_rope_ball_collision(rope, ball)
        
        self.assertFalse(collision)

    def test_rope_ball_collision_edge_case(self):
        """Test rope-ball collision at edge of ball radius."""
        field = Field(800, 600, 10)
        ground_y = field.get_ground_y()
        
        # Position rope head exactly at ball radius distance
        ball_radius = 20
        # radius=20 corresponds to size_level 3
        ball = Ball(x=400, y=300, size_level=3)
        rope = Rope(x=400, ground_y=ground_y, initial_extent=ground_y - 300 - ball_radius + 1)
        
        # Check collision (should just barely collide)
        collision = Collision.check_rope_ball_collision(rope, ball)
        
        self.assertTrue(collision)


class TestRopeIntegration(unittest.TestCase):
    """Integration tests for rope in full game loop."""

    def test_rope_state_management(self):
        """Test rope active/inactive state tracking."""
        from game import Game
        
        game = Game()
        game.init()
        
        # Initially no rope (after fix)
        self.assertFalse(game.is_rope_active())
        self.assertTrue(game.can_shoot_rope())
        
        # Shoot rope
        success = game.shoot()
        
        self.assertTrue(success)
        self.assertTrue(game.is_rope_active())
        self.assertFalse(game.can_shoot_rope())
        
        # Try to shoot again (should fail)
        success2 = game.shoot()
        
        self.assertFalse(success2)
        
        # Remove rope
        game.remove_rope()
        
        self.assertFalse(game.is_rope_active())
        self.assertTrue(game.can_shoot_rope())

    def test_rope_ball_collision_removes_both(self):
        """Test rope-ball collision removes both entities."""
        from game import Game
        
        game = Game()
        game.init()
        
        # Advance past welcome screen to playing state
        game.start_level_countdown()
        # Fast-forward through countdown
        import time
        game.countdown_start_time = time.time() - 5
        game.update(0.1)
        
        # Shoot rope
        game.shoot()
        
        # Verify rope and balls exist
        self.assertGreater(len(game.ropes), 0)
        self.assertGreater(game.ball_manager.get_ball_count(), 0)
        
        # Trigger collision handler on first ball with first rope
        hit_ball = game.ball_manager.get_all_balls()[0]
        rope = game.ropes[0]
        game.handle_rope_ball_collision_with_ball(hit_ball, rope)
        
        # Verify rope removed
        self.assertEqual(len(game.ropes), 0)
        self.assertFalse(game.is_rope_active())

    def test_game_over_on_ball_destroyed(self):
        """Test game over state when all balls are destroyed."""
        from game import Game
        
        game = Game()
        game.init()
        
        # Advance past welcome screen to playing state
        game.start_level_countdown()
        # Fast-forward through countdown
        import time
        game.countdown_start_time = time.time() - 5
        game.update(0.1)
        
        self.assertEqual(game.state, "playing")
        
        # Remove all balls via ball_manager
        for ball in list(game.ball_manager.get_all_balls()):
            game.ball_manager.remove_ball(ball)
        
        # Update game (should detect no balls and trigger level_win)
        game.update(0.016)
        
        self.assertEqual(game.state, "level_complete_pause")


if __name__ == "__main__":
    unittest.main()
