"""
Unit tests for collision detection and response.

Tests the Collision class to ensure player boundaries are properly enforced.
"""

import unittest
import sys
import os

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from physics.collision import Collision
from entities.player import Player
from entities.field import Field


class TestCollision(unittest.TestCase):
    """Test cases for collision detection."""
    
    def setUp(self):
        """Set up test fixtures."""
        # Create a test field (800x600, 10px walls)
        self.field = Field(width=800, height=600, wall_thickness=10)
        
        # Create a test player (40x60 at center)
        self.player = Player(x=380, y=530, width=40, height=60)
    
    def test_left_boundary_collision(self):
        """Test that player stops at left wall."""
        # Move player past left boundary
        self.player.position["x"] = 5  # Less than wall_thickness (10)
        self.player.velocity["x"] = -100  # Moving left
        
        # Apply collision check
        Collision.check_player_boundaries(self.player, self.field)
        
        # Player should be clamped to left boundary
        self.assertEqual(self.player.position["x"], 10)
        # Velocity should be reset
        self.assertEqual(self.player.velocity["x"], 0)
    
    def test_right_boundary_collision(self):
        """Test that player stops at right wall."""
        # Move player past right boundary
        # Right wall starts at 790 (800 - 10)
        # Player right edge = x + width
        self.player.position["x"] = 755  # Player right edge at 795 (past 790)
        self.player.velocity["x"] = 100  # Moving right
        
        # Apply collision check
        Collision.check_player_boundaries(self.player, self.field)
        
        # Player should be clamped so right edge aligns with boundary
        # x = 790 - 40 = 750
        self.assertEqual(self.player.position["x"], 750)
        # Velocity should be reset
        self.assertEqual(self.player.velocity["x"], 0)
    
    def test_no_collision_in_middle(self):
        """Test that player is unaffected when not at boundaries."""
        # Player in middle of field
        original_x = 400
        original_velocity = 50
        self.player.position["x"] = original_x
        self.player.velocity["x"] = original_velocity
        
        # Apply collision check
        Collision.check_player_boundaries(self.player, self.field)
        
        # Position and velocity should be unchanged
        self.assertEqual(self.player.position["x"], original_x)
        self.assertEqual(self.player.velocity["x"], original_velocity)
    
    def test_exactly_at_left_boundary(self):
        """Test player already at left boundary stays there."""
        self.player.position["x"] = 10  # Exactly at boundary
        self.player.velocity["x"] = -50
        
        Collision.check_player_boundaries(self.player, self.field)
        
        # Should remain at boundary
        self.assertEqual(self.player.position["x"], 10)
    
    def test_exactly_at_right_boundary(self):
        """Test player already at right boundary stays there."""
        self.player.position["x"] = 750  # Right edge exactly at 790
        self.player.velocity["x"] = 50
        
        Collision.check_player_boundaries(self.player, self.field)
        
        # Should remain at boundary
        self.assertEqual(self.player.position["x"], 750)


if __name__ == '__main__':
    unittest.main()
