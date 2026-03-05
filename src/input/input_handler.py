"""
Input handler - Handles keyboard input.

This module provides an abstraction layer for keyboard input,
allowing the game logic to remain independent of the underlying
input system (Pygame in this case).
"""

import pygame


class InputHandler:
    """
    Handles keyboard input for player controls.
    
    On each frame, polls the keyboard state and provides methods
    to check if specific game actions are being triggered.
    
    Supported controls:
    - Left movement: Left Arrow or 'A' key
    - Right movement: Right Arrow or 'D' key
    """
    
    def __init__(self):
        """Initialize input handler."""
        self.keys = []  # Will hold the key state array from pygame
    
    def update(self):
        """
        Update key states by polling the keyboard.
        
        Should be called once per frame, typically at the start
        of the game loop's update phase.
        """
        self.keys = pygame.key.get_pressed()
    
    def is_left_pressed(self):
        """
        Check if left movement key is currently pressed.
        
        Returns:
            bool: True if Left Arrow or 'A' key is pressed, False otherwise
        """
        if not self.keys:
            return False
        return self.keys[pygame.K_LEFT] or self.keys[pygame.K_a]
    
    def is_right_pressed(self):
        """
        Check if right movement key is currently pressed.
        
        Returns:
            bool: True if Right Arrow or 'D' key is pressed, False otherwise
        """
        if not self.keys:
            return False
        return self.keys[pygame.K_RIGHT] or self.keys[pygame.K_d]
