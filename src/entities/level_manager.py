"""
Level Manager - Manages level progression and configuration.

Handles level generation, progression tracking, and level transitions.
"""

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
    
    def _generate_mathematical_level(self, level):
        """
        Generate level using mathematical progression based on powers of 2.
        
        Args:
            level: Level number
            
        Returns:
            list[dict]: List of ball configurations
        """
        configurations = []
        
        # Find the largest power of 2 that fits in this level range
        # This creates a natural progression of difficulty
        ball_size = 0
        while 2 ** (ball_size + 1) <= level:
            ball_size += 1

        # Ensure level-spawned balls always move horizontally.
        if ball_size % 2 == 1:
            x_direction = 1  # 1 means the ball starts moving to the right.
        else:
            x_direction = -1  # -1 means the ball starts moving to the left.
        
        # Add the main ball
        configurations.append({
            "size_level": ball_size + 1, # 0-indexed to 1-indexed
            "x": CONFIG["FIELD_WIDTH"] // 2,
            "y": CONFIG["FIELD_HEIGHT"] // 2,
            "x_direction": x_direction
        })

        # Add smaller balls, recursively
        remaining_size = level - (2 ** ball_size)
        if remaining_size > 0:
            configurations.extend(self._generate_mathematical_level(remaining_size))
        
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
