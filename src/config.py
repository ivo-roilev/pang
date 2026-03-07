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
    "GAME_OVER_SCORE_LABEL": "Score: ",
    "GAME_OVER_NEW_HIGH_MESSAGE": "NEW HIGH SCORE!",
    "GAME_OVER_BEST_LABEL": "Best: ",
    "LEVEL_COMPLETE_MESSAGE": "LEVEL COMPLETE!",
    "GAME_TITLE": "Pang - Phase 5",

    # Game Over Screen Layout
    "GAME_OVER_TITLE_OFFSET_Y": -60,   # pixels from center for GAME OVER title
    "GAME_OVER_SCORE_OFFSET_Y": 0,     # pixels from center for score line
    "GAME_OVER_HIGH_OFFSET_Y": 50,     # pixels from center for high score line
    # Game Over Screen Font Sizes
    "GAME_OVER_TITLE_SIZE": 48,
    "GAME_OVER_SCORE_SIZE": 32,
    "GAME_OVER_NEW_HIGH_SIZE": 28,
    "GAME_OVER_BEST_SIZE": 24,

    # Game Over Screen Colors
    "GAME_OVER_TITLE_COLOR": "red",
    "GAME_OVER_SCORE_COLOR": "white",
    "GAME_OVER_NEW_HIGH_COLOR": (255, 215, 0),   # gold
    "GAME_OVER_BEST_COLOR": (180, 180, 180),      # light grey
    
    # Phase 3 - Rope Mechanics
    "ROPE_SPEED": 800,  # pixels/s (upward velocity)
    "ROPE_COLOR": "yellow",  # rope appearance color
    
    # Phase 6 - Ball Color Gradient
    "BALL_COLORS": [
        (255, 180, 180),  # Light pink (size level 1)
        (255, 100, 100),  # Salmon (size level 2)
        (255, 50, 50),    # Bright red (size level 3)
        (200, 0, 0),      # Deep red (size level 4)
        (140, 0, 0),      # Dark crimson (size level 5+)
    ],
    
    # Phase 6 - Camera Shake
    "SHAKE_INTENSITY": 6,    # Maximum displacement in pixels
    "SHAKE_DURATION": 0.3,  # Shake duration in seconds
    
    # Phase 6 - Particle System
    "POP_PARTICLE_COUNT": 20, # More particles for stronger burst effect
    "POP_PARTICLE_SPEED_MIN": 100,
    "POP_PARTICLE_SPEED_MAX": 300,
    "POP_PARTICLE_LIFETIME": 0.3, # Shorter lifetime for quick flash
    "POP_PARTICLE_RADIUS": 3, # Slightly larger for visibility in burst
    "POP_PARTICLE_GRAVITY": 400, # Stronger gravity for defined arc
    "MAX_PARTICLES": 1000, # Increased cap for more impressive effects
    
    # Phase 6 - Confetti System (now more like fireworks)
    "CONFETTI_RATE": 60,  # Lower rate for individual bursts rather than continuous stream
    "CONFETTI_COLORS": [
        (255, 0, 0),     # Red
        (255, 165, 0),   # Orange
        (255, 255, 0),   # Yellow
        (0, 255, 0),     # Green
        (0, 0, 255),     # Blue
        (75, 0, 130),    # Indigo
        (128, 0, 128)    # Violet
    ],  # Brighter, more firework-like colors
    "CONFETTI_SPEED_MIN": 100,   # Faster initial speed for explosive look
    "CONFETTI_SPEED_MAX": 250,   # Even faster maximum for quick burst
    "CONFETTI_WOBBLE": 120,      # More wobble for chaotic, explosive spread
    "CONFETTI_LIFETIME": 1.5,   # Much shorter lifetime for quick disappearance
    "CONFETTI_RADIUS": 3,       # Smaller particles for firework-like sparkle
    "CONFETTI_GRAVITY": 150,     # Stronger gravity to bring them down faster
    
    # Phase 7 / power-up-drop-rework - Power-Up System
    # spawn_weight is an ABSOLUTE per-ball probability (0.0–1.0), not a relative weight.
    # Each unlocked type is rolled independently on every ball destruction (splitting balls only).
    # Density grows naturally as more types unlock at each odd level starting at 3.
    "POWER_UP_TYPES": {
        "BONUS_SCORE": {
            "unlock_level": 3,         # First drop — gentle introduction
            "duration": None,          # Instant effect
            "spawn_weight": 0.15,      # 15% per pop once unlocked
            "color": (255, 215, 0),    # Gold
            "shape": "star"
        },
        "ANCHOR_ROPE": {
            "unlock_level": 5,         # Second unlock
            "duration": None,          # Permanent until replaced
            "spawn_weight": 0.66,      # 66% — dominant rope drop at this range
            "color": (128, 128, 128),  # Gray
            "shape": "anchor"
        },
        "SLOW_TIME": {
            "unlock_level": 7,
            "duration": 10.0,
            "spawn_weight": 0.25,
            "color": (100, 200, 255),  # Light blue
            "shape": "clock"
        },
        "MULTI_ROPE": {
            "unlock_level": 9,
            "duration": None,          # Permanent until replaced
            "spawn_weight": 0.66,      # 66% — dominant rope drop at this range
            "color": (255, 200, 0),    # Orange
            "shape": "star"
        },
        "SPEED_BOOST": {
            "unlock_level": 11,
            "duration": 5.0,
            "spawn_weight": 0.20,
            "color": (0, 255, 255),    # Cyan
            "shape": "circle"
        },
        "FREEZE": {
            "unlock_level": 13,
            "duration": 3.0,
            "spawn_weight": 0.40,
            "color": (200, 255, 255),  # Light cyan
            "shape": "snowflake"
        },
        "SHIELD": {
            "unlock_level": 15,
            "duration": 5.0,
            "spawn_weight": 0.50,
            "color": (255, 255, 0),    # Yellow
            "shape": "shield"
        },
    },
    "POWER_UP_LIFETIME": 5.0,      # seconds before auto-despawn
    "POWER_UP_SIZE": 20,             # 20x20px collectible icons
    "POWER_UP_GRAVITY": 200,         # pixels/s² fall acceleration
    "POWER_UP_BOB_AMPLITUDE": 3,     # pixels of sinusoidal oscillation
    "POWER_UP_BOB_FREQUENCY": 2.0,   # oscillations per second
    "POWER_UP_SPAWN_OFFSET": 10,     # ±px random horizontal offset from ball position
    "POWER_UP_EXPIRY_WARNING": 1.5,  # seconds before expiration to start flicker
    "SHIELD_FLASH_COUNT": 3,          # flashes after shield is consumed by a ball hit
    "SHIELD_FLASH_DURATION": 0.9,     # total flash grace-period duration (3 × 0.3 s)
    "FREEZE_FLASH_COUNT": 3,          # flashes on frozen balls before freeze expires
    "FREEZE_FLASH_DURATION": 0.9,     # seconds before freeze ends to start flashing

    # Debug: Force a specific power-up to drop on every ball pop.
    # Set to a power-up type name (e.g. "MULTI_ROPE", "ANCHOR_ROPE") for 100% forced drops,
    # or None for normal spawn-chance / weighted-random behavior.
    # Valid values: None, "MULTI_ROPE", "SPEED_BOOST", "SHIELD", "ANCHOR_ROPE", "SLOW_TIME", "FREEZE"
    # Debug: Force a specific power-up to drop on every ball pop.
    # Set to a power-up type name (e.g. "MULTI_ROPE", "ANCHOR_ROPE") for 100% forced drops,
    # or None for normal spawn-chance / weighted-random behavior.
    # "DEBUG_FORCE_POWER_UP": "ANCHOR_ROPE",  # Force "MULTI_ROPE" to drop on every ball pop for testing; set to None for normal behavior

    # Debug: Start the game directly at this level number, skipping the welcome screen.
    # Set to None for normal startup at level 1.
    "DEBUG_START_LEVEL": 5,
    
    # Scoring System Configuration
    "BALL_BASE_SCORES": {
        1: 10,   # smallest balls
        2: 20,
        3: 40,
        4: 80,
        5: 160,  # largest balls
    },
    "BONUS_POWER_UP_SCORE": 1000,  # Collecting BONUS_SCORE is worth a full level-clear
    "LEVEL_COMPLETION_BONUS": 1000,
    "COMBO_WINDOW": 2.0,  # seconds for combo timing
    "MAX_COMBO_MULTIPLIER": 10,
    "SCORE_POPUP_LIFETIME": 2.0,  # seconds
    "SCORE_POPUP_VELOCITY": -50,  # initial upward velocity
    "SCORE_POPUP_COLOR": (255, 255, 255),  # white
    "COMBO_POPUP_COLOR": (255, 215, 0),  # gold
    "HIGH_SCORE_COLOR": (255, 0, 255),  # magenta
}
