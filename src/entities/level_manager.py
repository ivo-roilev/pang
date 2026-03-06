"""
Level Manager - Manages level progression and configuration.

Handles level generation, progression tracking, and level transitions.
"""

import random
from config import CONFIG
from entities.ball import Ball


class LevelManager:
    """
    Manages level progression and ball configuration generation.
    
    Tracks current level, generates appropriate ball configurations,
    and handles level transitions.
    """
    
    def __init__(self):
        """Initialize the level manager."""
        self.current_level = 1
        self.ball_configurations = []
    
    def get_current_level(self):
        """
        Get the current level number.
        
        Returns:
            int: Current level (1-based)
        """
        return self.current_level
    
    def advance_level(self):
        """
        Advance to the next level.
        
        Returns:
            int: New level number
        """
        self.current_level += 1
        return self.current_level
    
    def generate_level_configuration(self, level=None):
        """
        Generate ball configuration for a specific level.
        
        Args:
            level: Level number (optional, defaults to current level)
            
        Returns:
            list[dict]: List of ball configurations with position, size, direction
        """
        if level is None:
            level = self.current_level
        
        # Skip levels 0-1 (Small balls) and start mathematical progression from level 2
        return self._generate_mathematical_level(level + 1)
    
    def _generate_mathematical_level(self, level, x_direction=1):
        """
        Generate level using mathematical progression based on powers of 2.
        
        Args:
            level: Level number
            x_direction: Direction for the current ball being generated (-1 for left, 1 for right)
            
        Returns:
            list[dict]: List of ball configurations
        """
        configurations = []
        
        # Find the largest power of 2 that fits in this level range
        # This creates a natural progression of difficulty
        ball_size = 0
        while 2 ** (ball_size + 1) <= level:
            ball_size += 1
        
        # Randomize starting position based on direction:
        # Height: between 1/2 and 3/4 of the field (not too high for upward trajectory,
        # not too low to give the player room to move underneath)
        y = random.uniform(
            CONFIG["FIELD_HEIGHT"] * 0.5,
            CONFIG["FIELD_HEIGHT"] * 0.75
        )
        
        # Horizontal position depends on direction:
        # Left-moving balls start in the right half (between 1/2 and 3/4)
        # Right-moving balls start in the left half (between 1/4 and 1/2)
        if x_direction < 0:  # Moving left, start on right side
            x = random.uniform(
                CONFIG["FIELD_WIDTH"] * 0.5,
                CONFIG["FIELD_WIDTH"] * 0.75
            )
        else:  # Moving right, start on left side
            x = random.uniform(
                CONFIG["FIELD_WIDTH"] * 0.25,
                CONFIG["FIELD_WIDTH"] * 0.5
            )
        
        # Add the main ball
        configurations.append({
            "size_level": ball_size + 1, # 0-indexed to 1-indexed
            "x": x,
            "y": y,
            "x_direction": x_direction
        })

        # Add smaller balls, recursively. Change direction for the next one
        remaining_size = level - (2 ** ball_size)
        if remaining_size > 0:
            configurations.extend(self._generate_mathematical_level(remaining_size, -x_direction))
        
        return configurations
    
    def create_balls_for_level(self, level=None, ball_manager=None):
        """
        Create balls for a level and add them to the ball manager.
        
        Args:
            level: Level number (optional, defaults to current level)
            ball_manager: BallManager instance to add balls to
            
        Returns:
            list[Ball]: Created balls
        """
        if level is None:
            level = self.current_level
        
        configurations = self.generate_level_configuration(level)
        balls = []
        
        for config in configurations:
            ball = Ball(
                config["x"],
                config["y"],
                config["size_level"],
                config["x_direction"]
            )
            balls.append(ball)
            
            if ball_manager:
                ball_manager.add_ball(ball)
        
        return balls
    
    def reset(self):
        """Reset level manager to initial state."""
        self.current_level = 1
        self.ball_configurations = []
