"""
Ball Manager - Manages multiple balls in the game.

Handles ball lifecycle, splitting, and win condition detection.
"""

from entities.ball import Ball
from config import CONFIG


class BallManager:
    """
    Manages multiple balls simultaneously.
    
    Tracks all active balls, handles splitting, and provides
    ball count for win condition detection.
    """
    
    def __init__(self):
        """Initialize the ball manager."""
        self.balls = []
    
    def add_ball(self, ball):
        """
        Add a ball to the manager.
        
        Args:
            ball: Ball instance to add
        """
        self.balls.append(ball)
    
    def create_ball(self, x, y, size_level, x_direction=1):
        """
        Create a ball of a specific size level.
        
        Args:
            x: Initial X position (pixels)
            y: Initial Y position (pixels)
            size_level: Integer size level (1, 2, 3, etc.)
            x_direction: Horizontal direction (+1 right, -1 left)
            
        Returns:
            Ball: Created ball instance
        """
        ball = Ball(x, y, size_level, x_direction)
        self.add_ball(ball)
        return ball
    
    def remove_ball(self, ball):
        """
        Remove a ball from the manager.
        
        Args:
            ball: Ball instance to remove
        """
        if ball in self.balls:
            self.balls.remove(ball)
    
    def split_ball(self, ball):
        """
        Split a ball into smaller balls.
        
        Args:
            ball: Ball instance to split
            
        Returns:
            list[Ball]: New balls created from split, or empty if ball cannot split
        """
        # Remove the original ball
        self.remove_ball(ball)
        
        # Get new balls from split
        new_balls = ball.split()
        
        # Add new balls to manager
        for new_ball in new_balls:
            self.add_ball(new_ball)
        
        return new_balls
    
    def update_all(self, delta_time):
        """
        Update all balls in the manager.
        
        Args:
            delta_time: Time elapsed since last frame (seconds)
        """
        for ball in self.balls:
            ball.update(delta_time)
    
    def render_all(self, renderer):
        """
        Render all balls in the manager.
        
        Args:
            renderer: Renderer instance to draw with
        """
        for ball in self.balls:
            ball.render(renderer)
    
    def get_ball_count(self):
        """
        Get the number of active balls.
        
        Returns:
            int: Number of balls currently managed
        """
        return len(self.balls)
    
    def check_win_condition(self):
        """
        Check if win condition is met (no balls remaining).
        
        Returns:
            bool: True if all balls are eliminated, False otherwise
        """
        return self.get_ball_count() == 0
    
    def clear_all(self):
        """Remove all balls from the manager."""
        self.balls.clear()
    
    def get_all_balls(self):
        """
        Get all balls for collision detection.
        
        Returns:
            list[Ball]: All active balls
        """
        return self.balls.copy()
