# Pang Game

> **What is this?** See [docs/ABOUT.md](docs/ABOUT.md) for a quick game pitch.

## Where to Start

| I am a… | Start here |
|---------|-----------|
| **Player** | [docs/PLAYER_GUIDE.md](docs/PLAYER_GUIDE.md) — controls, objectives, power-ups |
| **Reviewer / Manager** | This file + [docs/GAME_DESIGN.md](docs/GAME_DESIGN.md) — what was built and why |
| **Developer** | [docs/DECISIONS.md](docs/DECISIONS.md) + `openspec/` — architecture and task history |

---

## Current Status

**Phase:** 7 of 7 (Power-Ups)  
**Status:** ✅ Complete

### Phase 1 Features (Completed)
- ✅ Static game field with boundaries (walls, ceiling, ground)
- ✅ Player character representation (blue rectangle)
- ✅ Keyboard controls (arrow keys or WASD)
- ✅ Left/right player movement
- ✅ Boundary collision detection (player cannot exit field)
- ✅ 60 FPS game loop with frame-independent movement

### Phase 2 Features (Completed)
- ✅ Ball physics hazard entity (red circle)
- ✅ Gravity effect (400 px/s² downward acceleration)
- ✅ Ball bouncing off walls with energy damping
- ✅ Ceiling boundary limit (ball never reaches ceiling - gravity pulls it down first)
- ✅ Ground collision with upward bounce
- ✅ Player-ball collision detection (circle-rectangle collision)
- ✅ Game over state machine (playing vs. game over)
- ✅ Game over visual feedback ("GAME OVER" text)
- ✅ Physics pauses when game ends (no input processing)
- ✅ **⚠️ WARNING:** Touching the red ball ends the game!

### Phase 3 Features (Completed)
- ✅ Rope shooting mechanism (spacebar to fire rope upward)
- ✅ Rope entity with constant upward velocity
- ✅ Rope-ceiling collision detection (rope disappears at ceiling)
- ✅ Rope-ball collision detection (both rope and ball disappear)
- ✅ One rope at a time state management
- ✅ Player can move while rope is active
- ✅ Rope rendering as line from ground anchor upward

### Phase 4 Features (Completed)
- ✅ Ball splitting mechanics (balls split into 2 smaller balls on rope collision)
- ✅ Size-based splitting logic (smallest balls disappear without splitting)
- ✅ Multiple ball management (BallManager handles all active balls)
- ✅ Win condition detection (level complete when all balls eliminated)
- ✅ Visual feedback ("LEVEL COMPLETE!" message)
- ✅ New ball velocity (same initial upward velocity, opposite horizontal directions)
- ✅ Gravity affects vertical velocity over time as expected

### Phase 5 Features (Completed)
- ✅ Progressive multi-level system (each level adds more / larger balls)
- ✅ Multi-tier ball size hierarchy (XS→S→M→L→XL; smallest disappear on hit)
- ✅ Level countdown with welcome screen ("Ready?" / "Start!" sequence)
- ✅ Level complete pause with celebration message
- ✅ Automatic level progression

### Phase 6 Features (Completed)
- ✅ Ball color gradient (light pink → dark crimson by size)
- ✅ Particle burst effects on ball destruction
- ✅ Camera shake on ball-player collision
- ✅ Countdown skip (press any key to advance messages instantly)
- ✅ Mouse cursor hidden over game window
- ✅ In-game restart from game over (press any key 3× within 2 seconds)

### Phase 7 Features (Completed)
- ✅ Six power-up types with progressive level unlocks (Multi-Rope, Speed Boost, Shield, Anchor Rope, Slow Time, Freeze)
- ✅ Power-ups drop from destroyed balls, fall with gravity, auto-despawn after 10 seconds
- ✅ **Stacking effects:** timed effects (Speed Boost, Shield, Slow Time, Freeze) can all be active simultaneously with independent timers
- ✅ Rope effects (Multi-Rope, Anchor Rope) are mutually exclusive — collecting one replaces the other
- ✅ Anchor Rope: every rope fired sticks to the ceiling as a barrier while active (permanent until replaced)
- ✅ Slow Time: balls at 25% speed for 10 seconds; Freeze: balls stopped for 3 seconds
- ✅ Stacked power-up HUD (one row per active effect, rope shown without timer bar)
- ✅ `DEBUG_FORCE_POWER_UP` config key to force a specific type on every ball pop

### Scoring System Features (Completed)
- ✅ Simple point-based scoring without combo multipliers
- ✅ Points for ball destruction (based on size: 10, 20, 40, 80, 160)
- ✅ Points for power-up collection (50 regular, 500 bonus score)
- ✅ Level completion bonus (1000 points)
- ✅ High score tracking (per level and overall best)
- ✅ Visual score popups with dynamic sizing and colors
- ✅ Statistics tracking (games played, balls destroyed, accuracy)
- ✅ Statistics screen (toggle with TAB key)

> See [GAME_DESIGN.md](docs/GAME_DESIGN.md) for full design rationale, phase breakdown, and architectural decisions.

---

> **For developers and contributors:** Installation, tests, configuration, and architecture are in the sections below.

## Requirements

- Python 3.9 or higher
- Pygame 2.x

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd pang
   ```

2. Install dependencies:
   ```bash
   pip install pygame
   ```

---

## Running the Game

### Start the game:
```bash
cd src
python main.py
```

The game window will open showing an 800x600 field with the player character and a falling ball.

### Controls:
- **Left Arrow** or **A** - Move player left
- **Right Arrow** or **D** - Move player right
- **Spacebar** - Shoot rope upward
- **F3** - Toggle debug overlay (shows FPS, ball count, active power-up state)
- **TAB** - Toggle statistics screen (shows gameplay metrics)
- **Close Window** or **Alt+F4** - Exit game

### Objective:
- Shoot ropes to split balls into smaller balls
- Small balls (≤5px radius) disappear when hit
- Eliminate all balls to complete the level
- Avoid touching any ball (game over)
- **If the ball touches the player, the game ends**

---

## Development

### Project Structure
```
pang/
├── src/
│   ├── entities/         # Game entities (Field, Player, Ball, Rope, PowerUp, BallManager, LevelManager, PowerUpManager, PowerUpEffects)
│   ├── input/            # Input handling (keyboard)
│   ├── physics/          # Collision detection and response
│   ├── rendering/        # Platform-agnostic rendering (Renderer, PygameRenderer, UIRenderer, Camera, ParticleSystem)
│   ├── config.py         # Game configuration (all tunable values, DEBUG_FORCE_POWER_UP)
│   ├── game.py           # Main game loop and state machine
│   └── main.py           # Entry point
├── tests/                # Unit tests
├── openspec/             # OpenSpec artifacts (specs, design, tasks)
└── README.md
```

### Running Tests
```bash
python -m unittest discover tests/
```

All tests should pass (280 tests across all phases).

### Configuration
Game parameters can be tuned in `src/config.py`:

**Display & Gameplay:**
- `FIELD_WIDTH`: Width of game field (default: 800)
- `FIELD_HEIGHT`: Height of game field (default: 600)
- `WALL_THICKNESS`: Thickness of boundaries (default: 10)
- `TARGET_FPS`: Target frame rate (default: 60)

**Player:**
- `PLAYER_WIDTH`: Player width (default: 40)
- `PLAYER_HEIGHT`: Player height (default: 60)
- `PLAYER_SPEED`: Movement speed in pixels per second (default: 300)

**Physics (Phase 2+):**
- `GRAVITY`: Gravitational acceleration (default: 400 px/s²)
- `BALL_RADIUS`: Ball size in pixels (default: 15)
- `BALL_SPEED_X`: Initial horizontal velocity (default: 200 px/s)
- `BALL_SPEED_Y`: Initial vertical velocity (default: 0 px/s - starts at rest, gravity takes over)
- `BOUNCE_DAMPING`: Energy retention on vertical bounce only (default: 0.95 - 5% energy loss per ground collision)

**Phase 4 - Ball Splitting:**
- `MIN_BALL_RADIUS`: Minimum ball size before disappearing (default: 5px)
- `SPLIT_UPWARD_VELOCITY`: Initial upward velocity for new balls (default: -150 px/s)
- `SPLIT_HORIZONTAL_VELOCITY`: Horizontal velocity for new balls (default: 100 px/s)

### Physics System

**Gravity Model:**
- Ball accelerates downward at 400 px/s²
- Velocity increases continuously: `v = v + gravity * deltaTime`
- Position updates from velocity ensuring smooth motion

**Collision Response:**
- **Left/Right Walls:** Ball reverses horizontal velocity (no damping - horizontal speed remains constant)
- **Ceiling:** Ball position is clamped (no bounce) - gravity pulls it down before reaching physical boundary
- **Ground:** Ball reverses vertical velocity and bounces upward with damping
- Only ground collisions apply 95% damping (0.95x of previous vertical speed)

**Collision Detection:**
- **Ball-to-walls:** AABB (Axis-Aligned Bounding Box) for boundary checks
- **Ball-to-player:** Circle-rectangle collision (finds closest point on rectangle to circle center)
- Ball renders as a true circle using `draw_circle()` for accurate visual representation
- Collision detection matches visual appearance - no false positives in corner gaps


Colors can be customized in `src/constants.py`.

---

## Architecture

### Platform-Agnostic Design
The game is designed to be portable across platforms:
- **Renderer Interface**: Abstract base class for rendering
- **PygameRenderer**: Current implementation (Phase 1)
- **Future**: CanvasRenderer (web), RustRenderer, etc.

Game logic never imports Pygame directly, ensuring clean separation.

### Entity-Based OOP
- Entities have `update(deltaTime)` and `render(renderer)` methods
- Field: Static boundaries
- Player: Movable character with position/velocity

### Frame-Independent Movement
Movement uses delta time to ensure consistent speed regardless of frame rate:
```python
position += velocity * delta_time
```

---

## Learning Objectives (Phase 1)

- [x] Basic game loop structure (init → update → render)
- [x] Platform-agnostic architecture (abstraction layers)
- [x] Delta time for frame-independent movement
- [x] Input polling vs event handling
- [x] Boundary collision detection and response
- [x] Separation of concerns (entities, physics, rendering, input)
- [x] Configuration management (no magic numbers)
- [x] Unit testing game logic

---

## Documentation

### Root Documents
- **[INITIAL_REQUEST.md](docs/INITIAL_REQUEST.md)** — Project rules and philosophy (all 10 rules)
- **[GAME_DESIGN.md](docs/GAME_DESIGN.md)** — Complete 7-phase game design and rationale
- **[DECISIONS.md](docs/DECISIONS.md)** — Architectural decisions with rationale and alternatives
- **[TECHNOLOGY_DECISION.md](docs/TECHNOLOGY_DECISION.md)** — Why Python + Pygame chosen

### Phase Archives (`openspec/changes/archive/`)
Each folder contains the full spec, design doc, and task list for that phase:
- `2026-03-05-phase-1-canvas-player/` — Phase 1: Core Canvas & Player
- `2026-03-05-phase-2-physics-hazards/` — Phase 2: Physics & Hazards
- `2026-03-05-phase-3-rope-mechanics/` — Phase 3: Rope Mechanics
- `2026-03-05-phase-4-ball-splitting/` — Phase 4: Ball Splitting & Win Condition
- `2026-03-05-phase-5-multi-level/` — Phase 5: Multi-level & Variants
- `2026-03-05-phase-6-polish-juice/` — Phase 6: Polish & Juice
- `2026-03-06-phase-7-powerups/` — Phase 7: Power-Ups

### Standalone Feature Specs (`openspec/specs/`)
Feature-level specifications extracted from phases for independent reuse:
`ball-size-hierarchy`, `ball-splitting`, `ball-visuals`, `camera-shake`, `canvas-player`,
`countdown-skip`, `countdown-transitions`, `level-management`, `particle-effects`, `physics-hazards`, `rope-mechanics`

### Active Changes (`openspec/changes/`)
- `scoring-system/` — Scoring system implementation (in-progress)

---

## Contributing

This is a learning project following strict development principles:
1. No external references (treat as new game)
2. Ask all questions (document decisions)
3. Document everything with rationale
4. Junior developer focus (verbose explanations, helpful comments)
5. One step at a time (no bulk implementation)
6. Update artifacts on every change
7. Follow OpenSpec methodology
8. Platform-agnostic design
9. Cascading git branches (main → phase-1 → phase-2 → ...)
10. Separate files by concern (not one class per file)

See **[docs/INITIAL_REQUEST.md](docs/INITIAL_REQUEST.md)** for complete rules.

---

## License

[To be determined]

---

**Last Updated:** March 5, 2026  
**Branch:** phase-5  
**Next:** Phase 5 Implementation (Multi-level & Variants)
