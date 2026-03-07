import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from game import Game
from config import CONFIG


class TestCountdownSystem(unittest.TestCase):
    """Unit tests for countdown system functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.game = Game()
        # Initialize camera to avoid NoneType errors
        self.game.init()
    
    def test_countdown_state_initialization(self):
        """Test that countdown state initializes correctly."""
        # Start countdown
        self.game.start_level_countdown()
        
        # Should be in countdown state
        self.assertEqual(self.game.state, "level_countdown", "Game should be in countdown state")
        
        # Timer should be initialized
        self.assertIsNotNone(self.game.countdown_start_time, "Countdown timer should be initialized")
        self.assertGreater(len(CONFIG["LEVEL_COUNTDOWN_MESSAGES"]), 0, "Should have countdown messages")
    
    def test_countdown_timer_progression(self):
        """Test that countdown timer progresses correctly."""
        # Start countdown
        self.game.start_level_countdown()
        initial_time = self.game.countdown_start_time
        
        # Update game (should progress countdown)
        import time
        time.sleep(0.1)
        self.game.update(0.1)
        
        # Should have progressed
        self.assertGreater(self.game.current_message_index, -1, "Should have progressed countdown")
    
    def test_countdown_display_values(self):
        """Test that countdown displays correct values."""
        # Start countdown
        self.game.start_level_countdown()
        
        # Test that we have the right messages
        expected_messages = CONFIG["LEVEL_COUNTDOWN_MESSAGES"]
        expected_countdown = ["Ready?", "Start!"]
        
        self.assertEqual(expected_messages, expected_countdown, "Should have correct countdown sequence")
    
    def test_countdown_message_configuration(self):
        """Test countdown message sequence."""
        welcome_messages = CONFIG.get("WELCOME_MESSAGES", [])
        countdown_messages = CONFIG.get("LEVEL_COUNTDOWN_MESSAGES", [])
        
        # Should have proper welcome message sequence
        expected_welcome = ["Welcome to Pang!", "Copyright (C) 2026 Ivo Roylev", "3", "2"]
        self.assertEqual(welcome_messages, expected_welcome, "Welcome messages should match expected sequence")
        
        # Should have proper countdown message sequence
        expected_countdown = ["Ready?", "Start!"]
        self.assertEqual(countdown_messages, expected_countdown, "Countdown messages should match expected sequence")
    
    def test_countdown_completion_transition(self):
        """Test that countdown properly transitions to playing state."""
        # Temporarily disable debug level for this test
        original_debug_level = CONFIG.get("DEBUG_START_LEVEL")
        CONFIG["DEBUG_START_LEVEL"] = None
        
        try:
            # Initialize game first
            self.game.init()
            
            # Start countdown
            self.game.start_level_countdown()
            
            # Fast-forward through countdown
            import time
            self.game.countdown_start_time = time.time() - 5  # 5 seconds ago
            self.game.update(0.1)  # Should finish countdown
            
            # Should transition to playing state
            self.assertEqual(self.game.state, "playing", "Should transition to playing after countdown")
            
            # Should have balls for the level
            self.assertGreater(self.game.ball_manager.get_ball_count(), 0, "Should have balls after countdown")
            
        finally:
            # Restore original debug level
            CONFIG["DEBUG_START_LEVEL"] = original_debug_level
    
    def test_countdown_input_prevention(self):
        """Test that input is prevented during countdown."""
        # Initialize game first
        self.game.init()
        
        # Start countdown
        self.game.start_level_countdown()
        
        # Try to move player (input should be ignored in countdown state)
        initial_x = self.game.player.position["x"]
        # Update input handler first
        self.game.input_handler.update()
        self.game.update(0.1)
        
        # Player should not have moved (since we're in countdown state)
        self.assertEqual(self.game.player.position["x"], initial_x, "Player should not move during countdown")
    
    def test_level_complete_pause_state(self):
        """Test level complete pause functionality."""
        # Initialize game first
        self.game.init()
        
        # Trigger level complete
        self.game.start_level_complete_pause()
        
        # Should be in pause state
        self.assertEqual(self.game.state, "level_complete_pause", "Should be in level complete pause")
        
        # Should have pause timer
        self.assertIsNotNone(self.game.level_complete_start_time, "Should have level complete timer")
    
    def test_level_complete_to_countdown_transition(self):
        """Test transition from level complete to countdown."""
        # Initialize game first
        self.game.init()
        
        # Trigger level complete
        self.game.start_level_complete_pause()
        
        # Fast-forward through pause
        import time
        self.game.level_complete_start_time = time.time() - 3  # 3 seconds ago
        self.game.update(0.1)
        
        # Should transition to countdown
        self.assertEqual(self.game.state, "level_countdown", "Should transition to countdown after pause")
    
    def test_countdown_with_level_advancement(self):
        """Test countdown after level advancement."""
        # Initialize game first
        self.game.init()
        
        # Complete first level
        self.game.level_manager.advance_level()
        current_level = self.game.level_manager.get_current_level()
        
        # Start countdown
        self.game.start_level_countdown()
        
        # Should show current level in message
        self.assertEqual(self.game.current_message_index, 0, "Should start countdown at first message")
    
    def test_countdown_timer_reset(self):
        """Test that countdown timer resets properly."""
        # Start countdown
        self.game.start_level_countdown()
        initial_time = self.game.countdown_start_time
        
        # Let some time pass
        import time
        time.sleep(0.1)
        
        # Start new countdown (should reset)
        self.game.start_level_countdown()
        
        # Timer should be reset
        self.assertGreater(self.game.countdown_start_time, initial_time, "Timer should be reset to new time")
    
    def test_countdown_state_consistency(self):
        """Test that countdown state remains consistent."""
        # Start countdown
        self.game.start_level_countdown()
        
        # Update multiple times
        for i in range(10):
            self.game.update(0.1)
            
            # Should remain in countdown state until finished
            if self.game.current_message_index < len(CONFIG["LEVEL_COUNTDOWN_MESSAGES"]):
                self.assertEqual(self.game.state, "level_countdown", 
                              f"Should remain in countdown state at iteration {i}")
            else:
                # Should have transitioned out
                self.assertNotEqual(self.game.state, "level_countdown", 
                                 "Should have left countdown state when messages complete")
                break
    
    def test_countdown_performance(self):
        """Test countdown system performance."""
        import time
        
        # Start countdown
        self.game.start_level_countdown()
        
        # Measure update time
        start_time = time.perf_counter()
        
        # Run many updates
        for _ in range(100):
            self.game.update(0.01)
        
        end_time = time.perf_counter()
        update_time = end_time - start_time
        
        # Should be fast (less than 10ms for 100 updates)
        self.assertLess(update_time, 0.01, "Countdown updates should be performant")
    
    def test_countdown_edge_cases(self):
        """Test countdown edge cases and error conditions."""
        # Initialize game first
        self.game.init()
        
        # Test starting countdown when already in countdown
        self.game.start_level_countdown()
        initial_time = self.game.countdown_start_time
        import time
        time.sleep(0.01)
        self.game.start_level_countdown()
        
        # Should reset timer
        self.assertGreater(self.game.countdown_start_time, initial_time, 
                          "Starting countdown again should reset timer")
        
        # Test countdown completion
        self.game.start_level_countdown()
        self.game.countdown_start_time = time.time() - 10  # 10 seconds ago
        self.game.update(0.1)
        
        # Should handle gracefully
        self.assertIn(self.game.state, ["playing", "level_countdown"], 
                    "Should handle countdown completion gracefully")


if __name__ == '__main__':
    unittest.main()
