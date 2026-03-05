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
        self.ball = None
        self.rope = None  # Phase 3: Rope entity
        self.state = "playing"  # "playing" or "game_over"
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
        
        self.ball = Ball(
            x=CONFIG["FIELD_WIDTH"] // 2,
            y=CONFIG["FIELD_HEIGHT"] // 3,
            radius=CONFIG["BALL_RADIUS"]
        )
        
        # Phase 3: Initialize rope at ground level with initial extent = player height
        # Rope is anchored at ground; initial length equals player height (from ground to player head)
        self.rope = Rope(
            x=self.player.position["x"] + CONFIG["PLAYER_WIDTH"] // 2,
            ground_y=self.field.get_ground_y(),
            initial_extent=CONFIG["PLAYER_HEIGHT"]
        )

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
            self.player.update(delta_time, self.input_handler)
            Collision.check_player_boundaries(self.player, self.field)
            
            # Phase 3: Update rope (before collision checks)
            if self.rope is not None:
                self.rope.update(delta_time)

                # Remove rope immediately after it reaches the ceiling.
                if Collision.check_rope_ceiling(self.rope, self.field):
                    self.rope.deactivate()
                    self.rope = None
            
            # Update ball physics
            self.ball.update(delta_time)
            Collision.apply_gravity(self.ball, delta_time)
            Collision.check_ball_boundaries(self.ball, self.field)
            
            # Check for player-ball collision (game over condition)
            if Collision.check_player_ball_collision(self.player, self.ball):
                self.state = "game_over"

    def render(self):
        """Render game state."""
        self.renderer.clear()
        self.field.render(self.renderer)
        self.ball.render(self.renderer)
        self.player.render(self.renderer)
        
        # Phase 3: Render rope (on top of ball and player)
        if self.rope is not None:
            self.rope.render(self.renderer)
        
        # Show game over message if in game over state
        if self.state == "game_over":
            self.renderer.draw_text(
                "GAME OVER",
                CONFIG["FIELD_WIDTH"] // 2,
                CONFIG["FIELD_HEIGHT"] // 2,
                color="red",
                size=48
            )
        
        self.renderer.present()
