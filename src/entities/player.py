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
        
        # Power-up state attributes
        self.speed_multiplier = 1.0
        self.is_invincible = False
        self.max_ropes = 1
        self.anchor_rope = False
        
        # Shield flash state — after the shield absorbs a hit the player flashes
        # for a brief grace period before becoming mortal again
        self.shield_flash_active = False  # True while flashing post-hit
        self.shield_flash_timer = 0.0     # Seconds elapsed since flash started
    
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
        base_speed = CONFIG["PLAYER_SPEED"] * self.speed_multiplier
        if input_handler.is_left_pressed():
            self.velocity["x"] = -base_speed
        elif input_handler.is_right_pressed():
            self.velocity["x"] = base_speed
        
        # Update position based on velocity and delta time
        # (frame-independent movement)
        self.position["x"] += self.velocity["x"] * delta_time
        
        # Advance shield flash grace period
        if self.shield_flash_active:
            self.shield_flash_timer += delta_time
            if self.shield_flash_timer >= CONFIG["SHIELD_FLASH_DURATION"]:
                self.shield_flash_active = False
                self.shield_flash_timer = 0.0
    
    def render(self, renderer):
        """
        Render the player as a blue rectangle with power-up visual effects.
        
        Args:
            renderer: Renderer instance to draw with
        """
        # During flash grace period: alternate player visibility (3 on/off cycles)
        if self.shield_flash_active:
            flash_period = CONFIG["SHIELD_FLASH_DURATION"] / CONFIG["SHIELD_FLASH_COUNT"]
            visible = (self.shield_flash_timer % flash_period) < (flash_period / 2)
            if not visible:
                return  # Skip render during the hidden phase of a flash
        
        # Draw shield aura if invincible
        if self.is_invincible:
            # Draw yellow shield outline around player
            aura_margin = 5
            renderer.draw_rect(
                self.position["x"] - aura_margin,
                self.position["y"] - aura_margin,
                self.dimensions["width"] + aura_margin * 2,
                self.dimensions["height"] + aura_margin * 2,
                "yellow",
                border_width=3
            )
        
        # Draw speed trail effect if speed boosted
        if self.speed_multiplier > 1.0:
            # Draw motion blur lines behind player
            trail_length = int(20 * (self.speed_multiplier - 1.0))
            trail_x = self.position["x"] - trail_length if self.velocity["x"] > 0 else self.position["x"] + self.dimensions["width"] + trail_length
            
            for i in range(3):
                trail_offset = i * 5
                if self.velocity["x"] > 0:
                    renderer.draw_line(
                        trail_x - trail_offset,
                        self.position["y"] + self.dimensions["height"] // 2,
                        self.position["x"],
                        self.position["y"] + self.dimensions["height"] // 2,
                        "cyan",
                        width=2
                    )
                else:
                    renderer.draw_line(
                        self.position["x"] + self.dimensions["width"],
                        self.position["y"] + self.dimensions["height"] // 2,
                        trail_x + trail_offset,
                        self.position["y"] + self.dimensions["height"] // 2,
                        "cyan",
                        width=2
                    )
        
        # Draw player
        renderer.draw_rect(
            self.position["x"],
            self.position["y"],
            self.dimensions["width"],
            self.dimensions["height"],
            "blue"
        )
