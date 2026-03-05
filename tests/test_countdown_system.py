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
    
    def test_countdown_state_initialization(self):
        """Test that countdown state initializes correctly."""
        # Start countdown
        self.game.start_countdown()
        
        # Should be in countdown state
        self.assertEqual(self.game.state, "level_countdown", "Game should be in countdown state")
        
        # Timer should be initialized
        self.assertIsNotNone(self.game.countdown_timer, "Countdown timer should be initialized")
        self.assertGreater(self.game.countdown_duration, 0, "Countdown duration should be positive")
    
    def test_countdown_timer_progression(self):
        """Test that countdown timer progresses correctly."""
        # Start countdown
        self.game.start_countdown()
        initial_time = self.game.countdown_timer
        
        # Update game (should decrement timer)
        delta_time = 0.1
        self.game.update(delta_time)
        
        # Timer should have decreased
        self.assertLess(self.game.countdown_timer, initial_time, "Timer should decrease after update")
    
    def test_countdown_display_values(self):
        """Test that countdown displays correct values."""
        # Start countdown
        self.game.start_countdown()
        
        # Test different timer values
        test_cases = [
            (5.9, "5"),  # Should show "5" when timer is 5.9
            (3.2, "3"),  # Should show "3" when timer is 3.2
            (1.0, "1"),  # Should show "1" when timer is 1.0
            (0.5, "1"),  # Should still show "1" when timer is 0.5
        ]
        
        for timer_value, expected_display in test_cases:
            self.game.countdown_timer = timer_value
            display_value = self.game.get_countdown_display()
            self.assertEqual(display_value, expected_display, 
                           f"Timer {timer_value} should display '{expected_display}'")
    
    def test_countdown_message_configuration(self):
        """Test countdown message sequence."""
        messages = CONFIG.get("COUNTDOWN_MESSAGES", [])
        
        # Should have proper message sequence
        expected_messages = ["Ready!", "5", "4", "3", "2", "1", "Start"]
        self.assertEqual(messages, expected_messages, "Countdown messages should match expected sequence")
    
    def test_countdown_completion_transition(self):
        """Test that countdown properly transitions to playing state."""
        # Start countdown
        self.game.start_countdown()
        
        # Fast-forward through countdown
        self.game.countdown_timer = 0.1
        self.game.update(0.2)  # Should finish countdown
        
        # Should transition to playing state
        self.assertEqual(self.game.state, "playing", "Should transition to playing after countdown")
        
        # Should have balls for the level
        self.assertGreater(self.game.ball_manager.get_ball_count(), 0, "Should have balls after countdown")
    
    def test_countdown_input_prevention(self):
        """Test that input is prevented during countdown."""
        # Start countdown
        self.game.start_countdown()
        
        # Try to move player
        initial_x = self.game.player.position["x"]
        self.game.handle_input("left")
        self.game.update(0.1)
        
        # Player should not have moved
        self.assertEqual(self.game.player.position["x"], initial_x, "Player should not move during countdown")
        
        # Try to shoot rope
        initial_rope_count = len(self.game.ropes) if hasattr(self.game, 'ropes') else 0
        self.game.handle_input("space")
        self.game.update(0.1)
        
        # Should not have created rope
        current_rope_count = len(self.game.ropes) if hasattr(self.game, 'ropes') else 0
        self.assertEqual(current_rope_count, initial_rope_count, "Should not shoot rope during countdown")
    
    def test_level_complete_pause_state(self):
        """Test level complete pause functionality."""
        # Trigger level complete
        self.game.trigger_level_complete()
        
        # Should be in pause state
        self.assertEqual(self.game.state, "level_complete_pause", "Should be in level complete pause")
        
        # Should have pause timer
        self.assertIsNotNone(self.game.level_complete_timer, "Should have level complete timer")
        
        # Should display completion message
        self.assertEqual(self.game.get_display_message(), CONFIG["LEVEL_COMPLETE_MESSAGE"], 
                        "Should display level complete message")
    
    def test_level_complete_to_countdown_transition(self):
        """Test transition from level complete to countdown."""
        # Trigger level complete
        self.game.trigger_level_complete()
        
        # Fast-forward through pause
        self.game.level_complete_timer = 0.1
        self.game.update(0.2)
        
        # Should transition to countdown
        self.assertEqual(self.game.state, "level_countdown", "Should transition to countdown after pause")
        
        # Should show level completion message in countdown
        self.assertIn(f"level {self.game.level_manager.get_current_level()}", 
                    self.game.get_display_message().lower())
    
    def test_countdown_with_level_advancement(self):
        """Test countdown after level advancement."""
        # Complete first level
        self.game.level_manager.advance_level()
        current_level = self.game.level_manager.get_current_level()
        
        # Start countdown
        self.game.start_countdown()
        
        # Should show current level in message
        message = self.game.get_display_message()
        self.assertIn(str(current_level), message, "Countdown should mention current level")
    
    def test_countdown_timer_reset(self):
        """Test that countdown timer resets properly."""
        # Start countdown
        self.game.start_countdown()
        
        # Let timer run down a bit
        self.game.countdown_timer = 2.0
        
        # Start new countdown (should reset)
        self.game.start_countdown()
        
        # Timer should be reset to full duration
        expected_duration = CONFIG.get("COUNTDOWN_DURATION", 6)
        self.assertAlmostEqual(self.game.countdown_timer, expected_duration, places=1,
                           msg="Timer should reset to full duration")
    
    def test_countdown_state_consistency(self):
        """Test that countdown state remains consistent."""
        # Start countdown
        self.game.start_countdown()
        
        # Update multiple times
        for i in range(10):
            self.game.update(0.1)
            
            # Should remain in countdown state until finished
            if self.game.countdown_timer > 0:
                self.assertEqual(self.game.state, "level_countdown", 
                              f"Should remain in countdown state at iteration {i}")
            else:
                # Should have transitioned out
                self.assertNotEqual(self.game.state, "level_countdown", 
                                 "Should have left countdown state when timer <= 0")
                break
    
    def test_countdown_performance(self):
        """Test countdown system performance."""
        import time
        
        # Start countdown
        self.game.start_countdown()
        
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
        # Test starting countdown when already in countdown
        self.game.start_countdown()
        initial_timer = self.game.countdown_timer
        self.game.start_countdown()
        
        # Should reset timer
        self.assertNotEqual(self.game.countdown_timer, initial_timer, 
                          "Starting countdown again should reset timer")
        
        # Test countdown with zero duration
        self.game.countdown_duration = 0
        self.game.start_countdown()
        self.game.update(0.1)
        
        # Should handle gracefully
        self.assertIn(self.game.state, ["playing", "level_countdown"], 
                    "Should handle zero duration gracefully")


if __name__ == '__main__':
    unittest.main()
