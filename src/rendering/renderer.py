"""
Abstract Renderer interface - defines contract for rendering implementations.
This allows swapping between Pygame, Canvas, Rust, etc. without changing game logic.
"""

from abc import ABC, abstractmethod


class Renderer(ABC):
    """Abstract base class for rendering implementations."""

    @abstractmethod
    def clear(self):
        """Clear the screen/canvas."""
        pass

    @abstractmethod
    def draw_rect(self, x, y, width, height, color, border_width=0):
        """
        Draw a rectangle.
        
        Args:
            x: X coordinate (top-left)
            y: Y coordinate (top-left)
            width: Rectangle width
            height: Rectangle height
            color: Color (format depends on implementation)
            border_width: Line thickness (0 = filled, >0 = outline only)
        """
        pass

    @abstractmethod
    def draw_circle(self, x, y, radius, color, width=0):
        """
        Draw a circle.
        
        Args:
            x: X coordinate (center)
            y: Y coordinate (center)
            radius: Circle radius
            color: Color (format depends on implementation)
            width: Line width (0 = filled, >0 = outline)
        """
        pass

    @abstractmethod
    def draw_polygon(self, points, color):
        """
        Draw a filled polygon.
        
        Args:
            points: List of (x, y) tuples defining polygon vertices
            color: Color (format depends on implementation)
        """
        pass

    @abstractmethod
    def draw_line(self, x1, y1, x2, y2, color, width=1):
        """
        Draw a line between two points.
        
        Args:
            x1: Starting X coordinate
            y1: Starting Y coordinate
            x2: Ending X coordinate
            y2: Ending Y coordinate
            color: Color (format depends on implementation)
            width: Line width in pixels
        """
        pass

    @abstractmethod
    def present(self):
        """Present/display the rendered frame."""
        pass

    @abstractmethod
    def should_quit(self):
        """Check if the renderer window should close."""
        pass

    @abstractmethod
    def set_offset(self, x, y):
        """
        Set rendering offset for camera shake effects.
        
        Args:
            x: Horizontal offset in pixels
            y: Vertical offset in pixels
        """
        pass

    @abstractmethod
    def reset_offset(self):
        """Reset rendering offset to (0, 0)."""
        pass
