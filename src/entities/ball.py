"""
Ball entity - Represents a bouncing ball hazard with physics.

The ball falls due to gravity, bounces off walls and ground,
and acts as a hazard that ends the game on player contact.
"""

from config import CONFIG


class Ball:
    """
    Represents a ball with physics simulation and integer-based size system.
    
    The ball has position, velocity, and size level. It is affected by gravity
    and bounces off boundaries. The player dies on contact with the ball.
    """
    
    def __init__(self, x, y, size_level, x_direction=1):
        """
        Initialize the ball.
        
        Args:
            x: Initial X position (pixels)
            y: Initial Y position (pixels)
            size_level: Integer size level (1, 2, 3, etc.)
            x_direction: Horizontal direction (+1 right, -1 left)
        """
        self.position = {"x": x, "y": y}
        self.velocity = {
            "x": CONFIG["BALL_SPEED_X"] * x_direction,
            "y": CONFIG["BALL_SPEED_Y"]
        }
        self.size_level = size_level
        self.radius = self._calculate_radius()
        
        # Power-up state attributes
        self.speed_multiplier = 1.0
        self.frozen = False
        self.stored_velocity_x = 0  # For freeze effect
        self.stored_velocity_y = 0  # For freeze effect
        self.freeze_remaining = 0.0 # Seconds remaining on the active freeze (set each frame by game.py)
    
    def _calculate_radius(self):
        """
        Calculate radius from size level.
        
        Size level 1 = smallest ball
        Each level doubles the previous radius
        
        Returns:
            int: Radius in pixels
        """
        return CONFIG["MIN_BALL_RADIUS"] * (2 ** (self.size_level - 1))
    
    def update(self, delta_time):
        """
        Update ball position based on velocity.
        
        Note: Gravity is applied separately via Collision.apply_gravity()
        This method just updates position from current velocity.
        
        Args:
            delta_time: Time elapsed since last frame (seconds)
        """
        # Don't update position if frozen
        if self.frozen:
            return
        
        # Apply speed multiplier to velocity
        effective_velocity_x = self.velocity["x"] * self.speed_multiplier
        effective_velocity_y = self.velocity["y"] * self.speed_multiplier
        
        # Update position from effective velocity
        self.position["x"] += effective_velocity_x * delta_time
        self.position["y"] += effective_velocity_y * delta_time
    
    def render(self, renderer):
        """
        Render the ball as a colored circle based on size level with power-up effects.
        
        Args:
            renderer: Renderer instance to draw with
        """
        color = self.get_color()
        
        # Apply visual effects based on ball state
        if self.frozen:
            # Flash the ball during the final warning window before freeze expires
            if self.freeze_remaining <= CONFIG["FREEZE_FLASH_DURATION"]:
                # Divide the warning window into FREEZE_FLASH_COUNT on/off cycles
                flash_period = CONFIG["FREEZE_FLASH_DURATION"] / CONFIG["FREEZE_FLASH_COUNT"]
                # freeze_remaining counts down, so use (duration - remaining) as elapsed
                elapsed_in_window = CONFIG["FREEZE_FLASH_DURATION"] - self.freeze_remaining
                if elapsed_in_window % flash_period > flash_period / 2:
                    return  # Skip render during the hidden half of each cycle

            # Draw ice crystal overlay for frozen balls
            renderer.draw_circle(
                self.position["x"],
                self.position["y"],
                self.radius + 3,  # Slightly larger for ice effect
                (200, 255, 255),  # Light cyan ice color
                width=2
            )
        elif self.speed_multiplier < 1.0:
            # Draw slow-motion visual tint (darker blue)
            renderer.draw_circle(
                self.position["x"],
                self.position["y"],
                self.radius,
                (100, 100, 255),  # Dark blue tint
                width=1
            )
        
        # Draw main ball
        renderer.draw_circle(
            self.position["x"],
            self.position["y"],
            self.radius,
            color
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
    
    def can_split(self):
        """
        Check if this ball can split (is larger than minimum size).
        
        Returns:
            bool: True if ball can split, False if it should disappear
        """
        return self.size_level > 1
    
    def split(self):
        """
        Split this ball into two smaller balls.
        
        Returns:
            list[Ball]: Two new balls with size level-1, or empty list if cannot split
        """
        if not self.can_split():
            return []
        
        next_size = self.size_level - 1
        x, y = self.position["x"], self.position["y"]
        
        return [
            Ball(x, y, next_size, x_direction=-1),
            Ball(x, y, next_size, x_direction=1),
        ]
    
    def get_color(self):
        """
        Get the color for this ball based on its size level.
        
        Returns:
            tuple: RGB color tuple
        """
        colors = CONFIG["BALL_COLORS"]
        # Cap at the last color for sizes beyond the list
        color_index = min(self.size_level - 1, len(colors) - 1)
        return colors[color_index]
