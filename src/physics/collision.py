"""
Collision detection and response.

Handles all collision detection and resolution for game entities,
ensuring proper physical interactions (e.g., player can't exit field).
"""


class Collision:
    """Handles collision detection and resolution for game entities."""
    
    @staticmethod
    def check_player_boundaries(player, field):
        """
        Keep player within field boundaries.
        
        Prevents player from moving past walls by clamping position
        and resetting velocity when a collision is detected.
        
        Args:
            player: Player instance with position, dimensions, and velocity
            field: Field instance with boundary getter methods
        """
        left_bound = field.get_left_boundary()
        right_bound = field.get_right_boundary()
        
        # Check left boundary collision
        if player.position["x"] < left_bound:
            # Clamp position to boundary (no overlap)
            player.position["x"] = left_bound
            # Reset velocity so player doesn't continue pushing against wall
            player.velocity["x"] = 0
        
        # Check right boundary collision
        # Player's right edge = position + width
        player_right = player.position["x"] + player.dimensions["width"]
        if player_right > right_bound:
            # Clamp position so right edge aligns with boundary
            player.position["x"] = right_bound - player.dimensions["width"]
            # Reset velocity so player doesn't continue pushing against wall
            player.velocity["x"] = 0
    
    @staticmethod
    def apply_gravity(ball, delta_time):
        """
        Apply gravity physics to the ball.
        
        Increases downward velocity based on gravitational acceleration
        and delta time. This simulates falling motion.
        
        Args:
            ball: Ball instance with velocity
            delta_time: Time elapsed since last frame (in seconds)
        """
        from config import CONFIG
        # v = v + gt (basic kinematics: velocity increases linearly with gravity)
        ball.velocity["y"] += CONFIG["GRAVITY"] * delta_time
    
    @staticmethod
    def check_ball_boundaries(ball, field):
        """
        Handle ball collisions with field boundaries.
        
        Bounces ball off walls, ceiling boundary (without bounce), and ground.
        Applies damping to simulate energy loss on collisions.
        
        Args:
            ball: Ball instance with position, velocity, and radius
            field: Field instance with boundary getter methods
        """
        from config import CONFIG
        ball_bounds = ball.get_bounds()
        left_bound = field.get_left_boundary()
        right_bound = field.get_right_boundary()
        ceiling = field.get_ceiling_y()
        ground = field.get_ground_y()
        
        # Left wall collision - bounce back
        if ball_bounds["left"] < left_bound:
            ball.velocity["x"] = abs(ball.velocity["x"]) * CONFIG["BOUNCE_DAMPING"]
            ball.position["x"] = left_bound + ball.radius
        
        # Right wall collision - bounce back
        if ball_bounds["right"] > right_bound:
            ball.velocity["x"] = -abs(ball.velocity["x"]) * CONFIG["BOUNCE_DAMPING"]
            ball.position["x"] = right_bound - ball.radius
        
        # Ceiling boundary - clamp without bounce (gravity prevents reaching it)
        if ball_bounds["top"] < ceiling:
            ball.position["y"] = ceiling + ball.radius
            # Ball never reaches ceiling; gravity will pull it down
        
        # Ground collision - bounce upward
        if ball_bounds["bottom"] > ground:
            ball.velocity["y"] = -abs(ball.velocity["y"]) * CONFIG["BOUNCE_DAMPING"]
            ball.position["y"] = ground - ball.radius
    
    @staticmethod
    def check_player_ball_collision(player, ball):
        """
        Detect collision between player and ball.
        
        Uses AABB (Axis-Aligned Bounding Box) collision detection
        to check if player rectangle overlaps with ball circle's bounds.
        
        Args:
            player: Player instance with position and dimensions
            ball: Ball instance with position and radius
        
        Returns:
            bool: True if collision detected, False otherwise
        """
        player_bounds = {
            "left": player.position["x"],
            "right": player.position["x"] + player.dimensions["width"],
            "top": player.position["y"],
            "bottom": player.position["y"] + player.dimensions["height"]
        }
        
        ball_bounds = ball.get_bounds()
        
        # AABB collision: no overlap if separated on any axis
        # If player is completely to the right of ball
        if player_bounds["left"] > ball_bounds["right"]:
            return False
        # If player is completely to the left of ball
        if player_bounds["right"] < ball_bounds["left"]:
            return False
        # If player is completely below ball
        if player_bounds["top"] > ball_bounds["bottom"]:
            return False
        # If player is completely above ball
        if player_bounds["bottom"] < ball_bounds["top"]:
            return False
        
        # No separation on any axis = collision detected
        return True
