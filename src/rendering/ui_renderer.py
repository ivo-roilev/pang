"""
UI renderer for power-up HUD overlay and visual feedback.
"""

import math
import time

from config import CONFIG


class UIRenderer:
    """Renders power-up UI elements and visual feedback."""
    
    def __init__(self):
        """Initialize the UI renderer."""
        self.flicker_timer = 0.0
        self.flicker_interval = 0.2  # Flicker every 0.2 seconds
        self.show_flicker = False
        
    def render_power_up_hud(self, renderer, power_up_manager) -> None:
        """Render the power-up HUD overlay showing all active effects.
        
        Rope effects (permanent) are shown at the top with no timer bar.
        Timed effects are shown below, each with its own progress bar.
        Effects near expiry flicker to warn the player.
        
        Args:
            renderer: The renderer instance
            power_up_manager: The PowerUpManager instance
        """
        rope_effect = power_up_manager.get_rope_effect()
        timed_effects = power_up_manager.get_timed_effects()
        
        if rope_effect is None and not timed_effects:
            return
        
        # Update the shared flicker timer once per frame (used by expiring effects)
        has_any_warning = any(
            power_up_manager.should_show_expiry_warning(t) for t in timed_effects
        )
        if has_any_warning:
            self._update_flicker()
        
        hud_x = CONFIG["FIELD_WIDTH"] - 100
        hud_y = 30
        slot_height = 55  # Vertical spacing per icon+bar slot
        
        # --- Rope effect: permanent, no timer bar ---
        if rope_effect is not None:
            power_up_config = CONFIG["POWER_UP_TYPES"][rope_effect.value]
            self._draw_power_up_icon(
                renderer, hud_x, hud_y,
                power_up_config["shape"], power_up_config["color"]
            )
            hud_y += slot_height
        
        # --- Timed effects: each with independent timer bar ---
        for effect_type in timed_effects:
            power_up_config = CONFIG["POWER_UP_TYPES"][effect_type.value]
            color = power_up_config["color"]
            shape = power_up_config["shape"]
            
            # Skip this slot during "flicker off" phase if in warning period
            if power_up_manager.should_show_expiry_warning(effect_type) and not self.show_flicker:
                hud_y += slot_height
                continue
            
            self._draw_power_up_icon(renderer, hud_x, hud_y, shape, color)
            
            progress = power_up_manager.get_effect_progress(effect_type)
            self._draw_timer_bar(renderer, hud_x, hud_y + 30, progress)
            
            hud_y += slot_height
    
    def render_collection_burst(self, renderer, x: float, y: float, color: tuple) -> None:
        """Render a particle burst effect when collecting a power-up.
        
        Args:
            renderer: The renderer instance
            x: X position of the collection
            y: Y position of the collection
            color: Color of the collected power-up
        """
        # Create a simple burst effect with lines radiating outward
        num_lines = 12
        line_length = 20
        
        for i in range(num_lines):
            angle = (2 * math.pi * i) / num_lines
            end_x = x + line_length * math.cos(angle)
            end_y = y + line_length * math.sin(angle)
            
            renderer.draw_line(x, y, end_x, end_y, color, width=2)
    
    def _draw_power_up_icon(self, renderer, x: float, y: float, shape: str, color: tuple) -> None:
        """Draw a power-up icon at the specified position.
        
        Args:
            renderer: The renderer instance
            x: X position
            y: Y position
            shape: Shape type
            color: Color tuple
        """
        size = 20  # Icon size
        
        if shape == "circle":
            renderer.draw_circle(x, y, size // 2, color)
        elif shape == "star":
            self._draw_star(renderer, x, y, size // 2, color)
        elif shape == "shield":
            self._draw_shield(renderer, x, y, size, color)
        elif shape == "triangle":
            self._draw_triangle(renderer, x, y, size, color)
        elif shape == "anchor":
            self._draw_anchor(renderer, x, y, size, color)
        elif shape == "clock":
            self._draw_clock(renderer, x, y, size // 2, color)
        elif shape == "snowflake":
            self._draw_snowflake(renderer, x, y, size // 2, color)
        else:
            # Default to circle
            renderer.draw_circle(x, y, size // 2, color)
    
    def _draw_timer_bar(self, renderer, x: float, y: float, progress: float) -> None:
        """Draw a horizontal timer bar showing remaining duration.
        
        Args:
            renderer: The renderer instance
            x: X position
            y: Y position
            progress: Progress ratio (0.0 to 1.0, where 1.0 is full duration)
        """
        bar_width = 60
        bar_height = 6
        
        # Draw background (dark gray)
        renderer.draw_rect(x - bar_width // 2, y - bar_height // 2, bar_width, bar_height, (64, 64, 64))
        
        # Draw progress bar (green to yellow to red based on remaining time)
        if progress > 0.5:
            bar_color = (0, 255, 0)  # Green
        elif progress > 0.25:
            bar_color = (255, 255, 0)  # Yellow
        else:
            bar_color = (255, 0, 0)  # Red
        
        filled_width = int(bar_width * progress)
        if filled_width > 0:
            renderer.draw_rect(
                x - bar_width // 2, 
                y - bar_height // 2, 
                filled_width, 
                bar_height, 
                bar_color
            )
    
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
    
    def _update_flicker(self) -> None:
        """Update the flicker state for expiry warning."""
        current_time = time.time()
        if current_time - self.flicker_timer >= self.flicker_interval:
            self.flicker_timer = current_time
            self.show_flicker = not self.show_flicker
    
    def render_statistics_screen(self, renderer, score_manager) -> None:
        """Render a statistics overlay showing gameplay metrics.
        
        Args:
            renderer: The renderer instance
            score_manager: The ScoreManager instance
        """
        # Statistics display position (center of screen)
        center_x = CONFIG["FIELD_WIDTH"] // 2
        center_y = CONFIG["FIELD_HEIGHT"] // 2
        line_height = 22
        start_y = center_y - 150
        
        # Background panel for readability
        panel_width = 400
        panel_height = 320
        panel_x = center_x - panel_width // 2
        panel_y = center_y - panel_height // 2
        
        # Draw semi-transparent background
        renderer.draw_rect(panel_x, panel_y, panel_width, panel_height, (0, 0, 0), alpha=180)
        
        # Title
        renderer.draw_text(
            "GAME STATISTICS",
            center_x, start_y,
            color="cyan",
            size=28
        )
        
        # Statistics content
        stats = score_manager.statistics
        y_offset = start_y + line_height * 2
        
        # Games played
        renderer.draw_text(
            f"Games Played: {stats.get('games_played', 0)}",
            center_x, y_offset,
            color="white",
            size=20
        )
        
        # Total balls destroyed
        y_offset += line_height
        renderer.draw_text(
            f"Total Balls Destroyed: {stats.get('total_balls_destroyed', 0)}",
            center_x, y_offset,
            color="white",
            size=20
        )
        
        # Total power-ups collected
        y_offset += line_height
        renderer.draw_text(
            f"Power-ups Collected: {stats.get('total_powerups_collected', 0)}",
            center_x, y_offset,
            color="white",
            size=20
        )
        
        # Accuracy
        y_offset += line_height
        accuracy = score_manager.calculate_accuracy()
        renderer.draw_text(
            f"Accuracy: {accuracy:.1f}%",
            center_x, y_offset,
            color="white",
            size=20
        )
        
        # Max combo achieved
        y_offset += line_height
        renderer.draw_text(
            f"Max Combo: {stats.get('max_combo_achieved', 1)}",
            center_x, y_offset,
            color="yellow",
            size=20
        )
        
        # Total points earned
        y_offset += line_height
        renderer.draw_text(
            f"Total Points Earned: {stats.get('total_points_earned', 0)}",
            center_x, y_offset,
            color="gold",
            size=20
        )
        
        # Play time
        y_offset += line_height
        total_playtime = stats.get('total_playtime', 0)
        hours = int(total_playtime // 3600)
        minutes = int((total_playtime % 3600) // 60)
        renderer.draw_text(
            f"Total Play Time: {hours}h {minutes}m",
            center_x, y_offset,
            color="white",
            size=20
        )
        
        # Highest level reached
        y_offset += line_height
        renderer.draw_text(
            f"Highest Level: {stats.get('highest_level_reached', 1)}",
            center_x, y_offset,
            color="white",
            size=20
        )
        
        # Instructions
        y_offset += line_height * 1.5
        renderer.draw_text(
            "Press TAB to close",
            center_x, y_offset,
            color="gray",
            size=16
        )

    def render_score_hud(self, renderer, score_manager, level_manager) -> None:
        """Render the score HUD overlay showing current score, combo, and high scores.
        
        Args:
            renderer: The renderer instance
            score_manager: The ScoreManager instance
            level_manager: The LevelManager instance
        """
        # Score display position (top left)
        score_x = 20
        score_y = 30
        line_height = 25
        
        # Current score
        renderer.draw_text(
            f"Score: {score_manager.current_score}",
            score_x, score_y,
            color="white",
            size=24
        )
        
        # Combo multiplier (if active)
        if score_manager.combo_multiplier > 1:
            combo_y = score_y + line_height
            combo_color = "yellow" if score_manager.combo_multiplier >= 5 else "white"
            renderer.draw_text(
                f"Combo x{score_manager.combo_multiplier}",
                score_x, combo_y,
                color=combo_color,
                size=20
            )
        
        # Level high score (if exists)
        current_level = level_manager.get_current_level()
        level_high_score = score_manager.get_level_high_score(current_level)
        if level_high_score > 0:
            high_score_y = score_y + (line_height * 2)
            renderer.draw_text(
                f"Level Best: {level_high_score}",
                score_x, high_score_y,
                color="magenta",
                size=18
            )
        
        # Overall high score
        if score_manager.overall_high_score > 0:
            overall_high_y = score_y + (line_height * 3)
            renderer.draw_text(
                f"Best: {score_manager.overall_high_score}",
                score_x, overall_high_y,
                color="magenta",
                size=18
            )

    def render_score_popups(self, renderer, score_manager) -> None:
        """Render score popups with floating animation."""
        for popup in score_manager.score_popups:
            alpha = popup.get_alpha()
            if alpha > 0:  # Only render if visible
                color = popup.color[:3]  # Remove alpha channel for pygame font rendering
                
                # Calculate text dimensions for proper centering
                text_size = popup.text_size
                
                # Show combo multiplier if active
                if popup.show_combo and popup.combo_multiplier > 1:
                    text = f"{int(popup.points)} x{popup.combo_multiplier}"
                else:
                    text = f"{int(popup.points)}"
                
                # Ensure text is a proper string for pygame
                text = str(text)
                
                # Render text with shadow for better visibility using dynamic text size
                shadow_color = (0, 0, 0)  # Black shadow
                
                # Draw shadow (offset by 1 pixel)
                renderer.draw_text(
                    text, popup.x + 1, popup.y + 1, 
                    color=shadow_color, size=text_size
                )
                
                # Draw main text - centered on the popup position
                renderer.draw_text(
                    text, popup.x, popup.y, 
                    color=color, size=text_size
                )
