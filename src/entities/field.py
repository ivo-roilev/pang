"""
Field entity - represents the game play area with boundaries.
"""


class Field:
    """Represents the static game field with walls, ceiling, and ground."""

    def __init__(self, width, height, wall_thickness):
        """
        Initialize the field.
        
        Args:
            width: Field width in pixels
            height: Field height in pixels
            wall_thickness: Thickness of walls/ceiling/ground in pixels
        """
        self.width = width
        self.height = height
        self.wall_thickness = wall_thickness

    def get_left_boundary(self):
        """Get the X coordinate of the left wall."""
        return self.wall_thickness

    def get_right_boundary(self):
        """Get the X coordinate for right wall collision (inside edge)."""
        return self.width - self.wall_thickness

    def get_ground_y(self):
        """Get the Y coordinate of the ground (top edge of ground bar)."""
        return self.height - self.wall_thickness
    
    def get_ceiling_y(self):
        """Get the Y coordinate of the ceiling (bottom edge of ceiling bar)."""
        return self.wall_thickness

    def render(self, renderer):
        """
        Render the field boundaries.
        
        Args:
            renderer: Renderer instance to draw with
        """
        # Left wall
        renderer.draw_rect(
            0,
            0,
            self.wall_thickness,
            self.height,
            "gray"
        )

        # Right wall
        renderer.draw_rect(
            self.width - self.wall_thickness,
            0,
            self.wall_thickness,
            self.height,
            "gray"
        )

        # Ceiling
        renderer.draw_rect(
            0,
            0,
            self.width,
            self.wall_thickness,
            "gray"
        )

        # Ground
        renderer.draw_rect(
            0,
            self.height - self.wall_thickness,
            self.width,
            self.wall_thickness,
            "green"
        )
