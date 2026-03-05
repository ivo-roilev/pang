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
        self.size_category = self._determine_size_category()
    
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
    
    def _determine_size_category(self):
        """
        Determine size category based on radius.
        
        Returns:
            str: "large", "medium", or "small"
        """
        if self.radius > CONFIG["BALL_RADIUS"]:
            return "large"
        elif self.radius > CONFIG["MIN_BALL_RADIUS"]:
            return "medium"
        else:
            return "small"
    
    def can_split(self):
        """
        Check if this ball can split (is larger than minimum size).
        
        Returns:
            bool: True if ball can split, False if it should disappear
        """
        return self.radius > CONFIG["MIN_BALL_RADIUS"]
    
    def split(self):
        """
        Split this ball into two smaller balls.
        
        Returns:
            list[Ball]: Two new balls with half the radius, or empty list if cannot split
        """
        if not self.can_split():
            return []
        
        # Create two new balls with half the radius
        new_radius = self.radius // 2
        
        # Both balls use constant velocities (same pattern for all balls)
        left_ball = Ball(
            x=self.position["x"],
            y=self.position["y"],
            radius=new_radius
        )
        left_ball.velocity["x"] = -CONFIG["SPLIT_HORIZONTAL_VELOCITY"]
        left_ball.velocity["y"] = CONFIG["SPLIT_UPWARD_VELOCITY"]
        
        right_ball = Ball(
            x=self.position["x"],
            y=self.position["y"],
            radius=new_radius
        )
        right_ball.velocity["x"] = CONFIG["SPLIT_HORIZONTAL_VELOCITY"]
        right_ball.velocity["y"] = CONFIG["SPLIT_UPWARD_VELOCITY"]
        
        return [left_ball, right_ball]
