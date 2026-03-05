"""
Game class - Main orchestration for the game loop.
"""

import pygame
from rendering.pygame_renderer import PygameRenderer
from input.input_handler import InputHandler
from entities.field import Field
from entities.player import Player
from entities.ball import Ball
from entities.rope import Rope
from entities.ball_manager import BallManager
from physics.collision import Collision
from config import CONFIG


class Game:
    """Main game class that orchestrates the game loop."""

    def __init__(self):
        """Initialize the game."""
        self.renderer = None
        self.input_handler = None
        self.field = None
        self.player = None
        self.ball_manager = None  # Phase 4: BallManager for multiple balls
        self.rope = None  # Phase 3: Rope entity
        self.rope_active = False  # Phase 3: Track whether rope is currently active
        self.state = "playing"  # "playing", "game_over", or "level_win"
        self.last_time = 0
        self.running = True

    def init(self):
        """Initialize game systems."""
        pygame.init()
        
        self.renderer = PygameRenderer(
            CONFIG["FIELD_WIDTH"],
            CONFIG["FIELD_HEIGHT"],
            "Pang - Phase 3"
        )
        
        self.input_handler = InputHandler()
        self.field = Field(
            CONFIG["FIELD_WIDTH"],
            CONFIG["FIELD_HEIGHT"],
            CONFIG["WALL_THICKNESS"]
        )
        
        self.player = Player(
            x=CONFIG["FIELD_WIDTH"] // 2 - CONFIG["PLAYER_WIDTH"] // 2,
            y=self.field.get_ground_y() - CONFIG["PLAYER_HEIGHT"],
            width=CONFIG["PLAYER_WIDTH"],
            height=CONFIG["PLAYER_HEIGHT"]
        )
        
        # Initialize BallManager and create starting ball
        self.ball_manager = BallManager()
        initial_ball = Ball(
            x=CONFIG["FIELD_WIDTH"] // 2,
            y=CONFIG["FIELD_HEIGHT"] // 3,
            radius=CONFIG["BALL_RADIUS"]
        )
        # Set initial ball velocity to follow same pattern
        initial_ball.velocity["x"] = CONFIG["SPLIT_HORIZONTAL_VELOCITY"]
        initial_ball.velocity["y"] = CONFIG["SPLIT_UPWARD_VELOCITY"]
        self.ball_manager.add_ball(initial_ball)

    def is_rope_active(self):
        """
        Check whether a rope is currently active in the game.

        Returns:
            bool: True when exactly one active rope exists, False otherwise
        """
        return self.rope_active and self.rope is not None and self.rope.active

    def can_shoot_rope(self):
        """Return True when player is allowed to create a new rope."""
        return not self.is_rope_active()

    def create_rope(self, x_position):
        """
        Create a rope if no rope is currently active.

        Args:
            x_position: Rope anchor x-position (typically player center)

        Returns:
            bool: True if rope was created, False if blocked by active rope state
        """
        if not self.can_shoot_rope():
            return False

        self.rope = Rope(
            x=x_position,
            ground_y=self.field.get_ground_y(),
            initial_extent=CONFIG["PLAYER_HEIGHT"]
        )
        self.rope_active = True
        return True

    def remove_rope(self):
        """Remove the active rope and reset state so player can shoot again."""
        if self.rope is not None:
            self.rope.deactivate()
        self.rope = None
        self.rope_active = False

    def handle_rope_ball_collision_with_ball(self, hit_ball):
        """Handle rope-ball collision by splitting the specific ball."""
        # Split the ball through BallManager
        self.ball_manager.split_ball(hit_ball)
        
        # Always remove the rope after collision
        self.remove_rope()

    def shoot(self):
        """
        Attempt to fire a rope from the player's center position.

        Returns:
            bool: True if rope was created, False if blocked by active-rope state
        """
        player_center_x = self.player.position["x"] + self.player.dimensions["width"] // 2
        return self.create_rope(player_center_x)

    def start(self):
        """Start the game loop."""
        clock = pygame.time.Clock()
        self.last_time = pygame.time.get_ticks()
        
        while self.running:
            current_time = pygame.time.get_ticks()
            delta_time = (current_time - self.last_time) / 1000.0
            self.last_time = current_time
            
            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            
            self.update(delta_time)
            self.render()
            
            # Cap at target FPS
            clock.tick(CONFIG["TARGET_FPS"])
        
        pygame.quit()

    def update(self, delta_time):
        """Update game state."""
        if self.state == "playing":
            # Only update input and player during playing state
            self.input_handler.update()

            # Task 5: fire rope on key press (not while key is held).
            if self.input_handler.is_shoot_pressed():
                self.shoot()

            self.player.update(delta_time, self.input_handler)
            Collision.check_player_boundaries(self.player, self.field)
            
            # Phase 3: Update rope (before collision checks)
            if self.is_rope_active():
                self.rope.update(delta_time)

                # Remove rope immediately after it reaches the ceiling.
                if Collision.check_rope_ceiling(self.rope, self.field):
                    self.remove_rope()
            
            # Update all balls through BallManager
            self.ball_manager.update_all(delta_time)
            
            # Apply physics and check boundaries for all balls
            for ball in self.ball_manager.get_all_balls():
                Collision.apply_gravity(ball, delta_time)
                Collision.check_ball_boundaries(ball, self.field)

            # Check for rope-ball collisions with splitting
            if self.is_rope_active():
                hit_ball = Collision.check_rope_ball_splitting_collision(self.rope, self.ball_manager)
                if hit_ball:
                    self.handle_rope_ball_collision_with_ball(hit_ball)
            
            # Check for player-ball collisions (game over condition - loss)
            for ball in self.ball_manager.get_all_balls():
                if Collision.check_player_ball_collision(self.player, ball):
                    self.state = "game_over"
                    break
            
            # Check win condition (all balls eliminated)
            if self.ball_manager.check_win_condition():
                self.state = "level_win"

    def render(self):
        """Render game state."""
        self.renderer.clear()
        self.field.render(self.renderer)
        # Render all balls through BallManager
        self.ball_manager.render_all(self.renderer)
        
        # Phase 3: Render rope before player so player can occlude it while overlapping.
        if self.is_rope_active():
            self.rope.render(self.renderer)

        # Render player after rope so player appears on top.
        self.player.render(self.renderer)
        
        # Show game over message if in game over state
        if self.state == "game_over":
            self.renderer.draw_text(
                "GAME OVER",
                CONFIG["FIELD_WIDTH"] // 2,
                CONFIG["FIELD_HEIGHT"] // 2,
                color="red",
                size=48
            )
        
        # Show level complete message if in level_win state
        if self.state == "level_win":
            self.renderer.draw_text(
                "LEVEL COMPLETE!",
                CONFIG["FIELD_WIDTH"] // 2,
                CONFIG["FIELD_HEIGHT"] // 2,
                color="green",
                size=48
            )
        
        self.renderer.present()
