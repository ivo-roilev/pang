"""
Game class - Main orchestration for the game loop.
"""

import pygame
from rendering.pygame_renderer import PygameRenderer
from input.input_handler import InputHandler
from entities.field import Field
from entities.player import Player
from entities.ball import Ball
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
        self.last_time = 0
        self.running = True

    def init(self):
        """Initialize game systems."""
        pygame.init()
        
        self.renderer = PygameRenderer(
            CONFIG["FIELD_WIDTH"],
            CONFIG["FIELD_HEIGHT"],
            "Pang - Phase 2"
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
        self.input_handler.update()
        self.player.update(delta_time, self.input_handler)
        Collision.check_player_boundaries(self.player, self.field)
        self.ball.update(delta_time)
        Collision.apply_gravity(self.ball, delta_time)
        Collision.check_ball_boundaries(self.ball, self.field)

    def render(self):
        """Render game state."""
        self.renderer.clear()
        self.field.render(self.renderer)
        self.ball.render(self.renderer)
        self.player.render(self.renderer)
        self.renderer.present()
