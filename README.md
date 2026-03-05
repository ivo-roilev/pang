# Pang Game - Phase 1: Core Canvas & Player

An incremental game development project following learning principles and spec-driven development.

## Current Status

**Phase:** 1 of 7 (Core Canvas & Player)  
**Status:** ✅ Complete

### Phase 1 Features
- ✅ Static game field with boundaries (walls, ceiling, ground)
- ✅ Player character representation (blue rectangle)
- ✅ Keyboard controls (arrow keys or WASD)
- ✅ Left/right player movement
- ✅ Boundary collision detection (player cannot exit field)
- ✅ 60 FPS game loop with frame-independent movement

### Upcoming Phases
- Phase 2: Balloons (AI-controlled targets)
- Phase 3: Weapon System
- Phase 4: Collision & Destruction
- Phase 5: Multi-level & Variants
- Phase 6: Polish & Juice
- Phase 7: Scoring & Progression

---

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

The game window will open showing an 800x600 field with the player character.

### Controls:
- **Left Arrow** or **A** - Move player left
- **Right Arrow** or **D** - Move player right
- **Close Window** or **Alt+F4** - Exit game

---

## Development

### Project Structure
```
pang/
├── src/
│   ├── entities/         # Game entities (Field, Player)
│   ├── input/            # Input handling (keyboard)
│   ├── physics/          # Collision detection
│   ├── rendering/        # Platform-agnostic rendering
│   ├── config.py         # Game configuration
│   ├── constants.py      # Color definitions
│   ├── game.py           # Main game loop
│   └── main.py           # Entry point
├── tests/                # Unit tests
├── openspec/             # OpenSpec artifacts (specs, design, tasks)
└── README.md
```

### Running Tests
```bash
python -m unittest discover tests/
```

All tests should pass (5/5).

### Configuration
Game parameters can be tuned in `src/config.py`:
- `FIELD_WIDTH`: Width of game field (default: 800)
- `FIELD_HEIGHT`: Height of game field (default: 600)
- `WALL_THICKNESS`: Thickness of boundaries (default: 10)
- `PLAYER_WIDTH`: Player width (default: 40)
- `PLAYER_HEIGHT`: Player height (default: 60)
- `PLAYER_SPEED`: Movement speed in pixels per second (default: 300)
- `TARGET_FPS`: Target frame rate (default: 60)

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

- **INITIAL_REQUEST.md** - Project rules and philosophy
- **GAME_DESIGN.md** - Complete 7-phase game design
- **DECISIONS.md** - Architectural decisions with rationale
- **TECHNOLOGY_DECISION.md** - Why Python + Pygame chosen
- **openspec/changes/phase-1-canvas-player/** - Phase 1 specifications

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

See **INITIAL_REQUEST.md** for complete rules.

---

## License

[To be determined]

---

**Last Updated:** March 5, 2026  
**Branch:** phase-1  
**Next:** Phase 2 (Balloons)
