"""
Rope entity - Represents a rope shot upward by the player.

The rope extends upward at constant speed until it reaches the ceiling
or collides with the ball. It can be shot by the player via spacebar.
"""

from config import CONFIG


class Rope:
    """
    Represents a rope projectile.
    
    The rope starts at the player and extends upward at constant velocity.
    It has a position (base x, base y) and an extent (how far it has grown).
    The rope is either active (visible, extending) or inactive (removed).
    """
    
    def __init__(self, x, y):
        """
        Initialize a rope at the given position.
        
        Args:
            x: Base X position (player center, pixels)
            y: Base Y position (player position, pixels)
        """
        self.position = {"x": x, "y": y}
        self.extent = 0  # Length of rope extending upward (pixels)
        self.active = True  # Whether rope is currently active
    
    def update(self, delta_time):
        """
        Update rope state - extend upward at constant speed.
        
        The rope extends by ROPE_SPEED × delta_time each frame,
        providing frame-independent movement.
        
        Args:
            delta_time: Time elapsed since last frame (seconds)
        """
        if not self.active:
            return
        
        # Extend rope upward by ROPE_SPEED × delta_time
        self.extent += CONFIG["ROPE_SPEED"] * delta_time
    
    def render(self, renderer):
        """
        Render the rope as a vertical line extending upward from base position.
        
        The rope is drawn from (position.x, position.y) upward to
        (position.x, position.y - extent).
        
        Args:
            renderer: Renderer instance to draw with
        """
        if not self.active:
            return
        
        # Draw rope as a vertical line from base upward
        # Start point: player center horizontal, player top vertical
        # End point: player center horizontal, up by extent length
        start_x = self.position["x"]
        start_y = self.position["y"]
        end_x = self.position["x"]
        end_y = self.position["y"] - self.extent
        
        renderer.draw_line(
            start_x, start_y, end_x, end_y,
            CONFIG["ROPE_COLOR"],
            width=3
        )
    
    def get_head_position(self):
        """
        Get the position of the rope tip (head).
        
        Returns:
            dict: {"x": rope.x, "y": rope.y - extent} (tip position)
        """
        return {
            "x": self.position["x"],
            "y": self.position["y"] - self.extent
        }
    
    def deactivate(self):
        """Deactivate the rope so it is no longer rendered or updated."""
        self.active = False
