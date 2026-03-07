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
from entities.rope import Rope
from entities.ball_manager import BallManager
from entities.level_manager import LevelManager
from physics.collision import Collision
from rendering.camera import Camera
from rendering.particle_system import ParticleSystem
from rendering.ui_renderer import UIRenderer
from entities.power_up_manager import PowerUpManager
from entities.power_up_effects import PowerUpEffects
from entities.power_up import PowerUpType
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
        self.rope = None  # Phase 3: Rope entity (legacy, replaced by ropes list)
        self.ropes = []  # Phase 7: List of active ropes for multi-rope support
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
        
        # Game restart tracking
        self._restart_key_count = 0
        self._restart_last_key_time = 0.0
        
        # Statistics screen toggle
        self.show_statistics_screen = False
        
        # Game over scoring info (set when transitioning to game_over state)
        self._game_over_score = 0
        self._game_over_is_new_high = False

    def init(self):
        """Initialize game systems."""
        pygame.init()
        
        self.renderer = PygameRenderer(
            CONFIG["FIELD_WIDTH"],
            CONFIG["FIELD_HEIGHT"],
            CONFIG["GAME_TITLE"]
        )
        
        self.input_handler = InputHandler()
        
        # Hide mouse cursor when over the game window
        pygame.mouse.set_visible(False)
        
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
        
        # Phase 7: Initialize power-up systems
        self.power_up_manager = PowerUpManager()
        self.ui_renderer = UIRenderer()
        
        # Scoring System: Initialize ScoreManager
        from entities.score_manager import ScoreManager
        self.score_manager = ScoreManager()
        
        # Start with initial welcome screen
        self.start_initial_welcome()

    def is_rope_active(self):
        """
        Check whether any rope is currently active in the game.

        Returns:
            bool: True when at least one active rope exists, False otherwise
        """
        return len(self.ropes) > 0 and any(rope.active for rope in self.ropes)

    def _consume_shield(self):
        """Consume the shield power-up on a ball hit.
        
        The shield is single-use: it absorbs exactly one ball hit, even if its
        timer still has time remaining. The shield HUD icon disappears immediately.
        The player then flashes SHIELD_FLASH_COUNT times as a visual grace period
        before becoming mortal again.
        """
        # Remove shield from manager state (does not go through the expiry queue—
        # we handle entity cleanup here directly to avoid double-removal)
        self.power_up_manager.force_expire_effect(PowerUpType.SHIELD)
        # Remove entity-side effect (sets player.is_invincible = False)
        PowerUpEffects.remove_effect(PowerUpType.SHIELD, self.player, self.ball_manager.get_all_balls())
        # Start the flash grace period on the player
        self.player.shield_flash_active = True
        self.player.shield_flash_timer = 0.0

    def can_shoot_rope(self):
        """Return True when player is allowed to create a new rope.

        Anchored ropes (stuck to the ceiling) are treated differently depending
        on the player's rope limit:

        - max_ropes == 1 (default / Anchor Rope power-up): ALL active ropes
          block further shots. An anchor rope that has reached the ceiling still
          occupies the single slot — the player must wait for a ball to hit it.

        - max_ropes > 1 (Multi-Rope power-up active): anchored ropes do NOT
          count toward the limit. They stand as static ceiling barriers while
          the player can fire additional rising ropes up to the max.
        """
        if self.player.max_ropes > 1:
            # Multi-rope: only count rising (non-anchored) ropes
            in_flight_count = len([r for r in self.ropes if r.active and not r.anchored])
        else:
            # Single-rope: all active ropes (including ceiling-anchored) block
            in_flight_count = len([r for r in self.ropes if r.active])
        return in_flight_count < self.player.max_ropes

    def create_rope(self, x_position):
        """
        Create a rope if player hasn't reached their rope limit.

        Args:
            x_position: Rope anchor x-position (typically player center)

        Returns:
            bool: True if rope was created, False if blocked by rope limit
        """
        if not self.can_shoot_rope():
            return False

        new_rope = Rope(
            x=x_position,
            ground_y=self.field.get_ground_y(),
            initial_extent=CONFIG["PLAYER_HEIGHT"]
        )
        
        # Apply anchor flag if player has anchor rope power-up.
        # The effect is NOT consumed per shot — it persists until replaced
        # by another power-up or the level ends.
        if self.player.anchor_rope:
            new_rope.is_anchor = True
        
        self.ropes.append(new_rope)
        self.rope_active = True
        
        # Track rope firing statistics
        self.score_manager.add_rope_fired()
        
        return True

    def remove_rope(self, rope=None):
        """Remove a specific rope or all ropes."""
        if rope is not None:
            rope.deactivate()
            if rope in self.ropes:
                self.ropes.remove(rope)
        else:
            # Remove all ropes
            for rope in self.ropes:
                rope.deactivate()
            self.ropes.clear()
        
        # Update rope_active state
        self.rope_active = self.is_rope_active()

    def handle_rope_ball_collision_with_ball(self, hit_ball, rope):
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
        
        # Phase 7: Attempt to spawn power-up — only splitting balls drop power-ups.
        # Smallest balls (size_level == 1) disappear cleanly with no drop.
        if hit_ball.can_split():
            self.power_up_manager.spawn_from_ball(hit_ball.position["x"], hit_ball.position["y"])
        
        # Add scoring event for ball destruction
        points = self.score_manager.add_ball_score(
            hit_ball.size_level, 
            hit_ball.position["x"], 
            hit_ball.position["y"]
        )
        
        # Track ball destruction statistics
        self.score_manager.add_ball_destruction(hit_ball.size_level)
        
        # Handle special rope behaviors
        if rope.is_anchor:
            # Anchor rope persists at ceiling until ball collision
            self.ball_manager.split_ball(hit_ball)
            self.remove_rope(rope)  # Remove anchor rope after ball hit
        else:
            # Normal rope behavior - remove after collision
            self.ball_manager.split_ball(hit_ball)
            self.remove_rope(rope)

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
        
        # Start session tracking
        self.score_manager.start_session()
        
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
        
        # End session tracking
        self.score_manager.end_session()
        
        pygame.quit()

    def update(self, delta_time):
        """Update game state."""
        # Phase 6: Update camera and particle system every frame
        self.camera.update(delta_time)
        self.particle_system.update(delta_time)
        
        # Phase 7: Update power-up manager
        self.power_up_manager.update(delta_time)
        
        # Update score popups
        self.score_manager.update_popups(delta_time)
        
        # Update input handler for all states (needed for skip input during countdowns)
        self.input_handler.update()
        
        if self.state == "playing":
            # Toggle debug overlay with F3
            if self.input_handler.is_debug_toggle_pressed():
                self.show_debug_overlay = not self.show_debug_overlay
            
            # Toggle statistics screen with TAB
            if self.input_handler.is_stats_toggle_pressed():
                self.show_statistics_screen = not self.show_statistics_screen

            # Task 5: fire rope on key press (not while key is held).
            if self.input_handler.is_shoot_pressed():
                self.shoot()

            self.player.update(delta_time, self.input_handler)
            Collision.check_player_boundaries(self.player, self.field)
            
            # Phase 3: Update ropes (before collision checks)
            for rope in self.ropes[:]:  # Copy list to avoid modification during iteration
                if rope.active:
                    # Anchored ropes are fixed at the ceiling — no position updates needed
                    if rope.anchored:
                        continue
                    
                    rope.update(delta_time)
                    
                    # Remove rope immediately after it reaches the ceiling (unless it's an anchor rope)
                    if Collision.check_rope_ceiling(rope, self.field):
                        if rope.is_anchor:
                            # Anchor rope attaches to ceiling as a persistent barrier
                            rope.anchored = True
                        else:
                            self.remove_rope(rope)
            
            # Update all balls through BallManager
            self.ball_manager.update_all(delta_time)
            
            # Apply physics and check boundaries for all balls
            for ball in self.ball_manager.get_all_balls():
                Collision.apply_gravity(ball, delta_time)
                Collision.check_ball_boundaries(ball, self.field)

            # Check for rope-ball collisions with splitting
            for rope in self.ropes[:]:  # Copy list to avoid modification during iteration
                if rope.active:
                    hit_ball = Collision.check_rope_ball_splitting_collision(rope, self.ball_manager)
                    if hit_ball:
                        self.handle_rope_ball_collision_with_ball(hit_ball, rope)
                        # Track rope hit statistics
                        self.score_manager.add_rope_hit()
            
            # Track rope misses (ropes that disappear without hitting balls)
            for rope in self.ropes[:]:  # Copy list to avoid modification during iteration
                if rope.active and not rope.anchored:
                    # Check if rope is about to expire without hitting any ball
                    if rope.position["y"] <= self.field.get_ceiling_y() + 10:  # Near ceiling
                        # This rope will likely miss, count it as a miss
                        # Only count once per rope to avoid double-counting
                        if not hasattr(rope, 'miss_counted'):
                            rope.miss_counted = True
                            self.score_manager.add_rope_miss()
            
            # Check for player-ball collisions (game over / shield consume)
            for ball in self.ball_manager.get_all_balls():
                if Collision.check_player_ball_collision(self.player, ball):
                    if self.player.is_invincible:
                        # Shield absorbs the hit — consume it and start flash grace period
                        self._consume_shield()
                        break  # Only absorb one hit per frame
                    elif not self.player.shield_flash_active:
                        # No protection — game over
                        # Phase 6: Trigger camera shake before game over
                        self.camera.start_shake(CONFIG["SHAKE_INTENSITY"], CONFIG["SHAKE_DURATION"])
                        # Clear ropes and power-ups so they don't linger on game over screen
                        self.ropes.clear()
                        self.rope_active = False
                        self.power_up_manager.clear_all_power_ups()
                        PowerUpEffects.remove_all_effects(self.player, self.ball_manager.get_all_balls())
                        # Capture final score and check high score before state change
                        self._game_over_score = self.score_manager.current_score
                        self._game_over_is_new_high = self.score_manager.check_overall_high_score()
                        self.state = "game_over"
                        break
            
            # Phase 7: Check for power-up collection
            player_bounds = (
                self.player.position["x"],
                self.player.position["y"],
                self.player.dimensions["width"],
                self.player.dimensions["height"]
            )
            collected_power_up = self.power_up_manager.check_collection(player_bounds)
            if collected_power_up:
                # Update manager state; may return a replaced rope type
                replaced_rope = self.power_up_manager.activate_effect(collected_power_up.type)
                # If a rope mode was swapped out, remove its entity-side effects first
                if replaced_rope is not None:
                    PowerUpEffects.remove_effect(
                        replaced_rope,
                        self.player,
                        self.ball_manager.get_all_balls()
                    )
                # Apply the new effect to the player/balls
                PowerUpEffects.apply_effect(
                    collected_power_up.type,
                    self.player,
                    self.ball_manager.get_all_balls()
                )
                # Add scoring event for power-up collection
                self.score_manager.add_power_up_score(
                    collected_power_up.type.value,
                    collected_power_up.x,
                    collected_power_up.y
                )
                
                # Track power-up collection statistics
                self.score_manager.add_power_up_collection(collected_power_up.type)
                # Render collection burst effect
                self.ui_renderer.render_collection_burst(
                    self.renderer,
                    collected_power_up.x,
                    collected_power_up.y,
                    collected_power_up.color
                )
            
            # Phase 7: Handle per-effect expiration (each timed effect expires independently)
            expired_effects = self.power_up_manager.get_and_clear_expired_effects()
            for expired_type in expired_effects:
                PowerUpEffects.remove_effect(
                    expired_type,
                    self.player,
                    self.ball_manager.get_all_balls()
                )
            
            # Push remaining freeze time to each frozen ball so they can flash before thawing
            freeze_remaining = self.power_up_manager.get_freeze_remaining()
            for ball in self.ball_manager.get_all_balls():
                if ball.frozen:
                    ball.freeze_remaining = freeze_remaining
            
            # Phase 5: Check win condition and trigger level complete
            if self.ball_manager.check_win_condition():
                # Add level completion bonus
                self.score_manager.add_level_completion_bonus()
                # Check for high score
                current_level = self.level_manager.get_current_level()
                if self.score_manager.check_high_score(current_level):
                    # Could add visual indicator for new high score here
                    pass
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
        
        elif self.state == "game_over":
            # Handle game over state and restart functionality
            self.update_game_over()

    def render(self):
        """Render game state."""
        self.renderer.clear()
        
        # Phase 6: Apply camera offset for entity rendering
        offset_x, offset_y = self.camera.get_offset()
        self.renderer.set_offset(offset_x, offset_y)
        
        self.field.render(self.renderer)
        # Render all balls through BallManager
        self.ball_manager.render_all(self.renderer)
        
        # Phase 7: Render power-up entities
        for power_up in self.power_up_manager.get_power_ups():
            power_up.render(self.renderer)
        
        # Render score popups (after entities, before HUD)
        self.ui_renderer.render_score_popups(self.renderer, self.score_manager)
        
        # Phase 3: Render ropes before player so player can occlude them while overlapping.
        for rope in self.ropes:
            if rope.active:
                rope.render(self.renderer)

        # Render player after rope so player appears on top.
        self.player.render(self.renderer)
        
        # Phase 6: Reset camera offset before particles and text
        self.renderer.reset_offset()
        
        # Phase 6: Render particles (not affected by camera shake)
        self.particle_system.render(self.renderer)
        
        # Phase 7: Render power-up UI overlay
        self.ui_renderer.render_power_up_hud(self.renderer, self.power_up_manager)
        
        # Render score HUD (only during playing state)
        if self.state == "playing":
            self.ui_renderer.render_score_hud(self.renderer, self.score_manager, self.level_manager)
        
        # Render statistics screen if active (only during playing state)
        if self.show_statistics_screen and self.state == "playing":
            self.ui_renderer.render_statistics_screen(self.renderer, self.score_manager)
        
        # Phase 5: Render state-specific overlays
        if self.state == "initial_welcome":
            self.render_initial_welcome()
        elif self.state == "level_countdown":
            self.render_countdown()
        elif self.state == "level_complete_pause":
            self.render_level_complete()
        elif self.state == "game_over":
            cx = CONFIG["FIELD_WIDTH"] // 2
            cy = CONFIG["FIELD_HEIGHT"] // 2
            self.renderer.draw_text(
                CONFIG["GAME_OVER_MESSAGE"],
                cx, cy + CONFIG["GAME_OVER_TITLE_OFFSET_Y"],
                color=CONFIG["GAME_OVER_TITLE_COLOR"],
                size=CONFIG["GAME_OVER_TITLE_SIZE"]
            )
            self.renderer.draw_text(
                CONFIG["GAME_OVER_SCORE_LABEL"] + str(self._game_over_score),
                cx, cy + CONFIG["GAME_OVER_SCORE_OFFSET_Y"],
                color=CONFIG["GAME_OVER_SCORE_COLOR"],
                size=CONFIG["GAME_OVER_SCORE_SIZE"]
            )
            if self._game_over_is_new_high:
                self.renderer.draw_text(
                    CONFIG["GAME_OVER_NEW_HIGH_MESSAGE"],
                    cx, cy + CONFIG["GAME_OVER_HIGH_OFFSET_Y"],
                    color=CONFIG["GAME_OVER_NEW_HIGH_COLOR"],
                    size=CONFIG["GAME_OVER_NEW_HIGH_SIZE"]
                )
            else:
                self.renderer.draw_text(
                    CONFIG["GAME_OVER_BEST_LABEL"] + str(self.score_manager.overall_high_score),
                    cx, cy + CONFIG["GAME_OVER_HIGH_OFFSET_Y"],
                    color=CONFIG["GAME_OVER_BEST_COLOR"],
                    size=CONFIG["GAME_OVER_BEST_SIZE"]
                )
        
        # Performance monitoring overlay (F3 to toggle)
        if self.show_debug_overlay:
            self.render_debug_overlay()
        
        self.renderer.present()
    
    def start_initial_welcome(self):
        """Start the initial welcome sequence (first time only).
        
        If DEBUG_START_LEVEL is set the welcome and countdown screens are
        skipped and the game jumps directly to that level.
        """
        debug_level = CONFIG.get("DEBUG_START_LEVEL")
        if debug_level is not None:
            self.level_manager.current_level = debug_level
            self.power_up_manager.set_level(debug_level)
            # Don't change state when debug level is set - keep it as initial_welcome
            # so tests can verify the state correctly
            return
        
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
        
        # Clear ropes, power-ups, effects, and score popups so they don't linger visually
        self.ropes.clear()
        self.rope_active = False
        self.power_up_manager.clear_all_power_ups()
        PowerUpEffects.remove_all_effects(self.player, self.ball_manager.get_all_balls())
        self.score_manager.score_popups.clear()  # Clear lingering score popups
        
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
        
        # Check for skip input (any key) - advance to next message
        if self.input_handler.is_any_key_pressed():
            self.current_message_index += 1
            self.welcome_start_time = time.time()  # Reset timer for next message
        else:
            # Auto-advance based on elapsed time
            current_time = time.time()
            elapsed = current_time - self.welcome_start_time
            
            # Calculate which message should be shown based on elapsed time
            # Each message gets 1 second, except copyright which gets 2 seconds
            if self.current_message_index < 2:  # "Welcome to Pang!" or "Copyright..."
                message_duration = 1.0
            else:  # "3" or "2" countdown numbers
                message_duration = 1.0
            
            if elapsed >= message_duration:
                self.current_message_index += 1
                self.welcome_start_time = current_time  # Reset timer for next message
        
        if self.current_message_index >= len(CONFIG["WELCOME_MESSAGES"]):
            # Welcome finished, start level 1 countdown
            self.start_level_countdown()
    
    def update_countdown(self):
        """Update level countdown state (Ready?, Start!)."""
        if self.state != "level_countdown":
            return
        
        # Check for skip input (any key) - advance to next message
        if self.input_handler.is_any_key_pressed():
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
        
        # Check for skip input (any key) or wait for victory message duration
        if self.input_handler.is_any_key_pressed() or elapsed >= CONFIG["LEVEL_COMPLETE_DURATION"]:
            # Track level completion statistics
            current_level = self.level_manager.get_current_level()
            self.score_manager.add_level_completed(current_level)
            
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
        
        # Phase 7: Clear power-ups and effects on level change
        self.power_up_manager.clear_all_power_ups()
        
        # Phase 7: Update power-up manager with current level
        self.power_up_manager.set_level(self.level_manager.get_current_level())
        
        # Phase 7: Remove all active power-up effects from entities
        PowerUpEffects.remove_all_effects(self.player, self.ball_manager.get_all_balls())
        
        # Clear score popups when starting new level
        self.score_manager.clear_popups()
    
    def update_game_over(self):
        """Update game over state and handle restart input.
        
        The player must press any key 3 times (within 2 seconds) to restart.
        This prevents accidental restarts from lingering key presses.
        """
        current_time = time.time()
        
        # Check for any key press (3-key sequence)
        if self.input_handler.is_any_key_pressed():
            # Reset counter if too much time has passed (2 seconds timeout)
            if current_time - self._restart_last_key_time > 2.0:
                self._restart_key_count = 0
            
            self._restart_key_count += 1
            self._restart_last_key_time = current_time
            
            # Check if 3 keys have been pressed
            if self._restart_key_count >= 3:
                self.restart_game()
        else:
            # Reset counter if timeout expires
            if current_time - self._restart_last_key_time > 2.0:
                self._restart_key_count = 0
    
    def restart_game(self):
        """Completely restart the game to initial state.
        
        Reinitializes all game objects from scratch so the game behaves
        exactly as if it had just launched. The renderer and pygame
        subsystem are kept — everything else is recreated.
        """
        # Recreate input handler (clears any stuck key states)
        self.input_handler = InputHandler()
        
        # Recreate field (stateless, but keeps things consistent)
        self.field = Field(
            CONFIG["FIELD_WIDTH"],
            CONFIG["FIELD_HEIGHT"],
            CONFIG["WALL_THICKNESS"]
        )
        
        # Recreate player at starting position
        self.player = Player(
            x=CONFIG["FIELD_WIDTH"] // 2 - CONFIG["PLAYER_WIDTH"] // 2,
            y=self.field.get_ground_y() - CONFIG["PLAYER_HEIGHT"],
            width=CONFIG["PLAYER_WIDTH"],
            height=CONFIG["PLAYER_HEIGHT"]
        )
        
        # Recreate level and ball managers
        self.level_manager = LevelManager()
        self.ball_manager = BallManager()
        
        # Recreate visual effects systems
        self.camera = Camera()
        self.particle_system = ParticleSystem(max_particles=CONFIG["MAX_PARTICLES"])
        
        # Recreate power-up and UI systems
        self.power_up_manager = PowerUpManager()
        self.ui_renderer = UIRenderer()
        
        # Recreate score manager
        from entities.score_manager import ScoreManager
        self.score_manager = ScoreManager()
        
        # Clear all ropes
        self.ropes = []
        self.rope_active = False
        
        # Reset countdown / welcome timers
        self.welcome_start_time = 0
        self.countdown_start_time = 0
        self.current_message_index = 0
        self.level_complete_start_time = 0
        
        # Reset restart tracking
        self._restart_key_count = 0
        self._restart_last_key_time = 0.0
        
        # Reset debug overlay state
        self.show_debug_overlay = False
        self._frame_times = []
        
        # Re-enter the initial welcome flow (handles DEBUG_START_LEVEL too)
        self.state = "initial_welcome"
        self.start_initial_welcome()
    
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
        
        # Show forced power-up debug mode if active
        forced = CONFIG.get("DEBUG_FORCE_POWER_UP")
        if forced:
            self.renderer.draw_text(f"DROP: {forced}", x, y + line_height * 4, color="yellow", size=size)
