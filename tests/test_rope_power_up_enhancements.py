"""
Unit tests for rope power-up enhancements.
"""

import unittest
from unittest.mock import Mock, patch
from src.entities.rope import Rope
from src.entities.player import Player
from config import CONFIG


class TestRopePowerUpEnhancements(unittest.TestCase):
    """Test cases for rope system power-up enhancements."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.ground_y = CONFIG["FIELD_HEIGHT"] - CONFIG["WALL_THICKNESS"]
        self.rope = Rope(x=100, ground_y=self.ground_y, initial_extent=CONFIG["PLAYER_HEIGHT"])
    
    def test_rope_initialization_with_power_up_flags(self):
        """Test rope initializes with power-up flags."""
        self.assertFalse(self.rope.is_anchor)
        self.assertTrue(self.rope.active)
    
    def test_anchor_rope_flag(self):
        """Test anchor rope flag functionality."""
        # Set anchor flag
        self.rope.is_anchor = True
        self.assertTrue(self.rope.is_anchor)
        
        # Clear anchor flag
        self.rope.is_anchor = False
        self.assertFalse(self.rope.is_anchor)
    
    def test_rope_can_have_anchor_flag_false(self):
        """Test rope can have anchor flag as normal rope."""
        self.rope.is_anchor = False
        
        self.assertFalse(self.rope.is_anchor)
        # Should still be a normal rope
        self.assertTrue(self.rope.active)
    
    def test_rope_position_unaffected_by_flags(self):
        """Test power-up flags don't affect rope position."""
        initial_x = self.rope.position["x"]
        initial_y = self.rope.position["y"]
        initial_extent = self.rope.extent
        
        # Set flags
        self.rope.is_anchor = True
        
        # Position should be unchanged
        self.assertEqual(self.rope.position["x"], initial_x)
        self.assertEqual(self.rope.position["y"], initial_y)
        self.assertEqual(self.rope.extent, initial_extent)
    
    def test_rope_movement_unaffected_by_flags(self):
        """Test power-up flags don't affect rope movement."""
        # Set flags
        self.rope.is_anchor = True
        
        initial_extent = self.rope.extent
        
        # Update rope
        self.rope.update(0.1)
        
        # Should extend normally
        expected_extent = initial_extent + CONFIG["ROPE_SPEED"] * 0.1
        self.assertAlmostEqual(self.rope.extent, expected_extent, places=1)
    
    def test_rope_deactivation_unaffected_by_flags(self):
        """Test power-up flags don't affect rope deactivation."""
        # Set flags
        self.rope.is_anchor = True
        
        # Deactivate rope
        self.rope.deactivate()
        
        # Should be inactive but flags preserved
        self.assertFalse(self.rope.active)
        self.assertTrue(self.rope.is_anchor)


class TestMultiRopeSystem(unittest.TestCase):
    """Test cases for multi-rope system enhancements."""
    
    def setUp(self):
        """Set up test fixtures."""
        # Create mock game with multi-rope support
        self.game = Mock()
        self.game.ropes = []
        self.game.player = Mock()
        self.game.player.max_ropes = 3
        self.game.field = Mock()
        self.game.field.get_ground_y.return_value = 550
        
        # Import actual game methods for testing
        from game import Game
        self.real_game = Game()
        self.real_game.init()
        self.real_game.player.max_ropes = 3
    
    def test_can_shoot_with_no_ropes(self):
        """Test can shoot rope when no ropes exist."""
        self.real_game.ropes = []
        self.assertTrue(self.real_game.can_shoot_rope())
    
    def test_can_shoot_under_limit(self):
        """Test can shoot rope when under max ropes limit."""
        # Add one rope
        rope = Rope(100, 550, CONFIG["PLAYER_HEIGHT"])
        rope.active = True
        self.real_game.ropes = [rope]
        
        self.assertTrue(self.real_game.can_shoot_rope())
    
    def test_cannot_shoot_at_limit(self):
        """Test cannot shoot rope when at max ropes limit."""
        # Add max number of ropes
        ropes = []
        for i in range(3):
            rope = Rope(100 + i * 50, 550, CONFIG["PLAYER_HEIGHT"])
            rope.active = True
            ropes.append(rope)
        
        self.real_game.ropes = ropes
        self.assertFalse(self.real_game.can_shoot_rope())
    
    def test_create_rope_increases_count(self):
        """Test creating rope increases rope count."""
        initial_count = len(self.real_game.ropes)
        
        self.real_game.create_rope(200)
        
        self.assertEqual(len(self.real_game.ropes), initial_count + 1)
    
    def test_create_rope_respects_limit(self):
        """Test rope creation respects max ropes limit."""
        # Fill to max capacity
        for i in range(3):
            self.real_game.create_rope(100 + i * 50)
        
        # Try to create one more
        result = self.real_game.create_rope(300)
        
        self.assertFalse(result)
        self.assertEqual(len(self.real_game.ropes), 3)
    
    def test_remove_specific_rope(self):
        """Test removing a specific rope."""
        # Create multiple ropes
        rope1 = Rope(100, 550, CONFIG["PLAYER_HEIGHT"])
        rope2 = Rope(200, 550, CONFIG["PLAYER_HEIGHT"])
        rope3 = Rope(300, 550, CONFIG["PLAYER_HEIGHT"])
        
        self.real_game.ropes = [rope1, rope2, rope3]
        
        # Remove middle rope
        self.real_game.remove_rope(rope2)
        
        self.assertEqual(len(self.real_game.ropes), 2)
        self.assertIn(rope1, self.real_game.ropes)
        self.assertIn(rope3, self.real_game.ropes)
        self.assertNotIn(rope2, self.real_game.ropes)
    
    def test_remove_all_ropes(self):
        """Test removing all ropes."""
        # Create multiple ropes
        for i in range(3):
            self.real_game.create_rope(100 + i * 50)
        
        # Remove all
        self.real_game.remove_rope()
        
        self.assertEqual(len(self.real_game.ropes), 0)
        self.assertFalse(self.real_game.is_rope_active())
    
    def test_is_rope_active_with_multiple_ropes(self):
        """Test is_rope_active with multiple ropes."""
        # No ropes
        self.real_game.ropes = []
        self.assertFalse(self.real_game.is_rope_active())
        
        # One active rope
        rope = Rope(100, 550, CONFIG["PLAYER_HEIGHT"])
        rope.active = True
        self.real_game.ropes = [rope]
        self.assertTrue(self.real_game.is_rope_active())
        
        # Multiple active ropes
        rope2 = Rope(200, 550, CONFIG["PLAYER_HEIGHT"])
        rope2.active = True
        self.real_game.ropes.append(rope2)
        self.assertTrue(self.real_game.is_rope_active())
        
        # Only inactive ropes
        rope.active = False
        rope2.active = False
        self.assertFalse(self.real_game.is_rope_active())


class TestSpecialRopeBehaviors(unittest.TestCase):
    """Test cases for special rope behaviors."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.game = Mock()
        self.game.ropes = []
        self.game.ball_manager = Mock()
        self.game.particle_system = Mock()
        
        # Create mock balls
        self.ball1 = Mock()
        self.ball1.position = {"x": 100, "y": 200}
        self.ball1.get_color.return_value = (255, 0, 0)
        
        self.ball2 = Mock()
        self.ball2.position = {"x": 200, "y": 150}
        self.ball2.get_color.return_value = (0, 255, 0)
        
        self.game.ball_manager.get_all_balls.return_value = [self.ball1, self.ball2]
        
        # Import actual game methods
        from game import Game
        self.real_game = Game()
        self.real_game.init()
        self.real_game.ball_manager = self.game.ball_manager
        self.real_game.particle_system = self.game.particle_system
    
    def test_normal_rope_removed_on_collision(self):
        """Test normal rope is removed on ball collision."""
        # Create normal rope
        rope = Rope(100, 550, CONFIG["PLAYER_HEIGHT"])
        rope.is_anchor = False
        rope.active = True
        
        # Mock ball manager split_ball method
        self.real_game.ball_manager = Mock()
        
        # Handle collision
        self.real_game.handle_rope_ball_collision_with_ball(self.ball1, rope)
        
        # Rope should be removed
        self.assertFalse(rope.active)
        self.real_game.ball_manager.split_ball.assert_called_once_with(self.ball1)
    
    def test_anchor_rope_removed_on_ball_collision(self):
        """Test anchor rope is removed on ball collision."""
        # Create anchor rope
        rope = Rope(100, 550, CONFIG["PLAYER_HEIGHT"])
        rope.is_anchor = True
        rope.active = True
        
        # Mock ball manager split_ball method
        self.real_game.ball_manager = Mock()
        
        # Handle collision
        self.real_game.handle_rope_ball_collision_with_ball(self.ball1, rope)
        
        # Rope should be removed
        self.assertFalse(rope.active)
        self.real_game.ball_manager.split_ball.assert_called_once_with(self.ball1)
    
    def test_rope_creation_applies_power_up_effects(self):
        """Test rope creation applies power-up effects from player."""
        # Set player power-up flags
        self.real_game.player.anchor_rope = True
        
        # Create rope
        result = self.real_game.create_rope(100)
        
        self.assertTrue(result)
        self.assertEqual(len(self.real_game.ropes), 1)
        
        # Check rope has anchor effect
        rope = self.real_game.ropes[0]
        self.assertTrue(rope.is_anchor)
        
        # Anchor effect persists (not consumed per shot)
        self.assertTrue(self.real_game.player.anchor_rope)
    
    def test_rope_creation_applies_anchor_effect(self):
        """Test rope creation applies anchor effect from player."""
        # Set player anchor flag
        self.real_game.player.anchor_rope = True
        
        # Create rope
        result = self.real_game.create_rope(100)
        
        self.assertTrue(result)
        self.assertEqual(len(self.real_game.ropes), 1)
        
        # Check rope has anchor effect
        rope = self.real_game.ropes[0]
        self.assertTrue(rope.is_anchor)
        
        # Anchor effect persists (not consumed per shot)
        self.assertTrue(self.real_game.player.anchor_rope)
    
    def test_anchor_persists_across_shots(self):
        """Test anchor effect persists — all ropes are anchor ropes while active."""
        # Set player to have multi-rope and anchor
        self.real_game.player.max_ropes = 3
        self.real_game.player.anchor_rope = True
        
        # First rope picks up the anchor effect
        self.real_game.create_rope(100)
        # Second rope should also be anchor (effect persists)
        self.real_game.create_rope(200)
        
        self.assertEqual(len(self.real_game.ropes), 2)
        self.assertTrue(self.real_game.ropes[0].is_anchor)
        self.assertTrue(self.real_game.ropes[1].is_anchor)
        
        # Effect should still be active
        self.assertTrue(self.real_game.player.anchor_rope)
    
    def test_anchored_rope_blocks_shot_in_single_rope_mode(self):
        """Test that an anchored ceiling rope blocks further shots when max_ropes == 1.

        Anchor Rope power-up does not increase max_ropes (stays at 1).  Once
        the player's single rope reaches the ceiling and becomes anchored it
        must still occupy the firing slot — otherwise the player could keep
        spawning anchor ropes indefinitely.
        """
        rope = Rope(100, 550, CONFIG["PLAYER_HEIGHT"])
        rope.is_anchor = True
        rope.anchored = True   # rope has reached the ceiling
        rope.active = True
        self.real_game.ropes = [rope]

        # Single-rope mode (default and Anchor Rope): anchored rope blocks shot
        self.real_game.player.max_ropes = 1
        self.assertFalse(self.real_game.can_shoot_rope())

    def test_anchored_rope_does_not_block_new_shots_in_multi_rope_mode(self):
        """Test an anchored ceiling rope does NOT block new shots in multi-rope mode.

        With Multi-Rope active (max_ropes > 1) anchored ropes act as static
        ceiling barriers — the player can fire additional rising ropes up to
        the max_ropes limit while old anchored ones stay in place.
        """
        rope = Rope(100, 550, CONFIG["PLAYER_HEIGHT"])
        rope.is_anchor = True
        rope.anchored = True   # rope has reached the ceiling
        rope.active = True
        self.real_game.ropes = [rope]

        # Multi-rope mode: anchored rope does NOT count toward the limit
        self.real_game.player.max_ropes = 3
        self.assertTrue(self.real_game.can_shoot_rope())


if __name__ == '__main__':
    unittest.main()
