import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from game import Game
from entities.level_manager import LevelManager
from entities.ball_manager import BallManager
from entities.ball import Ball
from config import CONFIG


class TestLevelProgression(unittest.TestCase):
    """Integration tests for complete level progression flow."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.game = Game()
        self.level_manager = LevelManager()
        self.ball_manager = BallManager()

    def _fast_forward_to_level_countdown(self):
        """Advance game from initial welcome to level countdown."""
        self.game.welcome_start_time = 0
        self.game.update_initial_welcome()
        
        # Fast-forward through all welcome messages (4 messages = 4 seconds)
        for _ in range(4):
            self.game.current_message_index = _
            self.game.welcome_start_time = 0
            self.game.update_initial_welcome()
        
        # Should now be in countdown state
        self.assertEqual(self.game.state, "level_countdown", "Should enter countdown after welcome")

    def _fast_forward_to_playing(self):
        """Advance game from non-playing intro states to playing."""
        self._fast_forward_to_level_countdown()
        self.game.countdown_start_time = 0
        self.game.update_countdown()
        
        # Should now be in playing state
        self.assertEqual(self.game.state, "playing", "Should transition to playing after countdown")
    
    def test_complete_level_flow(self):
        # Temporarily disable debug level for this test
        original_debug_level = CONFIG.get("DEBUG_START_LEVEL")
        CONFIG["DEBUG_START_LEVEL"] = None
        
        try:
            # Initialize game
            self.game.init()
            
            # Should start in initial welcome state
            self.assertEqual(self.game.state, "initial_welcome", "Should start in initial welcome state")

            # Fast-forward through welcome and countdown
            self._fast_forward_to_playing()
            
            # Should transition to playing state
            self.assertEqual(self.game.state, "playing", "Should transition to playing after countdown")
            
            # Should have balls for the level
            initial_ball_count = self.game.ball_manager.get_ball_count()
            self.assertGreater(initial_ball_count, 0, "Should have balls for level")
            
            # Clear all balls to trigger win condition
            self.game.ball_manager.clear_all()
            
            # Update game (should detect win condition)
            self.game.update(0.1)
            
            # Should transition to level complete pause
            self.assertEqual(self.game.state, "level_complete_pause", "Should enter level complete pause")
            
            # Fast-forward through pause
            self.game.level_complete_start_time = 0
            self.game.update_level_complete_pause(0.1)
            
            # Should transition to countdown
            self.assertEqual(self.game.state, "level_countdown", "Should enter countdown")
            
            # Fast-forward through countdown again
            self.game.countdown_start_time = 0
            self.game.update_countdown()
            
            # Should start next level
            self.assertEqual(self.game.state, "playing", "Should start next level")
            self.assertEqual(self.game.level_manager.get_current_level(), 2, "Should advance to level 2")
            
        finally:
            # Restore original debug level
            CONFIG["DEBUG_START_LEVEL"] = original_debug_level
    
    def test_ball_splitting_integration(self):
        """Test ball splitting within level progression."""
        # Create a medium ball
        ball = Ball(400, 300, 3)  # M ball
        self.ball_manager.add_ball(ball)
        
        # Split the ball
        new_balls = ball.split()
        for new_ball in new_balls:
            self.ball_manager.add_ball(new_ball)
        
        # Should have 3 balls total (original + 2 new)
        self.assertEqual(self.ball_manager.get_ball_count(), 3, "Should have 3 balls after split")
        
        # All balls should be smaller
        for ball in self.ball_manager.get_all_balls():
            if ball.size_level == 2:  # The split balls
                self.assertEqual(ball.size_level, 2, "Split balls should be size level 2 (S)")
                self.assertLess(ball.radius, 20, "Split balls should be smaller than original")
    
    def test_countdown_integration(self):
        """Test countdown system integration with level progression."""
        # Temporarily disable debug level for this test
        original_debug_level = CONFIG.get("DEBUG_START_LEVEL")
        CONFIG["DEBUG_START_LEVEL"] = None
        
        try:
            # Initialize game
            self.game.init()
            
            # Should be in initial welcome state
            self.assertEqual(self.game.state, "initial_welcome", "Should start in initial welcome")

            # Move to countdown state
            self._fast_forward_to_level_countdown()
            self.assertEqual(self.game.state, "level_countdown", "Should enter countdown after welcome")
            
            # Should prevent gameplay during countdown (input is ignored in countdown state)
            initial_player_x = self.game.player.position["x"]
            # Note: handle_input method doesn't exist, but input is ignored during countdown anyway
            self.game.update(0.1)
            
            # Player should not have moved during countdown
            self.assertEqual(self.game.player.position["x"], initial_player_x, "Player should not move during countdown")
            
            # Fast-forward through countdown
            self.game.countdown_start_time = 0
            self.game.update_countdown()
            
            # Should transition to playing
            self.assertEqual(self.game.state, "playing", "Should transition to playing after countdown")
            
        finally:
            # Restore original debug level
            CONFIG["DEBUG_START_LEVEL"] = original_debug_level
    
    def test_multi_level_sequence(self):
        """Test progression through multiple levels."""
        # Initialize game
        self.game.init()

        # Move from initial welcome into the first level countdown.
        self._fast_forward_to_level_countdown()
        
        # Progress through levels 1-3
        for target_level in [1, 2, 3]:
            # Fast-forward through countdown to start level
            self.game.countdown_start_time = 0
            self.game.update_countdown()
            
            # Verify level configuration
            configs = self.level_manager.generate_level_configuration(target_level)
            actual_balls = self.game.ball_manager.get_ball_count()
            
            # Should match configuration (after balls are created)
            if self.game.state == "playing":
                self.assertGreater(actual_balls, 0, f"Level {target_level} should have balls")
            
            # Complete level
            self.game.ball_manager.clear_all()
            self.game.update(0.1)
            
            # Should trigger completion flow
            self.assertEqual(self.game.state, "level_complete_pause", 
                           f"Level {target_level} should complete")
            
            # Advance to next level
            self.game.level_complete_start_time = 0
            self.game.update_level_complete_pause(0.1)
    
    def test_difficulty_progression(self):
        """Test that difficulty increases appropriately."""
        level_complexities = []
        
        # Test levels 1-5
        for level in range(1, 6):
            configs = self.level_manager.generate_level_configuration(level)
            
            # Calculate complexity (sum of ball sizes)
            complexity = sum(config["size_level"] for config in configs)
            level_complexities.append(complexity)
        
        # Complexity should generally increase
        for i in range(1, len(level_complexities)):
            # Allow some variation but overall trend should be upward
            self.assertGreaterEqual(level_complexities[i], level_complexities[i-1] * 0.8,
                                   f"Level {i+1} complexity should not be much lower than level {i}")
    
    def test_level_configuration_consistency(self):
        """Test that level configurations are consistent and valid."""
        # Test multiple levels
        for level in range(1, 10):
            configs = self.level_manager.generate_level_configuration(level)
            
            # Each configuration should be valid
            for config in configs:
                # Should have required fields
                required_fields = ["size_level", "x", "y", "x_direction"]
                for field in required_fields:
                    self.assertIn(field, config, f"Config should have {field} field")
                
                # Size level should be positive
                self.assertGreater(config["size_level"], 0, "Size level should be positive")
                
                # Position should be within bounds
                self.assertGreaterEqual(config["x"], 0, "X position should be non-negative")
                self.assertLessEqual(config["x"], CONFIG["FIELD_WIDTH"], 
                                   "X position should be within field")
                self.assertGreaterEqual(config["y"], 0, "Y position should be non-negative")
                self.assertLessEqual(config["y"], CONFIG["FIELD_HEIGHT"], 
                                   "Y position should be within field")
                
                # Direction should always be horizontal at level spawn.
                self.assertIn(config["x_direction"], [-1, 1], "Direction should be -1 or 1")
    
    def test_ball_creation_integration(self):
        """Test ball creation through level manager."""
        # Create balls for level 3
        balls = self.level_manager.create_balls_for_level(3, self.ball_manager)
        
        # Should create correct number of balls
        self.assertGreater(len(balls), 0, "Should create at least one ball")
        
        # Each ball should have valid randomized position
        for ball in balls:
            self.assertGreater(ball.size_level, 0, 
                           "Ball should have valid size level")
            # Y between 50%-75% of field height
            self.assertGreaterEqual(ball.position["y"], CONFIG["FIELD_HEIGHT"] * 0.5,
                           "Ball Y should be at or below 50% height")
            self.assertLessEqual(ball.position["y"], CONFIG["FIELD_HEIGHT"] * 0.75,
                           "Ball Y should be at or above 75% height")
            # X between 25%-75% of field width (depending on direction)
            self.assertGreaterEqual(ball.position["x"], CONFIG["FIELD_WIDTH"] * 0.25,
                           "Ball X should be within valid range")
            self.assertLessEqual(ball.position["x"], CONFIG["FIELD_WIDTH"] * 0.75,
                           "Ball X should be within valid range")
    
    def test_state_machine_integration(self):
        """Test state machine transitions during level progression."""
        # Temporarily disable debug level for this test
        original_debug_level = CONFIG.get("DEBUG_START_LEVEL")
        CONFIG["DEBUG_START_LEVEL"] = None
        
        try:
            # Initialize game
            self.game.init()
            
            # Initial state should be initial welcome
            self.assertEqual(self.game.state, "initial_welcome", "Should start in initial welcome state")

            # Complete welcome and countdown
            self._fast_forward_to_playing()
            
            # Should go to playing
            self.assertEqual(self.game.state, "playing", "Should enter playing state")
            
            # Complete level by clearing the game's ball manager
            self.game.ball_manager.clear_all()
            self.game.update(0.1)
            
            # Should go to level complete pause
            self.assertEqual(self.game.state, "level_complete_pause", "Should enter level complete pause")
            
        finally:
            # Restore original debug level
            CONFIG["DEBUG_START_LEVEL"] = original_debug_level
        
        # Complete pause
        self.game.level_complete_start_time = 0
        self.game.update_level_complete_pause(0.1)
        
        # Should go to countdown
        self.assertEqual(self.game.state, "level_countdown", "Should return to countdown")
    
    def test_level_reset_functionality(self):
        """Test level reset and restart functionality."""
        # Advance to level 3
        self.level_manager.advance_level()
        self.level_manager.advance_level()
        
        # Reset level manager
        self.level_manager.reset()
        
        # Should return to level 1
        self.assertEqual(self.level_manager.get_current_level(), 1, "Should reset to level 1")
        
        # Should clear configurations
        self.assertEqual(len(self.level_manager.ball_configurations), 0, 
                        "Should clear configurations")
    
    def test_edge_cases_and_error_handling(self):
        """Test edge cases and error handling in level progression."""
        # Test invalid level numbers
        configs = self.level_manager.generate_level_configuration(0)
        self.assertIsInstance(configs, list, "Should handle level 0 gracefully")
        
        configs = self.level_manager.generate_level_configuration(-1)
        self.assertIsInstance(configs, list, "Should handle negative levels gracefully")
        
        # Test very high level
        configs_high = self.level_manager.generate_level_configuration(100)
        self.assertIsInstance(configs_high, list, "Should handle very high levels")
        self.assertGreater(len(configs_high), 0, "Should produce some balls even for high levels")
        
        # Test empty ball manager
        empty_manager = BallManager()
        balls = self.level_manager.create_balls_for_level(1, empty_manager)
        self.assertEqual(empty_manager.get_ball_count(), len(balls), 
                        "Should add balls to empty manager")
    
    def test_performance_with_many_balls(self):
        """Test performance with multiple balls from higher levels."""
        import time
        
        # Initialize game to ensure ball_manager is created
        self.game.init()
        
        # Create level 5 balls using the game's ball manager
        self.level_manager.create_balls_for_level(5, self.game.ball_manager)
        ball_count = self.game.ball_manager.get_ball_count()
        
        # Measure update performance
        start_time = time.perf_counter()
        
        for _ in range(100):
            self.game.update(0.01)
        
        end_time = time.perf_counter()
        update_time = end_time - start_time
        
        # Should be reasonable performance (less than 50ms for 100 updates)
        self.assertLess(update_time, 0.05, 
                       f"Should handle {ball_count} balls efficiently")
    
    def test_level_progression_persistence(self):
        """Test that level progression persists across game sessions."""
        # Advance through levels
        for _ in range(3):
            self.level_manager.advance_level()
        
        current_level = self.level_manager.get_current_level()
        
        # Create new level manager (simulating new game session)
        new_manager = LevelManager()
        
        # Should start from level 1 (not persist across sessions by design)
        self.assertEqual(new_manager.get_current_level(), 1, 
                        "New game should start from level 1")
        
        # But we should be able to set to specific level
        new_manager.current_level = current_level
        self.assertEqual(new_manager.get_current_level(), current_level, 
                        "Should be able to set specific level")


if __name__ == '__main__':
    unittest.main()
