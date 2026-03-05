# Tasks: Phase 1 - Core Canvas & Player

## Overview

10 concrete implementation tasks broken down from Phase 1 specification. See **spec.md** for complete requirements and acceptance criteria.

## Prerequisites

- [x] DECISION MADE: Python 3.9+ with Pygame 2.x
- [x] Development environment set up: `pip install pygame`
- [x] Git repository initialized
- [x] `phase-1` branch created from `main`

---

## Task 1: Project Structure Setup

**Goal:** Create folder structure and entry point

**Inputs:** None (greenfield)

**Outputs:**
- Directory tree: `src/{entities, input, physics, rendering}`
- Entry point: `src/main.py`
- Game orchestrator skeleton: `src/game.py`
- Configuration file: `src/config.py`
- Constants file: `src/constants.py`

**Acceptance Criteria:**
- [x] Directories exist
- [x] Entry point runs without errors
- [x] Game class instantiable

**Status:** ✅ COMPLETED

**Commit:** `feat: Set up Phase 1 project structure with Game class skeleton`

---

## Task 2: Renderer Interface

**Goal:** Create abstract renderer interface

**Inputs:** Design (platform abstraction strategy)

**Outputs:**
- Abstract Renderer base class: `src/rendering/renderer.py`
- Pygame implementation: `src/rendering/pygame_renderer.py`

**Acceptance Criteria:**
- [x] Abstract interface defined (clear(), draw_rect(), present())
- [x] PygameRenderer implements interface
- [x] No rendering code in game logic
- [x] Can instantiate renderer

**Status:** ✅ COMPLETED

**Spec Reference:** FR-7 (Game Loop requires rendering)

**Commit:** `feat: Add abstract Renderer interface and Pygame implementation`

---

## Task 3: Game Loop Foundation

**Goal:** Implement basic game loop

**Inputs:** Renderer interface, configuration

**Outputs:**
- Complete game loop: `src/game.py`
- Init, update, render cycle established
- Delta time calculation
- 60 FPS target

**Acceptance Criteria:**
- [x] Game loop runs continuously
- [x] Maintains ~60 FPS
- [x] Delta time calculated correctly
- [x] Can run until user closes window

**Status:** ✅ COMPLETED

**Spec Reference:** FR-7 (Game Loop)

**Commit:** Already included in Task 1

---

## Task 4: Field Entity

**Goal:** Create static game field with boundaries

**Inputs:** Game loop, Renderer interface

**Outputs:**
- Field entity: `src/entities/field.py`
- Renders 4 boundaries (walls, ceiling, ground)
- Provides boundary getter methods for collision

**Acceptance Criteria:**
- [x] Field class created with proper structure
- [x] Renders all 4 boundaries with distinct colors
- [x] Boundary getter methods work correctly
- [x] No hardcoded values (uses config)

**Status:** ✅ COMPLETED

**Spec Reference:** FR-1 (Field Rendering)

**Commit:** `feat: Add Field entity with boundaries (walls, ceiling, ground)`

---

## Task 5: Player Entity (Static)

**Goal:** Create player entity on screen

**Inputs:** Field entity, Game loop

**Outputs:**
- Player entity: `src/entities/player.py`
- Position/dimensions/velocity data structure
- Render method

**Acceptance Criteria:**
- [x] Player class created
- [x] Player appears as blue rectangle
- [x] Player positioned on ground, centered horizontally
- [x] Player does not overlap walls at start

**Status:** ✅ COMPLETED (stub for now, no movement)

**Spec Reference:** FR-2 (Player Representation)

**Commit:** `feat: Add Player entity (static position)`

---

## Task 6: Input Handler

**Goal:** Detect keyboard input

**Inputs:** Game loop

**Outputs:**
- InputHandler class: `src/input/input_handler.py`
- Key state polling
- Left/right press detection

**Acceptance Criteria:**
- [x] InputHandler polls keys each frame
- [x] is_left_pressed() works for arrow + 'a'
- [x] is_right_pressed() works for arrow + 'd'
- [x] No errors on key press/release

**Status:** ✅ COMPLETED

**Spec Reference:** FR-3, FR-4 (Player Movement)

**Commit:** `feat: Add input handler for keyboard controls`

---

## Task 7: Player Movement

**Goal:** Move player left/right with input

**Inputs:** InputHandler, Player entity

**Outputs:**
- Player.update() implements movement logic
- Velocity changes based on input
- Position updates using deltaTime

**Acceptance Criteria:**
- [x] Player moves left on left input
- [x] Player moves right on right input
- [x] Movement stops when no key pressed
- [x] Movement smooth and responsive
- [x] Speed is frame-independent (uses deltaTime)

**Status:** ✅ COMPLETED

**Spec Reference:** FR-3, FR-4 (Player Movement)

**Commit:** `feat: Implement player left/right movement`

---

## Task 8: Boundary Collision

**Goal:** Prevent player from exiting field

**Inputs:** Player movement, Field boundaries

**Outputs:**
- Collision system: `src/physics/collision.py`
- Boundary checking and clamping
- Velocity reset on collision

**Acceptance Criteria:**
- [x] Player stops at left wall
- [x] Player stops at right wall
- [x] No overlap or gap at boundaries
- [x] Player can move away from wall normally
- [x] Collision math correct (verify with unit test)

**Status:** ✅ COMPLETED

**Spec Reference:** FR-5, FR-6 (Boundary Collision)

**Commit:** `feat: Add boundary collision detection for player`

---

## Task 9: Polish & Configuration

**Goal:** Tune values and finalize configuration

**Inputs:** All previous tasks

**Outputs:**
- Final config.py settings (dimensions, speeds)
- Final constants.py colors
- No hardcoded values in code

**Acceptance Criteria:**
- [x] All magic numbers in config/constants
- [x] Movement speed feels reasonable
- [x] Player/field sizes proportional
- [x] Colors distinct and visible
- [x] Ready for gameplay testing

**Status:** ✅ COMPLETED

**Commit:** `docs: Tune game configuration and apply final polish`

---

## Task 10: Documentation & Testing

**Goal:** Add unit tests and documentation

**Inputs:** All Phase 1 code

**Outputs:**
- Unit tests: `tests/test_collision.py`
- API docstrings on all public classes/methods
- README.md with instructions to run

**Acceptance Criteria:**
- [x] At least 1 unit test (Collision.check_player_boundaries)
- [x] Tests pass: `python -m unittest discover tests/`
- [x] All classes have docstrings
- [x] All public methods have docstrings
- [x] README explains how to run the game
- [x] README lists controls and current phase status

**Status:** ✅ COMPLETED

**Commit:** `docs: Add unit tests and README documentation`

---

## Validation Checklist

Before marking Phase 1 complete, verify all criteria from **spec.md** Validation Criteria section:

**Visual & Gameplay:**
- [x] Static field renders with 4 boundaries (gray walls, green ground)
- [x] Player visible as blue rectangle
- [x] Player positioned on ground, centered horizontally
- [x] Left arrow/A key moves player left smoothly
- [x] Right arrow/D key moves player right smoothly
- [x] Player stops exactly at walls (no overlap, no gap)
- [x] Pressing both keys simultaneously → right takes precedence (or no motion)
- [x] Game maintains ~60 FPS (smooth, no stuttering)

**Code Quality:**
- [x] Code organized in folders by concern (entities/, physics/, rendering/, input/)
- [x] All classes and public methods have docstrings
- [x] No hardcoded values (all in config.py or constants.py)
- [x] Clear separation: game logic ≠ rendering ≠ input

**Testing & Documentation:**
- [x] At least one unit test exists and passes
- [x] Unit tests can run: `python -m unittest discover tests/`
- [x] README.md documents how to run the game
- [x] README.md explains controls
- [x] README.md shows current phase status

**Architecture (Platform Agnosticism):**
- [x] Renderer is abstract (game logic doesn't import PygameRenderer directly)
- [x] InputHandler abstracted from Pygame internals
- [x] Game logic works with any Renderer implementation

---

## Post-Implementation

1. **Final commit:** `feat: Complete Phase 1 - Core Canvas & Player`
2. **Update artifacts:**
   - copilot-instructions.md (mark Phase 1 complete)
   - DECISIONS.md (any new decisions made)
   - GAME_DESIGN.md (any gameplay decisions)
3. **Create phase-2 branch** from phase-1
4. **Manual playtesting:** Smooth movement? Responsive? Visual glitches?
5. **Archive this change** when ready to move to Phase 2

---

## Implementation Notes

**Process Reminders (Rule 4):**
- One task at a time (don't bulk-implement)
- Test after each change
- Commit when task works, not just when it compiles
- Stop after each task for review
- Add helpful comments in code

**Common Python/Pygame Pitfalls:**
- ❌ Forgetting to multiply velocity by `deltaTime` → speed varies with frame rate
- ❌ Wrong coordinate origin → y increases downward in Pygame (top-left)
- ❌ Not calling `renderer.clear()` → visual artifacts
- ❌ Collision checks before render → player can appear in walls for 1 frame
- ❌ Not calling `input_handler.update()` each frame → keys appear "stuck"
- ❌ Hardcoding colors in code → violates Rule 10

**Learning Points:**
- **deltaTime**: Frame-independent movement (essential for all games)
- **Renderer abstraction**: Enables platform switching (Canvas, Rust, etc.)
- **Input polling vs events**: Pygame uses polling; different from JS DOM events
- **Collision response**: Always clamp position AND reset velocity
- **Separation of concerns**: Game logic ≠ rendering ≠ input (each in own module)

**Code Review Focuses:**
- Is game logic isolated from Pygame-specific code?
- Are all magic numbers in config.py or constants.py?
- Do method names use snake_case (Python convention)?
- Are docstrings present and helpful (learning focus)?

---

## Related Documents

- **proposal.md** - High-level overview and context
- **design.md** - Architecture and design decisions
- **spec.md** - Complete functional/non-functional requirements (*source of truth*)
