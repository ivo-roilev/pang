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
        Detect collision between player (rectangle) and ball (circle).
        
        Uses circle-rectangle collision detection by finding the closest
        point on the rectangle to the circle's center, then checking if
        the distance is less than the circle's radius.
        
        Args:
            player: Player instance with position and dimensions
            ball: Ball instance with position and radius
        
        Returns:
            bool: True if collision detected, False otherwise
        """
        # Player rectangle bounds
        player_left = player.position["x"]
        player_right = player.position["x"] + player.dimensions["width"]
        player_top = player.position["y"]
        player_bottom = player.position["y"] + player.dimensions["height"]
        
        # Ball circle center
        ball_x = ball.position["x"]
        ball_y = ball.position["y"]
        
        # Find the closest point on the rectangle to the circle's center
        # Clamp the circle's center to the rectangle's bounds
        closest_x = max(player_left, min(ball_x, player_right))
        closest_y = max(player_top, min(ball_y, player_bottom))
        
        # Calculate the distance between the circle's center and the closest point
        distance_x = ball_x - closest_x
        distance_y = ball_y - closest_y
        
        # If the distance is less than the circle's radius, there's a collision
        distance_squared = distance_x * distance_x + distance_y * distance_y
        return distance_squared < (ball.radius * ball.radius)

    @staticmethod
    def check_rope_ceiling(rope, field):
        """
        Detect and resolve rope-ceiling collision.

        Clamps rope head to ceiling (no penetration) and returns True when
        the rope has reached the ceiling boundary.

        Args:
            rope: Rope instance with anchor position and extent
            field: Field instance with ceiling boundary getter

        Returns:
            bool: True if rope reached the ceiling this frame, False otherwise
        """
        if rope is None or not rope.active:
            return False

        ceiling_y = field.get_ceiling_y()
        rope_head_y = rope.position["y"] - rope.extent

        # Rope head crossed ceiling: clamp extent so head sits exactly on ceiling.
        if rope_head_y <= ceiling_y:
            rope.extent = rope.position["y"] - ceiling_y
            return True

        return False
