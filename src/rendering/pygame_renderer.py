"""
Pygame implementation of the Renderer interface.
This is Phase 1 specific - can be replaced with CanvasRenderer, RustRenderer, etc. later.
"""

import pygame
from rendering.renderer import Renderer


class PygameRenderer(Renderer):
    """Pygame-based renderer implementation."""

    # Color definitions (RGB tuples)
    COLORS = {
        "white": (255, 255, 255),
        "black": (0, 0, 0),
        "gray": (128, 128, 128),
        "blue": (0, 0, 255),
        "green": (0, 255, 0),
        "red": (255, 0, 0),
    }

    def __init__(self, width, height, title):
        """
        Initialize Pygame renderer.
        
        Args:
            width: Window width in pixels
            height: Window height in pixels
            title: Window title
        """
        self.width = width
        self.height = height
        self.display = pygame.display.set_mode((width, height))
        pygame.display.set_caption(title)
        self.clock = pygame.time.Clock()

    def clear(self):
        """Clear the screen with black background."""
        self.display.fill(self.COLORS["black"])

    def draw_rect(self, x, y, width, height, color):
        """
        Draw a filled rectangle.
        
        Args:
            x: X coordinate (top-left)
            y: Y coordinate (top-left)
            width: Rectangle width
            height: Rectangle height
            color: Color name (string) or RGB tuple
        """
        if isinstance(color, str):
            color = self.COLORS.get(color, self.COLORS["white"])
        
        pygame.draw.rect(self.display, color, (x, y, width, height))

    def present(self):
        """Update display to show rendered frame."""
        pygame.display.flip()

    def should_quit(self):
        """Check for quit event."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return True
        return False
