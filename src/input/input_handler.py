"""
Input handler - Handles keyboard input.

NOTE: This is a minimal stub for testing Tasks 1-4.
Task 6 will implement the full InputHandler class.
"""

import pygame


class InputHandler:
    """Handles keyboard input (stub version)."""
    
    def __init__(self):
        """Initialize input handler."""
        self.keys = []
    
    def update(self):
        """Update key states (stub - does nothing for now)."""
        self.keys = pygame.key.get_pressed()
    
    def is_left_pressed(self):
        """Check if left movement key is pressed (stub - always False)."""
        return False
    
    def is_right_pressed(self):
        """Check if right movement key is pressed (stub - always False)."""
        return False
