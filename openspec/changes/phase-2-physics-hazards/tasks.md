# Tasks: Phase 2 - Physics & Hazards

## Overview

9 concrete implementation tasks broken down from Phase 2 specification. See **spec.md** for complete requirements and acceptance criteria.

## Prerequisites

- [x] Phase 1 complete (player movement working)
- [x] Game loop established
- [x] Renderer and collision framework ready
- [x] DECISION: Gravity constant value (400 pixels/s²)
- [x] DECISION: Ball radius (15 pixels)
- [x] DECISION: Initial ball position (center of field)

---

## Task 1: Ball Entity & Initialization

**Goal:** Create Ball class and add to game

**Inputs:** Phase 1 code, config.py

**Outputs:**
- Ball class: `src/entities/ball.py`
- Ball added to Game initialization
- Ball renders (but doesn't move yet)

**Acceptance Criteria:**
- [x] Ball class created with position, velocity, radius
- [x] Ball added to Game.init()
- [x] Ball renders at center position as a red circle
- [x] Ball doesn't interfere with existing gameplay
- [x] Code has docstrings

**Spec Reference:** FR-1 (Ball Entity)

**Commit:** `feat: Add Ball entity with initial rendering`

---

## Task 2: Gravity Physics

**Goal:** Implement gravity affecting ball velocity

**Inputs:** Ball entity, config.py with GRAVITY constant

**Outputs:**
- Gravity calculation in collision.py
- Ball velocity updates via gravity each frame

**Acceptance Criteria:**
- [x] Ball accelerates downward continuously
- [x] Acceleration uses GRAVITY constant from config
- [x] Velocity changes by (GRAVITY × deltaTime) each frame
- [x] Position updates from velocity correctly
- [x] Ball falls even if moving horizontally

**Spec Reference:** FR-2 (Gravity)

**Commit:** `feat: Add gravity physics to ball`

---

## Task 3: Wall Collision - Left & Right

**Goal:** Implement ball bouncing off side walls

**Inputs:** Ball entity, Field boundaries, collision.py

**Outputs:**
- Collision.check_ball_boundaries() implementation
- Left/right bounce logic

**Acceptance Criteria:**
- [x] Ball bounces off left wall (velocity.x reversed)
- [x] Ball bounces off right wall (velocity.x reversed)
- [x] Ball position clamped to boundary (no penetration)
- [x] No gaps between ball and wall
- [x] Ball continues falling during sidewall bounce

**Spec Reference:** FR-3, FR-4 (Wall Collision)

**Commit:** `feat: Add wall collision and bounce physics`

---

## Task 4: Ceiling Boundary Limit

**Goal:** Prevent ball from reaching the ceiling - gravity pulls it down first

**Inputs:** Ball entity, Field ceiling boundary, gravity physics

**Outputs:**
- Ceiling boundary check in collision.py
- Ball position clamping to ceiling (no bounce)

**Acceptance Criteria:**
- [x] Ball never reaches ceiling boundary (position clamped if it tries)
- [x] Gravity pulls ball down before reaching ceiling
- [x] Ball position stays at or below ceiling boundary
- [x] No bounce occurs at ceiling - just gravity pulls it back down
- [x] If ball reaches max height, it naturally falls again

**Spec Reference:** FR-5 (Ceiling Boundary Limit)

**Commit:** `feat: Add ceiling boundary limit to prevent ball escape`

---

## Task 5: Ground Collision & Bouncing

**Goal:** Implement ball bouncing off ground

**Inputs:** Ball entity, Field ground boundary

**Outputs:**
- Ground collision detection
- Vertical velocity reversal (upward)

**Acceptance Criteria:**
- [x] Ball bounces off ground when moving downward
- [x] Velocity.y is reversed (becomes upward)
- [x] Ball rises after bounce
- [x] Ball falls again normally due to gravity
- [x] Establishes predictable bounce pattern

**Spec Reference:** FR-6 (Ground Collision)

**Commit:** `feat: Add ground collision and bounce physics`

---

## Task 6: Player-Ball Collision Detection

**Goal:** Detect when player touches ball

**Inputs:** Player entity, Ball entity

**Outputs:**
- Collision.check_player_ball_collision() method
- Returns bool (collision occurred)

**Acceptance Criteria:**
- [x] Collision detected when player overlaps ball (circle-rectangle method)
- [x] Collision detected from any angle
- [x] No collisions reported when separated
- [x] No false positives in corner gaps (accurate circle collision)
- [x] Collision works with all player-ball configurations

**Spec Reference:** FR-7 (Player-Ball Collision)

**Commit:** `feat: Add player-ball collision detection`

---

## Task 7: Game Over State & Mechanics

**Goal:** Implement game over state and transitions

**Inputs:** Game class, player-ball collision detection

**Outputs:**
- Game.state machine (playing/game_over)
- Game over trigger on collision
- Input disabled during game over

**Acceptance Criteria:**
- [x] Game transitions to "game_over" state on player-ball collision
- [x] Input no longer moves player in game over state
- [x] Ball stops moving/physics in game over state
- [x] Game over state is persistent until restart
- [x] Can restart by closing/reopening app

**Spec Reference:** FR-7, FR-8 (Game Over)

**Commit:** `feat: Add game over state and collision trigger`

---

## Task 8: Game Over Visual Feedback

**Goal:** Provide visual indication of game over state

**Inputs:** Game over state, Renderer

**Outputs:**
- Visual feedback (color change or message)
- Player changes color OR
- Ball changes color OR
- "Game Over" text displayed

**Acceptance Criteria:**
- [x] Game over is visually obvious
- [x] Feedback appears immediately after collision
- [x] Feedback persists until restart
- [x] Visual indication doesn't crash or cause errors

**Spec Reference:** FR-8 (Game Over State)

**Commit:** `feat: Add game over visual feedback`

---

## Task 9: Testing & Documentation

**Goal:** Add unit tests and polish documentation

**Inputs:** All Phase 2 code

**Outputs:**
- Unit tests: `tests/test_physics.py`
- Updated README.md with Phase 2 status
- API docstrings complete

**Acceptance Criteria:**
- [x] At least 17 unit tests (gravity, bounces, collision)
- [x] Tests pass: `python -m unittest discover tests/`
- [x] All classes have docstrings
- [x] All public methods have docstrings
- [x] README lists Phase 2 features and controls
- [x] README notes: "Ball physics - avoid it!"

**Commits:** 
- `test(physics): Add unit tests for gravity and collision`
- `docs: Update README for Phase 2` 
- `docs: Update copilot-instructions.md - Phase 2 complete`

---

## Validation Checklist

Before marking Phase 2 complete, verify:

**Visual & Gameplay:**
- [x] Ball renders and moves smoothly as a red circle
- [x] Ball falls due to gravity
- [x] Ball bounces off all walls naturally
- [x] Ball reaches high but never hits ceiling (gravity pulls it down)
- [x] Ball bounces ground and rises
- [x] Player dies on ball contact
- [x] Game over state is obvious
- [x] Game maintains 60 FPS

**Code Quality:**
- [x] Ball entity in separate file
- [x] All magic numbers in config.py
- [x] Physics in collision.py, not in entities
- [x] Docstrings on all public methods

**Physics Realism:**
- [x] Gravity feels natural (400 px/s² at 60 FPS)
- [x] Bounce angles are consistent
- [x] Ball doesn't penetrate walls
- [x] No teleporting or glitches

**Testing:**
- [x] 23 total tests pass (5 Phase 1 + 18 Phase 2, including 5 ball-player collision tests)
- [x] Unit tests can run without Pygame window
- [x] No test failures

---

## Implementation Notes

**Common Physics Pitfalls:**

- ❌ Forgetting to apply gravity each frame
- ❌ Not using delta_time for physics
- ❌ Ball position updated but velocity not reset on bounce
- ❌ Collision check after rendering (ball appears in wall for 1 frame)
- ❌ Game over state not stopping all updates
- ✅ Always: gravity → velocity → position → collision → render

**Physics Update Order (each frame):**

1. Apply gravity to ball.velocity_y
2. Update ball position from velocity
3. Check all boundary collisions (walls, ceiling, ground)
4. Check player-ball collision
5. If collision → set game_over
6. Render all entities (in correct order)

**Collision Detection Approach:**

**Ball-to-Walls:** Axis-Aligned Bounding Box (AABB)
- Ball bounds from (x-radius, y-radius) with (2*radius, 2*radius)
- Simple and fast for boundary checks

**Ball-to-Player:** Circle-Rectangle Collision (Implemented in Phase 2)
- Finds closest point on player rectangle to ball center
- Calculates distance from ball center to closest point
- Collision if distance < ball radius
- More accurate than AABB - no false positives in corner gaps
- Ball renders as true circle using `draw_circle()` for accurate visual representation

**Restart Mechanism (Phase 2):**

For now, restart = close window and reopen. Phase 5 will add a restart button.

---

## Related Documents

- **proposal.md** - High-level overview and context
- **design.md** - Architecture and design decisions
- **spec.md** - Complete functional/non-functional requirements
