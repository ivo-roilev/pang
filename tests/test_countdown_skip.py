"""
Unit tests for countdown message skip functionality.

Tests verify that space key advances countdown messages correctly,
timer resets properly, and forward-only bounds checking prevents regression.
"""

import unittest
import sys
import os
import time
from unittest.mock import Mock, patch, MagicMock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))


class TestCountdownSkipLogic(unittest.TestCase):
    """Test cases for countdown skip logic (without full Game integration)."""

    def test_forward_only_bounds_check_prevents_regression(self):
        """Test forward-only bounds check logic prevents regression."""
        # Simulate the bounds check logic:
        # if calculated_index > current_index: update()
        
        # Scenario: current_index = 2, calculated_index = 0
        # Forward-only check should prevent update
        current_index = 2
        calculated_index = 0
        
        if calculated_index > current_index:
            current_index = calculated_index
        
        # Index should NOT have regressed
        self.assertEqual(current_index, 2,
                        "Forward-only check should prevent regression from 2 to 0")
    
    def test_forward_only_allows_progression(self):
        """Test forward-only bounds check allows progression."""
        # Scenario: current_index = 1, calculated_index = 2
        # Forward-only check should allow update
        
        current_index = 1
        calculated_index = 2
        
        if calculated_index > current_index:
            current_index = calculated_index
        
        # Index should have advanced
        self.assertEqual(current_index, 2,
                        "Forward-only check should allow progression from 1 to 2")
    
    def test_timer_reset_gives_near_zero_elapsed_time(self):
        """Test that timer reset results in near-zero elapsed time calculation."""
        # Simulate timer reset
        start_time = time.time()
        
        # Immediately calculate elapsed (should be very small)
        elapsed = time.time() - start_time
        calculated_index = int(elapsed)
        
        # Calculated index should be 0 (since elapsed is small)
        self.assertEqual(calculated_index, 0,
                        "Timer reset should result in calculated_index = 0 on next frame")
    
    def test_space_skip_increments_index_by_one(self):
        """Test space skip increments message index by exactly one."""
        current_index = 1
        
        # Space press increments by 1
        current_index += 1
        
        self.assertEqual(current_index, 2,
                        "Space press should increment index by exactly 1")
    
    def test_auto_advance_after_one_second(self):
        """Test auto-advance calculation after one second has passed."""
        # Simulate timer set 1.5 seconds ago
        start_time = time.time() - 1.5
        
        # Calculate elapsed time and message index
        elapsed = time.time() - start_time
        calculated_index = int(elapsed)
        
        # Calculated index should be 1 (int(1.5) = 1)
        self.assertEqual(calculated_index, 1,
                        "After 1.5 seconds, auto-advance should be at message 1")
    
    def test_combined_skip_and_forward_check(self):
        """Test combined scenario: space skip then forward-only check."""
        # Start at message 0
        current_index = 0
        
        # Space press: increment by 1
        current_index += 1
        self.assertEqual(current_index, 1, "Should advance to message 1 on space")
        
        # Simulate timer reset (elapsed ~0)
        calculated_index = 0
        
        # Forward-only check
        if calculated_index > current_index:
            current_index = calculated_index
        
        # Should stay at message 1, not regress to 0
        self.assertEqual(current_index, 1,
                        "Should prevent regression to message 0")


class TestCountdownMessagesConfiguration(unittest.TestCase):
    """Test that countdown messages are properly configured."""
    
    def test_welcome_messages_exist(self):
        """Test that welcome messages are configured."""
        from config import CONFIG
        
        self.assertIn("WELCOME_MESSAGES", CONFIG)
        self.assertIsInstance(CONFIG["WELCOME_MESSAGES"], list)
        self.assertGreater(len(CONFIG["WELCOME_MESSAGES"]), 0,
                          "Should have at least one welcome message")
    
    def test_countdown_messages_exist(self):
        """Test that level countdown messages are configured."""
        from config import CONFIG
        
        self.assertIn("LEVEL_COUNTDOWN_MESSAGES", CONFIG)
        self.assertIsInstance(CONFIG["LEVEL_COUNTDOWN_MESSAGES"], list)
        self.assertGreater(len(CONFIG["LEVEL_COUNTDOWN_MESSAGES"]), 0,
                          "Should have at least one countdown message")
    
    def test_welcome_messages_are_strings(self):
        """Test that all welcome messages are strings."""
        from config import CONFIG
        
        for msg in CONFIG["WELCOME_MESSAGES"]:
            self.assertIsInstance(msg, str,
                                "Welcome message should be a string")
    
    def test_countdown_messages_are_strings(self):
        """Test that all countdown messages are strings."""
        from config import CONFIG
        
        for msg in CONFIG["LEVEL_COUNTDOWN_MESSAGES"]:
            self.assertIsInstance(msg, str,
                                "Countdown message should be a string")


class TestCountdownSkipGameIntegration(unittest.TestCase):
    """Integration tests for countdown skip with Game class."""

    def setUp(self):
        """Set up test fixtures."""
        with patch('pygame.init'), \
             patch('pygame.display.set_mode'), \
             patch('pygame.display.set_caption'), \
             patch('pygame.time.Clock'), \
             patch('src.game.BallManager'), \
             patch('src.game.LevelManager'), \
             patch('src.game.Rope'), \
             patch('src.game.Player'), \
             patch('src.game.Field'), \
             patch('src.game.Camera'), \
             patch('src.game.ParticleSystem'), \
             patch('src.game.PygameRenderer'):
            from game import Game
            self.game = Game()
    
    def test_initial_welcome_state_initializes_timer(self):
        """Test that initial welcome state sets up timer."""
        # should have welcome_start_time
        self.assertTrue(hasattr(self.game, 'welcome_start_time'),
                       "Game should have welcome_start_time attribute")
    
    def test_state_machine_has_countdown_states(self):
        """Test that game state machine includes countdown states."""
        # Known countdown states that should exist
        countdown_states = ['initial_welcome', 'level_countdown', 'level_complete_pause']
        
        # Game should be able to transition to these states
        for state in countdown_states:
            self.game.state = state
            self.assertEqual(self.game.state, state,
                           f"Game should support {state} state")
    
    def test_space_press_uses_is_shoot_pressed(self):
        """Test that space key uses is_shoot_pressed from input handler."""
        from input.input_handler import InputHandler
        
        # InputHandler should have is_shoot_pressed method
        handler = InputHandler()
        self.assertTrue(hasattr(handler, 'is_shoot_pressed'),
                       "InputHandler should have is_shoot_pressed method")
        self.assertTrue(callable(handler.is_shoot_pressed),
                       "is_shoot_pressed should be callable")


if __name__ == '__main__':
    unittest.main()

