"""
Camera system for screen shake effects.

Provides camera shake functionality with configurable intensity and duration.
Uses linear decay and random displacement for natural shake feel.
"""

import random
import math


class Camera:
    """
    Camera system for screen shake effects.
    
    Manages shake intensity, duration, and provides offset calculations
    for rendering systems to apply screen displacement.
    """
    
    def __init__(self):
        """Initialize camera with no active shake."""
        self._shake_intensity = 0.0
        self._shake_duration = 0.0
        self._shake_elapsed = 0.0
        self._current_offset_x = 0.0
        self._current_offset_y = 0.0
    
    def start_shake(self, intensity, duration):
        """
        Start a screen shake effect.
        
        Args:
            intensity: Maximum displacement in pixels
            duration: Shake duration in seconds
        """
        self._shake_intensity = intensity
        self._shake_duration = duration
        self._shake_elapsed = 0.0
    
    def update(self, delta_time):
        """
        Update camera shake state.
        
        Args:
            delta_time: Time elapsed since last frame (seconds)
        """
        if self._shake_elapsed < self._shake_duration:
            # Update elapsed time
            self._shake_elapsed += delta_time
            
            # Calculate current intensity with linear decay
            if self._shake_elapsed >= self._shake_duration:
                # Shake finished
                self._current_offset_x = 0.0
                self._current_offset_y = 0.0
            else:
                # Linear decay: intensity * (1 - elapsed/duration)
                decay_factor = 1.0 - (self._shake_elapsed / self._shake_duration)
                current_intensity = self._shake_intensity * decay_factor
                
                # Random offset within current intensity
                # Use uniform distribution for natural shake
                angle = random.uniform(0, 2 * math.pi)
                distance = random.uniform(0, current_intensity)
                
                self._current_offset_x = distance * math.cos(angle)
                self._current_offset_y = distance * math.sin(angle)
        else:
            # No active shake
            self._current_offset_x = 0.0
            self._current_offset_y = 0.0
    
    def get_offset(self):
        """
        Get current camera offset for rendering.
        
        Returns:
            tuple: (offset_x, offset_y) in pixels
        """
        return (self._current_offset_x, self._current_offset_y)
    
    def is_shaking(self):
        """
        Check if camera is currently shaking.
        
        Returns:
            bool: True if shake is active
        """
        return self._shake_elapsed < self._shake_duration
