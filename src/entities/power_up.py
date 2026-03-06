"""
Power-up entity - Represents a collectible power-up with physics and effects.
"""

import time
import math
from enum import Enum

from config import CONFIG


class PowerUpType(Enum):
    """Enumeration of all power-up types."""
    MULTI_ROPE = "MULTI_ROPE"
    SPEED_BOOST = "SPEED_BOOST"
    SHIELD = "SHIELD"
    PIERCING_ROPE = "PIERCING_ROPE"
    ANCHOR_ROPE = "ANCHOR_ROPE"
    SLOW_TIME = "SLOW_TIME"
    FREEZE = "FREEZE"


class PowerUp:
    """Collectible power-up entity that falls with gravity and can be collected by the player."""
    
    def __init__(self, x: float, y: float, power_up_type: PowerUpType):
        """Initialize a power-up entity.
        
        Args:
            x: Initial x position
            y: Initial y position
            power_up_type: Type of power-up
        """
        self.x = x
        self.y = y
        self.type = power_up_type
        self.velocity_y = 0.0
        self.lifetime = CONFIG["POWER_UP_LIFETIME"]
        self.collected = False
        self.spawn_time = time.time()
        self.on_ground = False
        
        # Get configuration for this power-up type
        self.config = CONFIG["POWER_UP_TYPES"][self.type.value]
        self.color = self.config["color"]
        self.shape = self.config["shape"]
        self.size = CONFIG["POWER_UP_SIZE"]
        
    def update(self, delta_time: float) -> None:
        """Update power-up physics and lifetime.
        
        Args:
            delta_time: Time elapsed since last update in seconds
        """
        if self.collected:
            return
            
        # Update lifetime
        self.lifetime -= delta_time
        
        # Apply gravity if not on ground
        if not self.on_ground:
            self.velocity_y += CONFIG["POWER_UP_GRAVITY"] * delta_time
            self.y += self.velocity_y * delta_time
            
            # Check ground collision (shapes render centered, so bottom = y + size/2)
            ground_y = CONFIG["FIELD_HEIGHT"] - CONFIG["WALL_THICKNESS"] - self.size // 2
            if self.y >= ground_y:
                self.y = ground_y
                self.velocity_y = 0
                self.on_ground = True
    
    def render(self, renderer) -> None:
        """Render the power-up.
        
        Args:
            renderer: The renderer instance
        """
        if self.collected:
            return
        
        # Flicker 5 times before despawning (during expiry warning period)
        expiry_warning = CONFIG["POWER_UP_EXPIRY_WARNING"]
        if self.lifetime <= expiry_warning:
            # 5 full blinks over the warning period (each blink = visible + invisible)
            blink_progress = (expiry_warning - self.lifetime) / expiry_warning
            blink_index = int(blink_progress * 5)
            # Use fractional part to determine visible/invisible within each blink
            blink_phase = (blink_progress * 5) - blink_index
            if blink_phase >= 0.5:
                return  # Invisible during second half of each blink
            
        # Calculate bobbing offset while falling (stop bobbing once on ground)
        if not self.on_ground:
            current_time = time.time()
            bob_offset = CONFIG["POWER_UP_BOB_AMPLITUDE"] * math.sin(
                current_time * CONFIG["POWER_UP_BOB_FREQUENCY"] * 2 * math.pi
            )
        else:
            bob_offset = 0
        
        # Render position includes bobbing offset (visual only)
        render_y = self.y + bob_offset
        
        # Render based on shape
        if self.shape == "circle":
            renderer.draw_circle(self.x, render_y, self.size // 2, self.color)
        elif self.shape == "star":
            self._draw_star(renderer, self.x, render_y, self.size // 2, self.color)
        elif self.shape == "shield":
            self._draw_shield(renderer, self.x, render_y, self.size, self.color)
        elif self.shape == "triangle":
            self._draw_triangle(renderer, self.x, render_y, self.size, self.color)
        elif self.shape == "anchor":
            self._draw_anchor(renderer, self.x, render_y, self.size, self.color)
        elif self.shape == "clock":
            self._draw_clock(renderer, self.x, render_y, self.size // 2, self.color)
        elif self.shape == "snowflake":
            self._draw_snowflake(renderer, self.x, render_y, self.size // 2, self.color)
        else:
            # Default to circle for unknown shapes
            renderer.draw_circle(self.x, render_y, self.size // 2, self.color)
    
    def _draw_star(self, renderer, x: float, y: float, radius: float, color: tuple) -> None:
        """Draw a star shape."""
        points = []
        for i in range(10):
            angle = math.pi * i / 5
            if i % 2 == 0:
                r = radius
            else:
                r = radius * 0.5
            px = x + r * math.cos(angle - math.pi / 2)
            py = y + r * math.sin(angle - math.pi / 2)
            points.append((px, py))
        renderer.draw_polygon(points, color)
    
    def _draw_shield(self, renderer, x: float, y: float, size: float, color: tuple) -> None:
        """Draw a shield shape."""
        half_size = size // 2
        points = [
            (x - half_size, y - half_size),
            (x + half_size, y - half_size),
            (x + half_size, y),
            (x, y + half_size),
            (x - half_size, y)
        ]
        renderer.draw_polygon(points, color)
    
    def _draw_triangle(self, renderer, x: float, y: float, size: float, color: tuple) -> None:
        """Draw a triangle shape."""
        half_size = size // 2
        points = [
            (x, y - half_size),
            (x + half_size, y + half_size),
            (x - half_size, y + half_size)
        ]
        renderer.draw_polygon(points, color)
    
    def _draw_anchor(self, renderer, x: float, y: float, size: float, color: tuple) -> None:
        """Draw an anchor shape."""
        # Simple anchor representation - vertical line with crossbars
        half_size = size // 2
        # Vertical bar
        renderer.draw_line(x - 2, y - half_size, x - 2, y + half_size, color)
        renderer.draw_line(x + 2, y - half_size, x + 2, y + half_size, color)
        # Top crossbar
        renderer.draw_line(x - half_size, y - half_size, x + half_size, y - half_size, color)
        # Bottom crossbar
        renderer.draw_line(x - half_size // 2, y, x + half_size // 2, y, color)
    
    def _draw_clock(self, renderer, x: float, y: float, radius: float, color: tuple) -> None:
        """Draw a clock shape."""
        # Circle outline
        renderer.draw_circle(x, y, radius, color, width=2)
        # Hour hand
        hour_x = x + radius * 0.5 * math.cos(-math.pi / 3)
        hour_y = y + radius * 0.5 * math.sin(-math.pi / 3)
        renderer.draw_line(x, y, hour_x, hour_y, color)
        # Minute hand
        minute_x = x + radius * 0.8 * math.cos(math.pi / 6)
        minute_y = y + radius * 0.8 * math.sin(math.pi / 6)
        renderer.draw_line(x, y, minute_x, minute_y, color)
    
    def _draw_snowflake(self, renderer, x: float, y: float, radius: float, color: tuple) -> None:
        """Draw a snowflake shape."""
        # Draw 6 lines in a star pattern
        for i in range(6):
            angle = math.pi * i / 3
            end_x = x + radius * math.cos(angle)
            end_y = y + radius * math.sin(angle)
            renderer.draw_line(x, y, end_x, end_y, color)
            # Add small crossbars on each line
            mid_x = x + radius * 0.6 * math.cos(angle)
            mid_y = y + radius * 0.6 * math.sin(angle)
            cross_angle = angle + math.pi / 2
            cross1_x = mid_x + radius * 0.2 * math.cos(cross_angle)
            cross1_y = mid_y + radius * 0.2 * math.sin(cross_angle)
            cross2_x = mid_x - radius * 0.2 * math.cos(cross_angle)
            cross2_y = mid_y - radius * 0.2 * math.sin(cross_angle)
            renderer.draw_line(cross1_x, cross1_y, cross2_x, cross2_y, color)
    
    def collect(self) -> None:
        """Mark the power-up as collected."""
        self.collected = True
    
    def is_expired(self) -> bool:
        """Check if the power-up has expired.
        
        Returns:
            True if the power-up has expired, False otherwise
        """
        return self.lifetime <= 0
    
    def get_collision_bounds(self) -> tuple:
        """Get the collision bounds for the power-up.
        
        Returns:
            Tuple of (x, y, width, height) for collision detection
        """
        return (self.x - self.size // 2, self.y - self.size // 2, self.size, self.size)
    
    def should_show_expiry_warning(self) -> bool:
        """Check if the power-up should show expiry warning flicker.
        
        Returns:
            True if the power-up is in the warning period, False otherwise
        """
        return self.lifetime <= CONFIG["POWER_UP_EXPIRY_WARNING"]
