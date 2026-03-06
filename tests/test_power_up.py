"""
Unit tests for PowerUp entity.
"""

import unittest
from entities.power_up import PowerUp, PowerUpType
from config import CONFIG


class TestPowerUp(unittest.TestCase):
    """Test cases for PowerUp entity functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.power_up = PowerUp(100, 200, PowerUpType.MULTI_ROPE)
    
    def test_power_up_creation(self):
        """Test PowerUp entity created with correct attributes."""
        self.assertEqual(self.power_up.x, 100)
        self.assertEqual(self.power_up.y, 200)
        self.assertEqual(self.power_up.type, PowerUpType.MULTI_ROPE)
        self.assertEqual(self.power_up.velocity_y, 0)
        self.assertEqual(self.power_up.lifetime, CONFIG["POWER_UP_LIFETIME"])
        self.assertFalse(self.power_up.collected)
        self.assertFalse(self.power_up.on_ground)
    
    def test_gravity_movement(self):
        """Test power-up falls with gravity acceleration."""
        initial_y = self.power_up.y
        initial_velocity = self.power_up.velocity_y
        
        # Update for 1 second
        self.power_up.update(1.0)
        
        # Check velocity increased by gravity
        expected_velocity = initial_velocity + CONFIG["POWER_UP_GRAVITY"] * 1.0
        self.assertEqual(self.power_up.velocity_y, expected_velocity)
        
        # Check position updated
        self.assertGreater(self.power_up.y, initial_y)
    
    def test_ground_collision(self):
        """Test power-up stops at ground boundary."""
        # Position power-up at ground level (shapes render centered, bottom = y + size/2)
        ground_y = CONFIG["FIELD_HEIGHT"] - CONFIG["WALL_THICKNESS"] - self.power_up.size // 2
        self.power_up.y = ground_y - 1  # Just above ground
        self.power_up.velocity_y = 10  # Falling down
        
        # Update to hit ground
        self.power_up.update(0.1)
        
        # Should stop at ground
        self.assertEqual(self.power_up.y, ground_y)
        self.assertEqual(self.power_up.velocity_y, 0)
        self.assertTrue(self.power_up.on_ground)
    
    def test_despawn_timer(self):
        """Test power-up despawns after lifetime expires."""
        # Manually set lifetime to expire
        self.power_up.lifetime = 0.1
        
        # Update past lifetime
        self.power_up.update(0.2)
        
        # Should be expired
        self.assertTrue(self.power_up.is_expired())
    
    def test_collision_bounds(self):
        """Test collision bounds are calculated correctly."""
        bounds = self.power_up.get_collision_bounds()
        expected_x = self.power_up.x - self.power_up.size // 2
        expected_y = self.power_up.y - self.power_up.size // 2
        
        self.assertEqual(bounds[0], expected_x)  # x
        self.assertEqual(bounds[1], expected_y)  # y
        self.assertEqual(bounds[2], self.power_up.size)  # width
        self.assertEqual(bounds[3], self.power_up.size)  # height
    
    def test_collect(self):
        """Test power-up collection marks as collected."""
        self.assertFalse(self.power_up.collected)
        
        self.power_up.collect()
        
        self.assertTrue(self.power_up.collected)
    
    def test_expiry_warning(self):
        """Test expiry warning timing."""
        # Should not show warning initially
        self.assertFalse(self.power_up.should_show_expiry_warning())
        
        # Set lifetime to be within warning period
        self.power_up.lifetime = CONFIG["POWER_UP_EXPIRY_WARNING"]
        
        # Should show warning
        self.assertTrue(self.power_up.should_show_expiry_warning())
    
    def test_different_power_up_types(self):
        """Test creation of different power-up types."""
        types_to_test = [
            (PowerUpType.MULTI_ROPE, "star", (255, 200, 0)),
            (PowerUpType.SPEED_BOOST, "circle", (0, 255, 255)),
            (PowerUpType.SHIELD, "shield", (255, 255, 0)),
            (PowerUpType.PIERCING_ROPE, "triangle", (255, 0, 255)),
            (PowerUpType.ANCHOR_ROPE, "anchor", (128, 128, 128)),
            (PowerUpType.SLOW_TIME, "clock", (100, 200, 255)),
            (PowerUpType.FREEZE, "snowflake", (200, 255, 255))
        ]
        
        for power_type, expected_shape, expected_color in types_to_test:
            power_up = PowerUp(0, 0, power_type)
            self.assertEqual(power_up.type, power_type)
            self.assertEqual(power_up.shape, expected_shape)
            self.assertEqual(power_up.color, expected_color)
    
    def test_bobbing_animation_offset(self):
        """Test bobbing animation affects render position only."""
        # Bobbing should not affect physics position
        initial_y = self.power_up.y
        
        # Update multiple times to allow bobbing
        for _ in range(10):
            self.power_up.update(0.1)
        
        # Physics position should have changed due to gravity
        self.assertGreater(self.power_up.y, initial_y)
        
        # But collision bounds should be based on physics position, not bobbing
        bounds = self.power_up.get_collision_bounds()
        expected_y = self.power_up.y - self.power_up.size // 2
        self.assertEqual(bounds[1], expected_y)


if __name__ == '__main__':
    unittest.main()
