"""
Unit tests for Camera system.

Tests camera shake functionality including start, decay, rest state,
and offset calculations.
"""

import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from rendering.camera import Camera


class TestCamera(unittest.TestCase):
    """Test cases for Camera class."""

    def setUp(self):
        """Set up test fixtures before each test."""
        self.camera = Camera()

    def test_initial_state(self):
        """Test camera initial state has no shake and zero offset."""
        # Initially no shake should be active
        self.assertFalse(self.camera.is_shaking())
        
        # Offset should be (0, 0) when no shake
        offset_x, offset_y = self.camera.get_offset()
        self.assertEqual(offset_x, 0.0)
        self.assertEqual(offset_y, 0.0)

    def test_start_shake(self):
        """Test starting a shake effect."""
        intensity = 10.0
        duration = 1.0
        
        self.camera.start_shake(intensity, duration)
        
        # Shake should be active
        self.assertTrue(self.camera.is_shaking())
        
        # Offset should be non-zero (random but within intensity)
        offset_x, offset_y = self.camera.get_offset()
        # Offset should be within the intensity bounds
        self.assertLessEqual(abs(offset_x), intensity)
        self.assertLessEqual(abs(offset_y), intensity)

    def test_shake_decay(self):
        """Test shake intensity decays over time."""
        intensity = 6.0
        duration = 0.3
        
        self.camera.start_shake(intensity, duration)
        
        # Update for half the duration
        half_duration = duration / 2
        self.camera.update(half_duration)
        
        # Shake should still be active
        self.assertTrue(self.camera.is_shaking())
        
        # Offset should be smaller due to decay
        offset_x, offset_y = self.camera.get_offset()
        # With linear decay, max possible offset at half duration is intensity/2
        self.assertLessEqual(abs(offset_x), intensity / 2 + 0.1)  # Small tolerance for randomness
        self.assertLessEqual(abs(offset_y), intensity / 2 + 0.1)

    def test_shake_completion(self):
        """Test shake completes after duration."""
        intensity = 5.0
        duration = 0.2
        
        self.camera.start_shake(intensity, duration)
        
        # Update for exactly the duration
        self.camera.update(duration)
        
        # Shake should no longer be active
        self.assertFalse(self.camera.is_shaking())
        
        # Offset should return to (0, 0)
        offset_x, offset_y = self.camera.get_offset()
        self.assertEqual(offset_x, 0.0)
        self.assertEqual(offset_y, 0.0)

    def test_shake_completion_with_extra_time(self):
        """Test shake completes and stays at rest with extra update time."""
        intensity = 8.0
        duration = 0.5
        
        self.camera.start_shake(intensity, duration)
        
        # Update for longer than the duration
        self.camera.update(duration + 0.1)
        
        # Shake should not be active
        self.assertFalse(self.camera.is_shaking())
        
        # Offset should be (0, 0)
        offset_x, offset_y = self.camera.get_offset()
        self.assertEqual(offset_x, 0.0)
        self.assertEqual(offset_y, 0.0)

    def test_multiple_shakes(self):
        """Test starting a new shake while one is active."""
        # Start first shake
        self.camera.start_shake(5.0, 1.0)
        self.assertTrue(self.camera.is_shaking())
        
        # Start second shake (should override the first)
        self.camera.start_shake(10.0, 0.5)
        self.assertTrue(self.camera.is_shaking())
        
        # Offset should be within new intensity bounds
        offset_x, offset_y = self.camera.get_offset()
        self.assertLessEqual(abs(offset_x), 10.0)
        self.assertLessEqual(abs(offset_y), 10.0)

    def test_update_without_shake(self):
        """Test updating camera when no shake is active."""
        # Update without starting a shake
        self.camera.update(0.1)
        
        # Should still not be shaking
        self.assertFalse(self.camera.is_shaking())
        
        # Offset should remain (0, 0)
        offset_x, offset_y = self.camera.get_offset()
        self.assertEqual(offset_x, 0.0)
        self.assertEqual(offset_y, 0.0)

    def test_zero_intensity_shake(self):
        """Test shake with zero intensity."""
        self.camera.start_shake(0.0, 0.1)
        
        # Shake should be considered active but offset should be zero
        self.assertTrue(self.camera.is_shaking())
        
        offset_x, offset_y = self.camera.get_offset()
        self.assertEqual(offset_x, 0.0)
        self.assertEqual(offset_y, 0.0)

    def test_zero_duration_shake(self):
        """Test shake with zero duration."""
        self.camera.start_shake(5.0, 0.0)
        
        # Update should immediately complete the shake
        self.camera.update(0.01)
        
        # Shake should not be active
        self.assertFalse(self.camera.is_shaking())
        
        # Offset should be (0, 0)
        offset_x, offset_y = self.camera.get_offset()
        self.assertEqual(offset_x, 0.0)
        self.assertEqual(offset_y, 0.0)


if __name__ == '__main__':
    unittest.main()
