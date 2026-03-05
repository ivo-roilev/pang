"""
Player entity - Represents the player character.

The player can move left and right based on keyboard input,
with boundaries enforced by the collision system.
"""

from config import CONFIG


class Player:
    """
    Represents the player character.
    
    The player has a position, dimensions, and velocity.
    Movement is controlled via keyboard input (handled by InputHandler).
    """
    
    def __init__(self, x, y, width, height):
        """
        Initialize the player.
        
        Args:
            x: Initial X position (pixels)
            y: Initial Y position (pixels)
            width: Player width (pixels)
            height: Player height (pixels)
        """
        self.position = {"x": x, "y": y}
        self.dimensions = {"width": width, "height": height}
        self.velocity = {"x": 0, "y": 0}
    
    def update(self, delta_time, input_handler):
        """
        Update player state based on input and time.
        
        Handles:
        - Reading input to determine desired movement direction
        - Setting velocity based on input
        - Updating position based on velocity and deltaTime
        
        Args:
            delta_time: Time elapsed since last frame (seconds)
            input_handler: InputHandler instance to check key states
        """
        # Reset horizontal velocity
        self.velocity["x"] = 0
        
        # Check input and set velocity accordingly
        if input_handler.is_left_pressed():
            self.velocity["x"] = -CONFIG["PLAYER_SPEED"]
        elif input_handler.is_right_pressed():
            self.velocity["x"] = CONFIG["PLAYER_SPEED"]
        
        # Update position based on velocity and delta time
        # (frame-independent movement)
        self.position["x"] += self.velocity["x"] * delta_time
    
    def render(self, renderer):
        """
        Render the player as a blue rectangle.
        
        Args:
            renderer: Renderer instance to draw with
        """
        renderer.draw_rect(
            self.position["x"],
            self.position["y"],
            self.dimensions["width"],
            self.dimensions["height"],
            "blue"
        )
