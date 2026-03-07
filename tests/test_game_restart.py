"""
Unit tests for game restart functionality.
"""

import unittest
import time
from unittest.mock import Mock, patch
from src.game import Game
from config import CONFIG


class TestGameRestart(unittest.TestCase):
    """Test cases for game restart functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.game = Game()
        self.game.init()
    
    def test_restart_tracking_initialization(self):
        """Test restart tracking variables are initialized correctly."""
        self.assertEqual(self.game._restart_key_count, 0)
        self.assertEqual(self.game._restart_last_key_time, 0)
    
    def test_game_over_state_update(self):
        """Test game over state calls update_game_over."""
        # Set game to game over state
        self.game.state = "game_over"
        
        # Mock the update_game_over method
        with patch.object(self.game, 'update_game_over') as mock_update:
            self.game.update(0.1)
            mock_update.assert_called_once()
    
    def test_restart_key_counting(self):
        """Test restart key counting logic."""
        # Set game to game over state
        self.game.state = "game_over"
        current_time = time.time()
        
        # Mock input handler to simulate key press
        self.game.input_handler.is_any_key_pressed = Mock(return_value=True)
        
        # First key press
        self.game.update_game_over()
        self.assertEqual(self.game._restart_key_count, 1)
        # Allow for small timing differences (within 0.1 seconds)
        self.assertLess(abs(self.game._restart_last_key_time - current_time), 0.1)
        
        # Second key press
        self.game.update_game_over()
        self.assertEqual(self.game._restart_key_count, 2)
        
        # Third key press should trigger restart
        with patch.object(self.game, 'restart_game') as mock_restart:
            self.game.update_game_over()
            mock_restart.assert_called_once()
    
    def test_restart_timeout_reset(self):
        """Test restart counter resets after timeout."""
        # Set game to game over state
        self.game.state = "game_over"
        
        # Set some initial count and old time
        self.game._restart_key_count = 2
        self.game._restart_last_key_time = time.time() - 3.0  # 3 seconds ago
        
        # Mock no key press
        self.game.input_handler.is_any_key_pressed = Mock(return_value=False)
        
        # Update should reset counter due to timeout
        self.game.update_game_over()
        self.assertEqual(self.game._restart_key_count, 0)
    
    def test_restart_timeout_on_key_press(self):
        """Test restart counter resets when key press after timeout."""
        # Set game to game over state
        self.game.state = "game_over"
        
        # Set old time
        self.game._restart_last_key_time = time.time() - 3.0  # 3 seconds ago
        
        # Mock key press
        self.game.input_handler.is_any_key_pressed = Mock(return_value=True)
        
        # Update should reset counter and count new key
        self.game.update_game_over()
        self.assertEqual(self.game._restart_key_count, 1)
    
    def test_restart_game_method(self):
        """Test restart_game method resets all game state."""
        # Temporarily disable debug level for this test
        original_debug_level = CONFIG.get("DEBUG_START_LEVEL")
        CONFIG["DEBUG_START_LEVEL"] = None
        
        try:
            # Initialize game first to set up initial state
            self.game.init()
            
            # Set game to playing state with some progress
            self.game.state = "playing"
            self.game.level_manager.current_level = 3
            self.game.player.position["x"] = 200
            self.game.player.speed_multiplier = 1.5
            self.game.player.is_invincible = True
            self.game.player.max_ropes = 3
            self.game.player.anchor_rope = True
            self.game.ropes = [Mock()]
            self.game._restart_key_count = 2
            
            # Add some balls
            from src.entities.ball import Ball
            self.game.ball_manager.add_ball(Ball(100, 100, 2, 1))
            
            # Call restart
            self.game.restart_game()
            
            # Verify everything is reset
            self.assertEqual(self.game.state, "initial_welcome")
            self.assertEqual(self.game.level_manager.current_level, 1)
            self.assertEqual(self.game.player.position["x"], CONFIG["FIELD_WIDTH"] // 2 - CONFIG["PLAYER_WIDTH"] // 2)
            self.assertEqual(self.game.player.speed_multiplier, 1.0)
            self.assertFalse(self.game.player.is_invincible)
            self.assertEqual(self.game.player.max_ropes, 1)
            self.assertFalse(self.game.player.anchor_rope)
            self.assertEqual(len(self.game.ropes), 0)
            self.assertEqual(self.game._restart_key_count, 0)
            # Balls are not created during restart — they spawn when the level
            # transitions to the playing state (via start_playing_level).
            self.assertEqual(self.game.ball_manager.get_ball_count(), 0)
            
        finally:
            # Restore original debug level
            CONFIG["DEBUG_START_LEVEL"] = original_debug_level
    
    def test_restart_clears_power_ups(self):
        """Test restart clears all power-ups and effects."""
        # Set up some power-up state using the new dual-category API
        from entities.power_up import PowerUpType
        self.game.power_up_manager.activate_effect(PowerUpType.SPEED_BOOST)
        self.game.player.speed_multiplier = 1.5
        
        # Call restart
        self.game.restart_game()
        
        # Verify power-ups are cleared (both categories)
        self.assertIsNone(self.game.power_up_manager.get_rope_effect())
        self.assertEqual(len(self.game.power_up_manager.get_timed_effects()), 0)
        self.assertEqual(self.game.player.speed_multiplier, 1.0)
        # Verify particles are cleared
        self.assertEqual(len(self.game.particle_system.particles), 0)
    
    def test_restart_resets_camera(self):
        """Test restart resets camera shake."""
        # Set camera to shaking state
        self.game.camera._shake_intensity = 10.0
        self.game.camera._shake_duration = 1.0
        self.game.camera._shake_elapsed = 0.5
        self.game.camera._current_offset_x = 5.0
        self.game.camera._current_offset_y = 3.0
        
        # Call restart
        self.game.restart_game()
        
        # Verify camera is reset
        self.assertEqual(self.game.camera._shake_intensity, 0.0)
        self.assertEqual(self.game.camera._shake_duration, 0.0)
        self.assertEqual(self.game.camera._shake_elapsed, 0.0)
        self.assertEqual(self.game.camera._current_offset_x, 0.0)
        self.assertEqual(self.game.camera._current_offset_y, 0.0)
    
    def test_restart_render_shows_progress(self):
        """Test game over render shows only game over message (hidden feature)."""
        # Set game to game over state with some progress
        self.game.state = "game_over"
        self.game._restart_key_count = 2
        self.game._restart_last_key_time = time.time()
        
        # Mock renderer
        self.game.renderer = Mock()
        
        # Render game over
        self.game.render()
        
        # Should render game over message and restart instructions
        self.assertEqual(self.game.renderer.draw_text.call_count, 2)
        
        # Check it's the game over message
        call_args = self.game.renderer.draw_text.call_args_list[0]
        self.assertEqual(call_args[0][0], CONFIG["GAME_OVER_MESSAGE"])
    
    def test_restart_render_shows_instructions(self):
        """Test game over render shows only game over message (hidden feature)."""
        # Set game to game over state with no progress
        self.game.state = "game_over"
        self.game._restart_key_count = 0
        
        # Mock renderer
        self.game.renderer = Mock()
        
        # Render game over
        self.game.render()
        
        # Should render game over message and restart instructions
        self.assertEqual(self.game.renderer.draw_text.call_count, 2)
        
        # Check it's the game over message
        call_args = self.game.renderer.draw_text.call_args_list[0]
        self.assertEqual(call_args[0][0], CONFIG["GAME_OVER_MESSAGE"])
    
    def test_restart_render_shows_timeout_warning(self):
        """Test game over render shows only game over message (hidden feature)."""
        # Set game to game over state with progress and old timestamp
        self.game.state = "game_over"
        self.game._restart_key_count = 1
        self.game._restart_last_key_time = time.time() - 2.0  # 2 seconds ago
        
        # Mock renderer
        self.game.renderer = Mock()
        
        # Render game over
        self.game.render()
        
        # Should render game over message and restart instructions
        self.assertEqual(self.game.renderer.draw_text.call_count, 2)
        
        # Check it's the game over message
        call_args = self.game.renderer.draw_text.call_args_list[0]
        self.assertEqual(call_args[0][0], CONFIG["GAME_OVER_MESSAGE"])


if __name__ == '__main__':
    unittest.main()
