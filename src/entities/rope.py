"""
Rope entity - Represents a rope shot upward by the player.

The rope extends upward at constant speed until it reaches the ceiling
or collides with the ball. It can be shot by the player via spacebar.
"""

from config import CONFIG


class Rope:
    """
    Represents a rope projectile.
    
    The rope is anchored at ground level with initial extent equal to player height.
    It extends upward at constant velocity until reaching the ceiling or hitting the ball.
    The rope anchor position is fixed at ground level; only the x-coordinate changes with player.
    """
    
    def __init__(self, x, ground_y, initial_extent):
        """
        Initialize a rope anchored at ground level.
        
        Args:
            x: Anchor X position (player center, pixels)
            ground_y: Ground Y position (where rope is anchored, pixels)
            initial_extent: Initial rope length (e.g., player height, pixels)
        """
        self.position = {"x": x, "y": ground_y}  # Anchor point (ground level)
        self.extent = initial_extent  # Length of rope extending upward from anchor
        self.active = True  # Whether rope is currently active
        
        # Power-up special behavior flags
        self.is_piercing = False  # Piercing rope - passes through balls
        self.is_anchor = False  # Anchor rope - persists at ceiling
    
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
        (position.x, position.y - extent). Special rope types have different colors.
        
        Args:
            renderer: Renderer instance to draw with
        """
        if not self.active:
            return
        
        # Determine rope color based on special type
        if self.is_piercing:
            color = "magenta"
        elif self.is_anchor:
            color = "gray"
        else:
            color = CONFIG["ROPE_COLOR"]
        
        # Draw rope as a vertical line from base upward
        # Start point: player center horizontal, player top vertical
        # End point: player center horizontal, up by extent length
        start_x = self.position["x"]
        start_y = self.position["y"]
        end_x = self.position["x"]
        end_y = self.position["y"] - self.extent
        
        renderer.draw_line(
            start_x, start_y, end_x, end_y,
            color,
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
