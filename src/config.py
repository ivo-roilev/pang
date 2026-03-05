"""
Configuration constants for Pang game.
"""

CONFIG = {
    "FIELD_WIDTH": 800,
    "FIELD_HEIGHT": 600,
    "WALL_THICKNESS": 10,
    "PLAYER_WIDTH": 40,
    "PLAYER_HEIGHT": 60,
    "PLAYER_SPEED": 300,  # units per second
    "TARGET_FPS": 60,  # frames per second
    
    # Physics - Gravity & Ball
    "GRAVITY": 400,  # pixels/s² (acceleration downward)
    "BALL_RADIUS": 15,  # pixels
    "BALL_SPEED_X": 200,  # initial horizontal speed (pixels/s)
    "BALL_SPEED_Y": 0,  # initial vertical speed (starts at rest)
    "BOUNCE_DAMPING": 0.95,  # energy retention after bounce (0.0-1.0)
    
    # Phase 4 - Ball Splitting
    "MIN_BALL_RADIUS": 5,  # pixels - minimum size before balls disappear instead of splitting
    "SPLIT_UPWARD_VELOCITY": -150,  # pixels/s - upward velocity for new balls (prevents ceiling hits)
    "SPLIT_HORIZONTAL_VELOCITY": 100,  # pixels/s - horizontal velocity for new balls
    
    # Phase 3 - Rope Mechanics
    "ROPE_SPEED": 800,  # pixels/s (upward velocity)
    "ROPE_COLOR": "yellow",  # rope appearance color
}
