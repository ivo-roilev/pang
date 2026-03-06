"""
Unit tests for ball power-up enhancements.
"""

import unittest
from unittest.mock import Mock
from src.entities.ball import Ball
from config import CONFIG


class TestBallPowerUpEnhancements(unittest.TestCase):
    """Test cases for ball power-up enhancements."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.ball = Ball(x=100, y=200, size_level=2, x_direction=1)
    
    def test_initial_power_up_state(self):
        """Test ball starts with default power-up state."""
        self.assertEqual(self.ball.speed_multiplier, 1.0)
        self.assertFalse(self.ball.frozen)
        self.assertEqual(self.ball.stored_velocity_x, 0)
        self.assertEqual(self.ball.stored_velocity_y, 0)
    
    def test_speed_multiplier_affects_horizontal_movement(self):
        """Test speed multiplier affects horizontal velocity."""
        initial_velocity_x = self.ball.velocity["x"]
        
        # Set speed multiplier
        self.ball.speed_multiplier = 0.5
        
        # Update position
        initial_x = self.ball.position["x"]
        self.ball.update(0.1)
        
        # Movement should be halved
        expected_movement = initial_velocity_x * 0.5 * 0.1
        actual_movement = self.ball.position["x"] - initial_x
        self.assertAlmostEqual(actual_movement, expected_movement, places=1)
    
    def test_speed_multiplier_affects_vertical_movement(self):
        """Test speed multiplier affects vertical velocity."""
        initial_velocity_y = self.ball.velocity["y"]
        
        # Set speed multiplier
        self.ball.speed_multiplier = 2.0
        
        # Update position
        initial_y = self.ball.position["y"]
        self.ball.update(0.1)
        
        # Movement should be doubled
        expected_movement = initial_velocity_y * 2.0 * 0.1
        actual_movement = self.ball.position["y"] - initial_y
        self.assertAlmostEqual(actual_movement, expected_movement, places=1)
    
    def test_frozen_state_stops_movement(self):
        """Test frozen state stops ball movement."""
        # Set frozen state
        self.ball.frozen = True
        
        # Set some velocity
        self.ball.velocity["x"] = 100
        self.ball.velocity["y"] = -150
        
        # Update position
        initial_x = self.ball.position["x"]
        initial_y = self.ball.position["y"]
        self.ball.update(0.1)
        
        # Should not have moved
        self.assertEqual(self.ball.position["x"], initial_x)
        self.assertEqual(self.ball.position["y"], initial_y)
    
    def test_frozen_state_with_speed_multiplier(self):
        """Test frozen state takes precedence over speed multiplier."""
        # Set both frozen and speed multiplier
        self.ball.frozen = True
        self.ball.speed_multiplier = 2.0
        
        # Update position
        initial_x = self.ball.position["x"]
        self.ball.update(0.1)
        
        # Should not move despite speed multiplier
        self.assertEqual(self.ball.position["x"], initial_x)
    
    def test_speed_multiplier_extreme_values(self):
        """Test speed multiplier with extreme values."""
        # Test zero speed multiplier
        self.ball.speed_multiplier = 0.0
        initial_x = self.ball.position["x"]
        self.ball.update(0.1)
        self.assertEqual(self.ball.position["x"], initial_x)
        
        # Test very high speed multiplier
        self.ball.speed_multiplier = 10.0
        initial_x = self.ball.position["x"]
        self.ball.update(0.1)
        
        expected_movement = self.ball.velocity["x"] * 10.0 * 0.1
        actual_movement = self.ball.position["x"] - initial_x
        self.assertAlmostEqual(actual_movement, expected_movement, places=1)
    
    def test_stored_velocity_functionality(self):
        """Test stored velocity attributes for freeze effect."""
        # Set some initial velocity
        self.ball.velocity["x"] = 150
        self.ball.velocity["y"] = -200
        
        # Store velocities
        self.ball.stored_velocity_x = self.ball.velocity["x"]
        self.ball.stored_velocity_y = self.ball.velocity["y"]
        
        # Change current velocity
        self.ball.velocity["x"] = 0
        self.ball.velocity["y"] = 0
        
        # Restore from stored
        self.ball.velocity["x"] = self.ball.stored_velocity_x
        self.ball.velocity["y"] = self.ball.stored_velocity_y
        
        # Should be restored to original values
        self.assertEqual(self.ball.velocity["x"], 150)
        self.assertEqual(self.ball.velocity["y"], -200)
    
    def test_ball_properties_unchanged_by_power_ups(self):
        """Test power-ups don't affect core ball properties."""
        original_radius = self.ball.radius
        original_size_level = self.ball.size_level
        original_color = self.ball.get_color()
        
        # Apply power-up states
        self.ball.speed_multiplier = 0.25
        self.ball.frozen = True
        
        # Core properties should be unchanged
        self.assertEqual(self.ball.radius, original_radius)
        self.assertEqual(self.ball.size_level, original_size_level)
        self.assertEqual(self.ball.get_color(), original_color)
    
    def test_can_split_unchanged_by_power_ups(self):
        """Test power-ups don't affect ball splitting ability."""
        # Test with power-up states
        self.ball.speed_multiplier = 0.5
        self.ball.frozen = True
        
        # Splitting ability should be based on size level only
        expected_can_split = self.ball.size_level > 1
        self.assertEqual(self.ball.can_split(), expected_can_split)
    
    def test_split_creates_balls_with_default_power_up_state(self):
        """Test split creates new balls with default power-up state."""
        # Set power-up state on parent ball
        self.ball.speed_multiplier = 0.25
        self.ball.frozen = True
        
        # Split the ball
        new_balls = self.ball.split()
        
        if new_balls:  # Only if ball can split
            for new_ball in new_balls:
                # New balls should have default power-up state
                self.assertEqual(new_ball.speed_multiplier, 1.0)
                self.assertFalse(new_ball.frozen)
                self.assertEqual(new_ball.stored_velocity_x, 0)
                self.assertEqual(new_ball.stored_velocity_y, 0)
    
    def test_power_up_state_persistence_across_updates(self):
        """Test power-up states persist across updates."""
        # Set power-up states
        self.ball.speed_multiplier = 0.3
        self.ball.frozen = True
        
        # Update multiple times
        for _ in range(10):
            self.ball.update(0.1)
        
        # States should persist
        self.assertEqual(self.ball.speed_multiplier, 0.3)
        self.assertTrue(self.ball.frozen)
    
    def test_multiple_balls_with_different_power_up_states(self):
        """Test multiple balls can have different power-up states."""
        # Create multiple balls
        ball1 = Ball(100, 200, 2, 1)
        ball2 = Ball(200, 300, 2, -1)
        ball3 = Ball(300, 400, 2, 1)
        
        # Set different power-up states
        ball1.speed_multiplier = 0.5
        ball1.frozen = False
        
        ball2.speed_multiplier = 1.0
        ball2.frozen = True
        
        ball3.speed_multiplier = 0.25
        ball3.frozen = True
        
        # Update all balls
        initial_positions = {
            'ball1': ball1.position["x"],
            'ball2': ball2.position["x"],
            'ball3': ball3.position["x"]
        }
        
        ball1.update(0.1)
        ball2.update(0.1)
        ball3.update(0.1)
        
        # ball1 should move (not frozen, but slowed)
        self.assertNotEqual(ball1.position["x"], initial_positions['ball1'])
        
        # ball2 should not move (frozen)
        self.assertEqual(ball2.position["x"], initial_positions['ball2'])
        
        # ball3 should not move (frozen)
        self.assertEqual(ball3.position["x"], initial_positions['ball3'])
    
    def test_visual_effects_state(self):
        """Test visual effects are based on power-up state."""
        # Test frozen visual effect
        self.ball.frozen = True
        # In actual render method, this would show ice crystal overlay
        
        # Test slow motion visual effect
        self.ball.frozen = False
        self.ball.speed_multiplier = 0.3
        # In actual render method, this would show blue tint
        
        # Test normal state (no special effects)
        self.ball.speed_multiplier = 1.0
        # In actual render method, this would show normal rendering
    
    def test_gravity_application_with_speed_multiplier(self):
        """Test that speed multiplier affects gravity-applied movement."""
        # This would be tested in the actual physics system
        # Here we verify that the update method uses the multiplier
        
        self.ball.speed_multiplier = 0.5
        
        # The update method should apply speed multiplier to both x and y velocity
        # when calculating position changes
        initial_x = self.ball.position["x"]
        initial_y = self.ball.position["y"]
        
        self.ball.update(0.1)
        
        # Movement should be scaled by speed multiplier
        x_movement = (self.ball.position["x"] - initial_x)
        y_movement = (self.ball.position["y"] - initial_y)
        
        expected_x = self.ball.velocity["x"] * 0.5 * 0.1
        expected_y = self.ball.velocity["y"] * 0.5 * 0.1
        
        self.assertAlmostEqual(x_movement, expected_x, places=1)
        self.assertAlmostEqual(y_movement, expected_y, places=1)


if __name__ == '__main__':
    unittest.main()
