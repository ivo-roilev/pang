"""
Unit tests for Phase 2 physics system.

Tests gravity, collision detection, bouncing, and game over mechanics.
"""

import unittest
import sys
import os

# Add src to path so imports work from tests directory
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from entities.ball import Ball
from entities.player import Player
from entities.field import Field
from physics.collision import Collision
from config import CONFIG


class TestBallPhysics(unittest.TestCase):
    """Test ball physics and gravity."""
    
    def setUp(self):
        """Set up test fixtures."""
        # radius=15 corresponds to size_level 3 (5 * 2^2 = 20, closest to 15)
        # We'll use size_level 2 (radius=10) as it's closer to test expectations
        self.ball = Ball(x=100, y=50, size_level=2)
        self.field = Field(800, 600, 20)
    
    def test_ball_initialization(self):
        """Test ball is initialized with correct position and velocity."""
        self.assertEqual(self.ball.position["x"], 100)
        self.assertEqual(self.ball.position["y"], 50)
        self.assertEqual(self.ball.radius, 10)  # size_level 2 = 5 * 2^1 = 10
        self.assertEqual(self.ball.velocity["x"], CONFIG["BALL_SPEED_X"])
        self.assertEqual(self.ball.velocity["y"], CONFIG["BALL_SPEED_Y"])
    
    def test_gravity_acceleration(self):
        """Test gravity increases downward velocity over time."""
        initial_velocity_y = self.ball.velocity["y"]
        Collision.apply_gravity(self.ball, delta_time=1.0)
        expected_velocity = initial_velocity_y + CONFIG["GRAVITY"] * 1.0
        self.assertEqual(self.ball.velocity["y"], expected_velocity)
    
    def test_gravity_accumulates(self):
        """Test gravity accumulates correctly over multiple frames."""
        initial_velocity_y = self.ball.velocity["y"]
        Collision.apply_gravity(self.ball, delta_time=0.1)
        Collision.apply_gravity(self.ball, delta_time=0.1)
        expected_velocity = initial_velocity_y + CONFIG["GRAVITY"] * 0.2
        self.assertEqual(self.ball.velocity["y"], expected_velocity)
    
    def test_ball_position_update(self):
        """Test ball position updates from velocity."""
        self.ball.velocity["x"] = 100  # 100 px/s
        self.ball.velocity["y"] = 50   # 50 px/s
        self.ball.update(delta_time=1.0)
        self.assertEqual(self.ball.position["x"], 200)  # 100 + 100*1.0
        self.assertEqual(self.ball.position["y"], 100)  # 50 + 50*1.0
    
    def test_ball_bounds_calculation(self):
        """Test ball bounds are calculated correctly."""
        bounds = self.ball.get_bounds()
        self.assertEqual(bounds["left"], 100 - 10)  # size_level 2 radius = 10
        self.assertEqual(bounds["right"], 100 + 10)
        self.assertEqual(bounds["top"], 50 - 10)
        self.assertEqual(bounds["bottom"], 50 + 10)


class TestWallCollision(unittest.TestCase):
    """Test ball collision with walls."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.ball = Ball(x=400, y=300, size_level=2)
        self.field = Field(800, 600, 20)
    
    def test_left_wall_collision(self):
        """Test ball bounces off left wall."""
        # Position ball at left wall with leftward velocity
        self.ball.position["x"] = 20  # At left boundary
        self.ball.velocity["x"] = -100  # Moving left
        Collision.check_ball_boundaries(self.ball, self.field)
        
        # After collision, velocity should reverse (no damping for horizontal)
        expected_velocity = 100  # No damping applied to horizontal
        self.assertAlmostEqual(self.ball.velocity["x"], expected_velocity)
        # Position should be clamped to boundary
        self.assertEqual(self.ball.position["x"], 20 + self.ball.radius)
    
    def test_right_wall_collision(self):
        """Test ball bounces off right wall."""
        # Position ball at right wall with rightward velocity
        right_bound = self.field.get_right_boundary()
        self.ball.position["x"] = right_bound
        self.ball.velocity["x"] = 100  # Moving right (away from center)
        Collision.check_ball_boundaries(self.ball, self.field)
        
        # After collision, velocity should reverse (no damping for horizontal)
        expected_velocity = -100  # No damping applied to horizontal
        self.assertAlmostEqual(self.ball.velocity["x"], expected_velocity)
        # Position should be clamped to boundary
        self.assertEqual(self.ball.position["x"], right_bound - self.ball.radius)
    
    def test_ceiling_boundary_clamp(self):
        """Test ball never reaches ceiling (gravity-bound)."""
        # Position ball at or above ceiling
        ceiling = self.field.get_ceiling_y()
        self.ball.position["y"] = ceiling - 5  # Above ceiling
        Collision.check_ball_boundaries(self.ball, self.field)
        
        # Ball should be clamped to ceiling boundary
        self.assertEqual(self.ball.position["y"], ceiling + self.ball.radius)
    
    def test_ground_collision_bounce(self):
        """Test ball bounces off ground."""
        # Position ball at ground with downward velocity
        ground = self.field.get_ground_y()
        self.ball.position["y"] = ground
        self.ball.velocity["y"] = 100  # Moving down
        Collision.check_ball_boundaries(self.ball, self.field)
        
        # After collision, vertical velocity should reverse and be damped
        expected_velocity = -100 * CONFIG["BOUNCE_DAMPING"]
        self.assertAlmostEqual(self.ball.velocity["y"], expected_velocity)
        # Position should be clamped to boundary
        self.assertEqual(self.ball.position["y"], ground - self.ball.radius)


class TestPlayerBallCollision(unittest.TestCase):
    """Test collision detection between player (rectangle) and ball (circle)."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.player = Player(
            x=150,
            y=500,
            width=CONFIG["PLAYER_WIDTH"],
            height=CONFIG["PLAYER_HEIGHT"]
        )
        self.ball = Ball(x=200, y=520, size_level=2)
    
    def test_no_collision_separated(self):
        """Test no collision when player and ball are separated."""
        # Player and ball far apart
        self.player.position["x"] = 100
        self.ball.position["x"] = 500
        collision = Collision.check_player_ball_collision(self.player, self.ball)
        self.assertFalse(collision)
    
    def test_collision_overlap(self):
        """Test collision detected when ball center is inside player rectangle."""
        # Position ball center directly inside player
        self.ball.position["x"] = self.player.position["x"] + self.player.dimensions["width"] // 2
        self.ball.position["y"] = self.player.position["y"] + self.player.dimensions["height"] // 2
        collision = Collision.check_player_ball_collision(self.player, self.ball)
        self.assertTrue(collision)
    
    def test_collision_at_edge(self):
        """Test collision when circle overlaps player edge."""
        # Position ball so it overlaps player's top edge slightly
        player_top = self.player.position["y"]
        player_center_x = self.player.position["x"] + self.player.dimensions["width"] // 2
        
        # Ball overlapping the top edge slightly (circle center is just inside radius distance)
        self.ball.position["x"] = player_center_x
        self.ball.position["y"] = player_top - self.ball.radius + 1  # 1 pixel overlap
        collision = Collision.check_player_ball_collision(self.player, self.ball)
        self.assertTrue(collision)
    
    def test_no_collision_above_player(self):
        """Test no collision when ball is completely above player."""
        player_top = self.player.position["y"]
        player_center_x = self.player.position["x"] + self.player.dimensions["width"] // 2
        
        # Ball completely above player (more than radius distance)
        self.ball.position["x"] = player_center_x
        self.ball.position["y"] = player_top - self.ball.radius - 5
        collision = Collision.check_player_ball_collision(self.player, self.ball)
        self.assertFalse(collision)
    
    def test_no_collision_corner_gap(self):
        """Test no collision when ball is in corner gap (circle vs rectangle)."""
        # Position ball in the diagonal corner area where AABB would collide but circle doesn't
        player_right = self.player.position["x"] + self.player.dimensions["width"]
        player_top = self.player.position["y"]
        
        # Ball center at corner, but circle doesn't touch rectangle
        # Distance from corner to ball center must be > radius
        distance = self.ball.radius + 2
        self.ball.position["x"] = player_right + distance * 0.707  # ~45 degrees
        self.ball.position["y"] = player_top - distance * 0.707
        collision = Collision.check_player_ball_collision(self.player, self.ball)
        self.assertFalse(collision)


class TestFieldBoundaries(unittest.TestCase):
    """Test field boundary methods."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.field = Field(800, 600, 20)
    
    def test_left_boundary(self):
        """Test left boundary is wall thickness."""
        self.assertEqual(self.field.get_left_boundary(), 20)
    
    def test_right_boundary(self):
        """Test right boundary is width - wall thickness."""
        self.assertEqual(self.field.get_right_boundary(), 780)
    
    def test_ceiling_boundary(self):
        """Test ceiling boundary is wall thickness."""
        self.assertEqual(self.field.get_ceiling_y(), 20)
    
    def test_ground_boundary(self):
        """Test ground boundary is height - wall thickness."""
        self.assertEqual(self.field.get_ground_y(), 580)


if __name__ == "__main__":
    unittest.main()
