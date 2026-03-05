"""
Game class - Main orchestration for the game loop.
"""

import pygame
import time
import random
from rendering.pygame_renderer import PygameRenderer
from input.input_handler import InputHandler
from entities.field import Field
from entities.player import Player
from entities.ball import Ball
from entities.rope import Rope
from entities.ball_manager import BallManager
from entities.level_manager import LevelManager
from physics.collision import Collision
from rendering.camera import Camera
from rendering.particle_system import ParticleSystem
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
        
        # Phase 6: Visual effects systems
        self.camera = None
        self.particle_system = None
        
        # Phase 5: Countdown system
        self.welcome_start_time = 0
        self.countdown_start_time = 0
        self.current_message_index = 0
        self.level_complete_start_time = 0
        
        # Performance monitoring (toggle with F3)
        self.show_debug_overlay = False
        self._frame_times = []  # Rolling window of recent frame times
        self._max_frame_samples = 60  # Track last 60 frames for average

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
        
        # Phase 6: Initialize visual effects systems
        self.camera = Camera()
        self.particle_system = ParticleSystem(max_particles=CONFIG["MAX_PARTICLES"])
        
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
        # Phase 6: Spawn particle burst at ball position with its color
        ball_color = hit_ball.get_color()
        self.particle_system.spawn_burst(
            x=hit_ball.position["x"],
            y=hit_ball.position["y"],
            color=ball_color,
            count=CONFIG["POP_PARTICLE_COUNT"],
            speed_min=CONFIG["POP_PARTICLE_SPEED_MIN"],
            speed_max=CONFIG["POP_PARTICLE_SPEED_MAX"],
            lifetime=CONFIG["POP_PARTICLE_LIFETIME"],
            radius=CONFIG["POP_PARTICLE_RADIUS"],
            gravity=CONFIG["POP_PARTICLE_GRAVITY"]
        )
        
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
            
            # Track frame time for performance monitoring
            self._track_frame_time(delta_time)
            
            # Cap at target FPS
            clock.tick(CONFIG["TARGET_FPS"])
        
        pygame.quit()

    def update(self, delta_time):
        """Update game state."""
        # Phase 6: Update camera and particle system every frame
        self.camera.update(delta_time)
        self.particle_system.update(delta_time)
        
        # Update input handler for all states (needed for skip input during countdowns)
        self.input_handler.update()
        
        if self.state == "playing":
            # Toggle debug overlay with F3
            if self.input_handler.is_debug_toggle_pressed():
                self.show_debug_overlay = not self.show_debug_overlay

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
                    # Phase 6: Trigger camera shake before game over
                    self.camera.start_shake(CONFIG["SHAKE_INTENSITY"], CONFIG["SHAKE_DURATION"])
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
            self.update_level_complete_pause(delta_time)

    def render(self):
        """Render game state."""
        self.renderer.clear()
        
        # Phase 6: Apply camera offset for entity rendering
        offset_x, offset_y = self.camera.get_offset()
        self.renderer.set_offset(offset_x, offset_y)
        
        self.field.render(self.renderer)
        # Render all balls through BallManager
        self.ball_manager.render_all(self.renderer)
        
        # Phase 3: Render rope before player so player can occlude it while overlapping.
        if self.is_rope_active():
            self.rope.render(self.renderer)

        # Render player after rope so player appears on top.
        self.player.render(self.renderer)
        
        # Phase 6: Reset camera offset before particles and text
        self.renderer.reset_offset()
        
        # Phase 6: Render particles (not affected by camera shake)
        self.particle_system.render(self.renderer)
        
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
        
        # Performance monitoring overlay (F3 to toggle)
        if self.show_debug_overlay:
            self.render_debug_overlay()
        
        self.renderer.present()
    
    def start_initial_welcome(self):
        """Start the initial welcome sequence (first time only)."""
        self.state = "initial_welcome"
        self.welcome_start_time = time.time()
        self.current_message_index = 0
    
    def start_level_countdown(self):
        """Start the countdown before a level starts (Ready?, Start!)."""
        self.state = "level_countdown"
        self.countdown_start_time = time.time()
        self.current_message_index = 0
    
    def start_level_complete_pause(self):
        """Start the pause after level completion."""
        self.state = "level_complete_pause"
        self.level_complete_start_time = time.time()
        
        # Phase 6: Spawn initial firework bursts for immediate celebration
        for _ in range(5):  # 5 initial burst points
            burst_x = random.uniform(150, CONFIG["FIELD_WIDTH"] - 150)
            self.particle_system.spawn_confetti(
                field_left=burst_x - 30,  # Tight burst area
                field_right=burst_x + 30,
                ceiling_y=random.uniform(30, 120),  # Random heights
                count=20,  # Particles per burst
                colors=CONFIG["CONFETTI_COLORS"],
                speed_min=CONFIG["CONFETTI_SPEED_MIN"],
                speed_max=CONFIG["CONFETTI_SPEED_MAX"],
                wobble=CONFIG["CONFETTI_WOBBLE"],
                lifetime=CONFIG["CONFETTI_LIFETIME"],
                radius=CONFIG["CONFETTI_RADIUS"],
                gravity=CONFIG["CONFETTI_GRAVITY"]
            )
    
    def update_initial_welcome(self):
        """Update initial welcome sequence."""
        if self.state != "initial_welcome":
            return
        
        # Check for skip input (space key) - advance to next message
        if self.input_handler.is_shoot_pressed():
            self.current_message_index += 1
            self.welcome_start_time = time.time()  # Reset timer for next message
        else:
            # Auto-advance based on elapsed time
            current_time = time.time()
            elapsed = current_time - self.welcome_start_time
            
            # Calculate which message should be shown based on elapsed time
            calculated_index = int(elapsed)
            
            # Only update if it's a progression (don't go backwards after skipping)
            if calculated_index > self.current_message_index:
                self.current_message_index = calculated_index
        
        if self.current_message_index >= len(CONFIG["WELCOME_MESSAGES"]):
            # Welcome finished, start level 1 countdown
            self.start_level_countdown()
    
    def update_countdown(self):
        """Update level countdown state (Ready?, Start!)."""
        if self.state != "level_countdown":
            return
        
        # Check for skip input (space key) - advance to next message
        if self.input_handler.is_shoot_pressed():
            self.current_message_index += 1
            self.countdown_start_time = time.time()  # Reset timer for next message
        else:
            # Auto-advance based on elapsed time
            current_time = time.time()
            elapsed = current_time - self.countdown_start_time
            
            # Calculate which message should be shown based on elapsed time
            calculated_index = int(elapsed)
            
            # Only update if it's a progression (don't go backwards after skipping)
            if calculated_index > self.current_message_index:
                self.current_message_index = calculated_index
        
        if self.current_message_index >= len(CONFIG["LEVEL_COUNTDOWN_MESSAGES"]):
            # Countdown finished, start playing
            self.start_playing_level()
    
    def update_level_complete_pause(self, delta_time):
        """Update level complete pause state."""
        if self.state != "level_complete_pause":
            return
        
        current_time = time.time()
        elapsed = current_time - self.level_complete_start_time
        
        # Phase 6: Create firework bursts instead of continuous stream
        # Spawn bursts every 0.3 seconds for firework effect
        if int(elapsed * 3.33) > int((elapsed - delta_time) * 3.33):  # Trigger every ~0.3s
            burst_count = 15  # Particles per burst
            for _ in range(3):  # Multiple burst points
                burst_x = random.uniform(100, CONFIG["FIELD_WIDTH"] - 100)  # Random position
                self.particle_system.spawn_confetti(
                    field_left=burst_x - 50,  # Small area around burst point
                    field_right=burst_x + 50,
                    ceiling_y=random.uniform(50, 150),  # Random height
                    count=burst_count,
                    colors=CONFIG["CONFETTI_COLORS"],
                    speed_min=CONFIG["CONFETTI_SPEED_MIN"],
                    speed_max=CONFIG["CONFETTI_SPEED_MAX"],
                    wobble=CONFIG["CONFETTI_WOBBLE"],
                    lifetime=CONFIG["CONFETTI_LIFETIME"],
                    radius=CONFIG["CONFETTI_RADIUS"],
                    gravity=CONFIG["CONFETTI_GRAVITY"]
                )
        
        # Check for skip input (space key) or wait for victory message duration
        if self.input_handler.is_shoot_pressed() or elapsed >= CONFIG["LEVEL_COMPLETE_DURATION"]:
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
        """Render the level countdown message (Ready?, Start!)."""
        if self.current_message_index < len(CONFIG["LEVEL_COUNTDOWN_MESSAGES"]):
            message = CONFIG["LEVEL_COUNTDOWN_MESSAGES"][self.current_message_index]
            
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
    
    def _track_frame_time(self, delta_time):
        """
        Record frame time for the performance overlay.
        
        Maintains a rolling window of the last N frame times so we can
        compute a stable average FPS without large fluctuations.
        
        Args:
            delta_time: Time elapsed this frame (seconds)
        """
        self._frame_times.append(delta_time)
        if len(self._frame_times) > self._max_frame_samples:
            self._frame_times.pop(0)
    
    def render_debug_overlay(self):
        """
        Render performance monitoring overlay (top-left corner).
        
        Shows FPS, frame time in ms, and current ball count.
        Toggled on/off with F3.
        """
        if not self._frame_times:
            return
        
        avg_dt = sum(self._frame_times) / len(self._frame_times)
        fps = 1.0 / avg_dt if avg_dt > 0 else 0
        frame_ms = avg_dt * 1000
        ball_count = self.ball_manager.get_ball_count()
        level = self.level_manager.get_current_level()
        
        # Draw semi-transparent background area would need Surface alpha;
        # keep it simple — just draw text with a small offset for readability.
        x, y = 70, 20
        line_height = 18
        size = 22
        
        self.renderer.draw_text(f"FPS: {fps:.0f}", x, y, color="green", size=size)
        self.renderer.draw_text(f"Frame: {frame_ms:.1f}ms", x, y + line_height, color="green", size=size)
        self.renderer.draw_text(f"Balls: {ball_count}", x, y + line_height * 2, color="green", size=size)
        self.renderer.draw_text(f"Level: {level}", x, y + line_height * 3, color="green", size=size)
