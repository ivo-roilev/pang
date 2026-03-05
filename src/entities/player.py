"""
Player entity - Represents the player character.

NOTE: This is a minimal stub for testing Tasks 1-4.
Task 5 will implement the full Player class.
"""


class Player:
    """Represents the player character (stub version)."""
    
    def __init__(self, x, y, width, height):
        """Initialize the player.
        
        Args:
            x: X position (pixels)
            y: Y position (pixels)
            width: Player width (pixels)
            height: Player height (pixels)
        """
        self.position = {"x": x, "y": y}
        self.dimensions = {"width": width, "height": height}
        self.velocity = {"x": 0, "y": 0}
    
    def update(self, delta_time, input_handler):
        """Update player state (stub - does nothing for now)."""
        pass
    
    def render(self, renderer):
        """Render the player as a blue rectangle."""
        renderer.draw_rect(
            self.position["x"],
            self.position["y"],
            self.dimensions["width"],
            self.dimensions["height"],
            "blue"
        )
