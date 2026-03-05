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
