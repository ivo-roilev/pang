"""
Game class - Main orchestration for the game loop.
"""

import pygame
import time
from rendering.pygame_renderer import PygameRenderer
from input.input_handler import InputHandler
from entities.field import Field
from entities.player import Player
from entities.ball import Ball
from entities.rope import Rope
from entities.ball_manager import BallManager
from entities.level_manager import LevelManager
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
        self.level_manager = None  # Phase 5: LevelManager for level progression
        self.rope = None  # Phase 3: Rope entity
        self.rope_active = False  # Phase 3: Track whether rope is currently active
        self.state = "initial_welcome"  # Phase 5: Start with welcome screen
        self.last_time = 0
        self.running = True
        
        # Phase 5: Countdown system
        self.welcome_start_time = 0
        self.countdown_start_time = 0
        self.current_message_index = 0
        self.level_complete_start_time = 0

    def init(self):
        """Initialize game systems."""
        pygame.init()
        
        self.renderer = PygameRenderer(
            CONFIG["FIELD_WIDTH"],
            CONFIG["FIELD_HEIGHT"],
            CONFIG["GAME_TITLE"]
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
        
        # Phase 5: Initialize LevelManager and BallManager
        self.level_manager = LevelManager()
        self.ball_manager = BallManager()
        
        # Start with initial welcome screen
        self.start_initial_welcome()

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
            
            # Phase 5: Check win condition and trigger level complete
            if self.ball_manager.check_win_condition():
                self.start_level_complete_pause()
        
        elif self.state == "initial_welcome":
            # Phase 5: Update initial welcome sequence
            self.update_initial_welcome()
        
        elif self.state == "level_countdown":
            # Phase 5: Update countdown during countdown state
            self.update_countdown()
        
        elif self.state == "level_complete_pause":
            # Phase 5: Update level complete pause
            self.update_level_complete_pause()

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
        
        # Phase 5: Render state-specific overlays
        if self.state == "initial_welcome":
            self.render_initial_welcome()
        elif self.state == "level_countdown":
            self.render_countdown()
        elif self.state == "level_complete_pause":
            self.render_level_complete()
        elif self.state == "game_over":
            self.renderer.draw_text(
                CONFIG["GAME_OVER_MESSAGE"],
                CONFIG["FIELD_WIDTH"] // 2,
                CONFIG["FIELD_HEIGHT"] // 2,
                color="red",
                size=48
            )
        
        self.renderer.present()
    
    def start_initial_welcome(self):
        """Start the initial welcome sequence (first time only)."""
        self.state = "initial_welcome"
        self.welcome_start_time = time.time()
        self.current_message_index = 0
    
    def start_level_countdown(self):
        """Start the countdown before a level starts (2, 1, Start)."""
        self.state = "level_countdown"
        self.countdown_start_time = time.time()
        self.current_message_index = 0
    
    def start_level_complete_pause(self):
        """Start the pause after level completion."""
        self.state = "level_complete_pause"
        self.level_complete_start_time = time.time()
    
    def update_initial_welcome(self):
        """Update initial welcome sequence."""
        if self.state != "initial_welcome":
            return
        
        current_time = time.time()
        elapsed = current_time - self.welcome_start_time
        
        # Each message lasts 1 second
        message_index = int(elapsed)
        
        if message_index < len(CONFIG["WELCOME_MESSAGES"]):
            self.current_message_index = message_index
        else:
            # Welcome finished, start level 1 countdown
            self.start_level_countdown()
    
    def update_countdown(self):
        """Update level countdown state (2, 1, Start)."""
        if self.state != "level_countdown":
            return
        
        current_time = time.time()
        elapsed = current_time - self.countdown_start_time
        
        # Each message lasts 1 second
        message_index = int(elapsed)
        
        if message_index < len(CONFIG["LEVEL_COUNTDOWN_MESSAGES"]):
            self.current_message_index = message_index
        else:
            # Countdown finished, start playing
            self.start_playing_level()
    
    def update_level_complete_pause(self):
        """Update level complete pause state."""
        if self.state != "level_complete_pause":
            return
        
        current_time = time.time()
        elapsed = current_time - self.level_complete_start_time
        
        # Wait for victory message duration
        if elapsed >= CONFIG["LEVEL_COMPLETE_DURATION"]:
            # Advance to next level and start countdown
            self.level_manager.advance_level()
            self.start_level_countdown()
    
    def start_playing_level(self):
        """Start playing the current level."""
        self.state = "playing"
        
        # Clear existing balls and create new ones for current level
        self.ball_manager.clear_all()
        self.level_manager.create_balls_for_level(
            level=self.level_manager.get_current_level(),
            ball_manager=self.ball_manager
        )
    
    def render_initial_welcome(self):
        """Render the initial welcome message."""
        if self.current_message_index < len(CONFIG["WELCOME_MESSAGES"]):
            message = CONFIG["WELCOME_MESSAGES"][self.current_message_index]
            self.renderer.draw_text(
                message,
                CONFIG["FIELD_WIDTH"] // 2,
                CONFIG["FIELD_HEIGHT"] // 2,
                color="cyan",
                size=48
            )
    
    def render_countdown(self):
        """Render the level countdown message (2, 1, Start)."""
        if self.current_message_index < len(CONFIG["LEVEL_COUNTDOWN_MESSAGES"]):
            message = CONFIG["LEVEL_COUNTDOWN_MESSAGES"][self.current_message_index]
            
            # Show level number with first message
            if self.current_message_index == 0:
                current_level = self.level_manager.get_current_level()
                level_text = f"Level {current_level}"
                self.renderer.draw_text(
                    level_text,
                    CONFIG["FIELD_WIDTH"] // 2,
                    CONFIG["FIELD_HEIGHT"] // 2 - 60,
                    color="white",
                    size=36
                )
            
            self.renderer.draw_text(
                message,
                CONFIG["FIELD_WIDTH"] // 2,
                CONFIG["FIELD_HEIGHT"] // 2,
                color="white",
                size=48
            )
    
    def render_level_complete(self):
        """Render the level complete message."""
        current_level = self.level_manager.get_current_level()
        message = f"You won level {current_level}!"
        sub_message = "Congratulations!"
        
        self.renderer.draw_text(
            message,
            CONFIG["FIELD_WIDTH"] // 2,
            CONFIG["FIELD_HEIGHT"] // 2 - 30,
            color="green",
            size=48
        )
        self.renderer.draw_text(
            sub_message,
            CONFIG["FIELD_WIDTH"] // 2,
            CONFIG["FIELD_HEIGHT"] // 2 + 30,
            color="yellow",
            size=36
        )
