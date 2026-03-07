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
    - Shoot: Spacebar (edge-triggered on key press)
    - Debug overlay: F3 (edge-triggered toggle)
    """
    
    def __init__(self):
        """Initialize input handler."""
        self.keys = []  # Will hold the key state array from pygame
        self._shoot_was_pressed = False
        self._shoot_just_pressed = False
        self._debug_was_pressed = False
        self._debug_just_pressed = False
        self._any_key_was_pressed = False
        self._any_key_just_pressed = False
        self._stats_was_pressed = False
        self._stats_just_pressed = False
    
    def update(self):
        """
        Update key states by polling the keyboard.
        
        Should be called once per frame, typically at the start
        of the game loop's update phase.
        """
        self.keys = pygame.key.get_pressed()

        current_shoot_pressed = bool(self.keys and self.keys[pygame.K_SPACE])
        self._shoot_just_pressed = current_shoot_pressed and not self._shoot_was_pressed
        self._shoot_was_pressed = current_shoot_pressed

        current_debug_pressed = bool(self.keys and self.keys[pygame.K_F3])
        self._debug_just_pressed = current_debug_pressed and not self._debug_was_pressed
        self._debug_was_pressed = current_debug_pressed

        current_stats_pressed = bool(self.keys and self.keys[pygame.K_TAB])
        self._stats_just_pressed = current_stats_pressed and not self._stats_was_pressed
        self._stats_was_pressed = current_stats_pressed

        # Track any key press (edge-triggered) for countdown skipping
        current_any_pressed = bool(self.keys and any(self.keys))
        self._any_key_just_pressed = current_any_pressed and not self._any_key_was_pressed
        self._any_key_was_pressed = current_any_pressed
    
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

    def is_shoot_pressed(self):
        """
        Check if shoot action was triggered this frame.

        Returns True only on the key-down edge (press event), not while
        spacebar is held continuously.

        Returns:
            bool: True if spacebar was just pressed this frame, False otherwise
        """
        return self._shoot_just_pressed

    def is_debug_toggle_pressed(self):
        """
        Check if debug overlay toggle (F3) was triggered this frame.

        Returns True only on the key-down edge, not while held.

        Returns:
            bool: True if F3 was just pressed this frame, False otherwise
        """
        return self._debug_just_pressed

    def is_any_key_pressed(self):
        """
        Check if any key was just pressed this frame.

        Returns True only on the key-down edge (press event), not while
        a key is held continuously. Used for countdown skipping.

        Returns:
            bool: True if any key was just pressed this frame, False otherwise
        """
        return self._any_key_just_pressed

    def is_stats_toggle_pressed(self):
        """
        Check if statistics screen toggle (TAB) was triggered this frame.

        Returns True only on the key-down edge, not while held.

        Returns:
            bool: True if TAB was just pressed this frame, False otherwise
        """
        return self._stats_just_pressed
