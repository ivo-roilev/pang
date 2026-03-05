"""
Pygame implementation of the Renderer interface.
This is Phase 1 specific - can be replaced with CanvasRenderer, RustRenderer, etc. later.
"""

import pygame
from rendering.renderer import Renderer
from config import COLORS


class PygameRenderer(Renderer):
    """Pygame-based renderer implementation."""
    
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
        
        # Performance: cache fonts by size to avoid re-creating every frame
        self._font_cache = {}
        # Performance: cache resolved color tuples to avoid dict lookups every draw call
        self._color_cache = {}
    
    def _resolve_color(self, color):
        """
        Resolve a color name string to an RGB tuple, with caching.
        
        Args:
            color: Color name (string) or RGB tuple
        
        Returns:
            tuple: RGB color tuple
        """
        if isinstance(color, str):
            if color not in self._color_cache:
                self._color_cache[color] = COLORS.get(color, COLORS["white"])
            return self._color_cache[color]
        return color
    
    def _get_font(self, size):
        """
        Get a cached font for the given size.
        
        Args:
            size: Font size in pixels
        
        Returns:
            pygame.font.Font: Cached font instance
        """
        if size not in self._font_cache:
            self._font_cache[size] = pygame.font.Font(None, size)
        return self._font_cache[size]

    def clear(self):
        """Clear the screen with black background."""
        self.display.fill(COLORS["black"])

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
        color = self._resolve_color(color)
        pygame.draw.rect(self.display, color, (x, y, width, height))
    
    def draw_circle(self, x, y, radius, color):
        """
        Draw a filled circle.
        
        Args:
            x: X coordinate (center)
            y: Y coordinate (center)
            radius: Circle radius
            color: Color name (string) or RGB tuple
        """
        color = self._resolve_color(color)
        pygame.draw.circle(self.display, color, (int(x), int(y)), int(radius))
    
    def draw_line(self, x1, y1, x2, y2, color, width=1):
        """
        Draw a line between two points.
        
        Args:
            x1: Starting X coordinate
            y1: Starting Y coordinate
            x2: Ending X coordinate
            y2: Ending Y coordinate
            color: Color name (string) or RGB tuple
            width: Line width in pixels
        """
        color = self._resolve_color(color)
        pygame.draw.line(self.display, color, (int(x1), int(y1)), (int(x2), int(y2)), int(width))

    def draw_text(self, text, x, y, color="white", size=36):
        """
        Draw text on screen.
        
        Args:
            text: Text string to display
            x: X coordinate (center)
            y: Y coordinate (center)
            color: Color name (string) or RGB tuple
            size: Font size in pixels
        """
        color = self._resolve_color(color)
        font = self._get_font(size)
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect(center=(x, y))
        self.display.blit(text_surface, text_rect)

    def present(self):
        """Update display to show rendered frame."""
        pygame.display.flip()

    def should_quit(self):
        """Check for quit event."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return True
        return False
