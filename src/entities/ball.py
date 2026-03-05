"""
Ball entity - Represents a bouncing ball hazard with physics.

The ball falls due to gravity, bounces off walls and ground,
and acts as a hazard that ends the game on player contact.
"""

from config import CONFIG


class Ball:
    """
    Represents a ball with physics simulation.
    
    The ball has position, velocity, and radius. It is affected by gravity
    and bounces off boundaries. The player dies on contact with the ball.
    """
    
    def __init__(self, x, y, radius):
        """
        Initialize the ball.
        
        Args:
            x: Initial X position (pixels)
            y: Initial Y position (pixels)
            radius: Ball radius (pixels)
        """
        self.position = {"x": x, "y": y}
        self.velocity = {"x": CONFIG["BALL_SPEED_X"], "y": CONFIG["BALL_SPEED_Y"]}
        self.radius = radius
    
    def update(self, delta_time):
        """
        Update ball position based on velocity.
        
        Note: Gravity is applied separately via Collision.apply_gravity()
        This method just updates position from current velocity.
        
        Args:
            delta_time: Time elapsed since last frame (seconds)
        """
        # Update position from velocity
        self.position["x"] += self.velocity["x"] * delta_time
        self.position["y"] += self.velocity["y"] * delta_time
    
    def render(self, renderer):
        """
        Render the ball as a red circle.
        
        Args:
            renderer: Renderer instance to draw with
        """
        renderer.draw_circle(
            self.position["x"],
            self.position["y"],
            self.radius,
            "red"
        )
    
    def get_bounds(self):
        """
        Get axis-aligned bounding box (AABB) for collision detection.
        
        Returns:
            dict: {"left": x, "right": x, "top": y, "bottom": y}
        """
        return {
            "left": self.position["x"] - self.radius,
            "right": self.position["x"] + self.radius,
            "top": self.position["y"] - self.radius,
            "bottom": self.position["y"] + self.radius,
        }
