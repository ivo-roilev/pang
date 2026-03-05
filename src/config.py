"""
Configuration constants for Pang game.
"""

# Color definitions (RGB tuples)
COLORS = {
    "white": (255, 255, 255),
    "black": (0, 0, 0),
    "gray": (128, 128, 128),
    "dark_gray": (64, 64, 64),
    "blue": (0, 0, 255),
    "green": (0, 255, 0),
    "red": (255, 0, 0),
    "yellow": (255, 255, 0),
    "cyan": (0, 255, 255),
    "magenta": (255, 0, 255),
}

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
    "MIN_BALL_RADIUS": 5,  # pixels - balls at or below this size disappear instead of splitting
    "BALL_SPEED_X": 100,  # horizontal speed (pixels/s)
    "BALL_SPEED_Y": -150,  # initial vertical speed (upward kick on spawn)
    "BOUNCE_DAMPING": 0.95,  # energy retention after bounce (0.0-1.0)
    
    # Phase 5 - Multi-tier Ball Size System
    # Size progression: 5->10->20->40->80->160 etc (starting from MIN_BALL_RADIUS)
    
    # Phase 5 - Countdown System
    "WELCOME_MESSAGES": ["Welcome to Pang!", "Copyright (C) 2026 Ivo Roylev", "3", "2"],
    "LEVEL_COUNTDOWN_MESSAGES": ["Ready?", "Start!"],
    "WELCOME_DURATION": 4,  # 4 seconds for initial welcome
    "LEVEL_COUNTDOWN_DURATION": 2,  # 2 seconds for level start countdown
    "LEVEL_COMPLETE_DURATION": 2,  # 2 seconds for victory message
    
    # Game Messages
    "GAME_OVER_MESSAGE": "GAME OVER",
    "LEVEL_COMPLETE_MESSAGE": "LEVEL COMPLETE!",
    "GAME_TITLE": "Pang - Phase 5",
    
    # Phase 3 - Rope Mechanics
    "ROPE_SPEED": 800,  # pixels/s (upward velocity)
    "ROPE_COLOR": "yellow",  # rope appearance color
}
