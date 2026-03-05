# Tasks: Phase 3 - Rope & Ball-Rope Interaction

## Overview

8 concrete implementation tasks broken down from Phase 3 specification. See **spec.md** for complete requirements and acceptance criteria.

## Prerequisites

- [ ] Phase 1 complete (player movement, field boundaries working)
- [ ] Phase 2 complete (ball physics, collision detection, game over state)
- [ ] Game loop running smoothly at 60 FPS
- [ ] DECISION: Rope movement speed (e.g., 800 pixels/second)
- [ ] DECISION: Rope rendering style (line, thick line, or other)
- [ ] DECISION: Rope color (e.g., white, yellow, light gray)

---

## 1. Rope Entity & Initialization

**Goal:** Create Rope class and framework; rope renders but doesn't move yet

**Inputs:** Phase 2 code, config.py

**Outputs:**
- Rope class: `src/entities/rope.py`
- Rope constants added to config.py (ROPE_SPEED, ROPE_COLOR)
- Rope instance created and managed by Game

**Acceptance Criteria:**
- [x] Rope class created with position (ground anchor), extent (initial = player height), and active state
- [x] Rope has update() and render() methods (update does nothing yet)
- [x] Rope renders at game start (anchored at ground, initial extent = player height, extending upward)
- [x] Player renders on top of rope; rope becomes fully visible when no longer overlapped
- [x] Rope doesn't interfere with existing player/ball gameplay
- [x] All methods have docstrings

**Spec Reference:** Requirement: "Player can shoot rope upward" (foundation)

**Commit:** `feat: Add Rope entity with basic initialization and rendering`

---

## 2. Rope Movement & Updating

**Goal:** Rope extends upward each frame at constant speed

**Inputs:** Rope entity, config.py with ROPE_SPEED

**Outputs:**
- Rope.update() implementation
- Rope extent increases each frame

**Acceptance Criteria:**
- [x] Rope extends upward by ROPE_SPEED × delta_time each frame
- [x] Rope movement is frame-independent (uses delta_time)
- [x] Rope starts at player center x-position
- [x] Rope extent grows from initial player height to ceiling height
- [x] Movement speed feels responsive (playtesting)

**Spec Reference:** Requirement: "Rope extends until reaching ceiling"

**Commit:** `feat: Add rope movement with constant upward velocity`

---

## 3. Rope-Ceiling Collision Detection

**Goal:** Rope removes itself when reaching ceiling; player can shoot again

**Inputs:** Rope entity, Field boundaries

**Outputs:**
- Collision method: `Collision.check_rope_ceiling(rope, field)`
- Stop rope extension at ceiling

**Acceptance Criteria:**
- [x] Rope position clamped to ceiling (no penetration)
- [x] Rope removed immediately when reaching ceiling
- [x] Rope is not rendered after removal
- [x] Player can detect rope is gone and fire another
- [x] No gaps or glitches at ceiling boundary

**Spec Reference:** Requirement: "Rope extends until reaching ceiling"

**Commit:** `feat: Add rope-ceiling collision and removal logic`

---

## 4. Game State: Rope Active/Inactive Tracking

**Goal:** Track whether a rope is currently active; prevent double-shooting

**Inputs:** Game class, input handler

**Outputs:**
- Rope state tracking in Game
- Input handler feedback to show if shooting is allowed

**Acceptance Criteria:**
- [x] Game tracks if rope is active (bool or instance check)
- [x] Rope removal sets state to "can shoot again"
- [x] State is checked before creating new rope
- [x] State updates correctly on ceiling/ball collision
- [x] One rope max at any time

**Spec Reference:** Requirement: "Game state prevents shooting while rope active"

**Commit:** `feat: Add rope state management to Game class`

---

## 5. Rope Shooting Mechanics & Input Handling

**Goal:** Player fires rope by pressing spacebar; rope state prevents double-firing

**Inputs:** InputHandler, Game state, config

**Outputs:**
- InputHandler.is_shoot_pressed() method
- SpaceBar input binding
- Game.shoot() method to spawn rope

**Acceptance Criteria:**
- [x] Spacebar triggers rope firing
- [x] Rope firing only works when no rope active
- [x] Rope spawns at player center position
- [x] Rope firing is responsive (no lag)
- [x] Input detection is on key press (not hold)
- [x] Multiple presses of spacebar while rope active = no effect

**Spec Reference:** Requirement: "Player can shoot rope upward"

**Commit:** `feat: Add spacebar input for rope shooting`

---

## 6. Rope-Ball Collision Detection

**Goal:** Detect collision between rope and ball using two collision checks; destroy both

**Inputs:** Rope entity, Ball entity, collision.py

**Outputs:**
- Public method: `Collision.check_rope_ball_collision(rope, ball)` — returns bool
- Private methods:
  - `_check_rope_head_collision(rope, ball)` — point-to-circle (rope tip vs. ball)
  - `_check_rope_side_collision(rope, ball)` — line-to-circle (rope shaft vs. ball)
- Both entities marked for removal on collision

**Acceptance Criteria:**
- [x] Rope head collision detected when rope tip touches ball (Pythagoras formula)
- [x] Rope side collision detected when rope shaft passes through ball's X range
- [x] Public function returns true if either head OR side collision occurs
- [x] Both rope and ball are removed on any collision type
- [x] Collision check occurs each frame
- [x] No false positives or missed collisions
- [x] Player can shoot another rope immediately after

**Implementation Notes:**
- Head collision: `distance² = (rope.x - ball.x)² + (rope.y_head - ball.y)² < radius²`
- Side collision: `ball.left < rope.x < ball.right` AND vertical overlap check
- Check head collision first (higher priority), then side collision
- Return true as soon as either collision is detected

**Spec Reference:** Requirement: "Rope disappears on ball collision"

**Commit:** `feat: Add dual rope-ball collision detection (head + side)`

---

## 7. Game Loop Integration

**Goal:** Rope fully integrated into update, collision, and render phases

**Inputs:** Game loop, all previous rope components

**Outputs:**
- Game loop calls rope.update(), collision checks, rope.render()
- Proper ordering for visual layering and collision accuracy

**Acceptance Criteria:**
- [x] Rope update called before collision checks
- [x] Rope collision checks called (both ceiling and ball)
- [x] Rope render called in correct order (after field/ball, before player)
- [x] Player can occlude rope while overlapping; rope fully visible when not overlapped
- [x] Game loop runs at consistent 60 FPS with rope active
- [x] All interactions (shooting, ceiling, ball collision) work end-to-end

**Spec Reference:** Requirement: "Game loop includes rope update and render phases"

**Commit:** `feat: Fully integrate rope into game loop`

---

## 8. Testing & Documentation

**Goal:** Verify rope mechanics work correctly; document for Phase 4

**Inputs:** All previous tasks, test framework from Phase 2

**Outputs:**
- Unit tests: `tests/test_rope.py`
- Updated collision tests
- Game loop documentation
- Glossary entries for rope terms

**Acceptance Criteria:**
- [x] Unit tests for rope movement (reaches ceiling in expected time)
- [x] Unit tests for rope-ceiling collision (rope removed at boundary)
- [x] Unit tests for rope-ball collision (both removed on contact)
- [x] Integration test: full game loop with rope shooting
- [x] Manual testing: gameplay feels responsive and fun
- [x] All new terms added to GLOSSARY.md
- [x] Docstrings on all public methods
- [x] No regressions in Phase 1 or Phase 2 tests

**Spec Reference:** All Phase 3 requirements

**Commit:** `test: Add comprehensive rope mechanics tests and documentation`

---

## Validation Checklist

Before marking Phase 3 complete, verify:

**Visual & Gameplay:**
- [x] Rope renders and is clearly visible
- [x] Rope extends smoothly upward at constant speed
- [x] Rope disappears at ceiling quickly, without penetration
- [x] Pressing spacebar while rope active has no effect
- [x] Rope-ball collision works (rope and ball disappear)
- [x] Player can shoot another rope immediately after collision
- [x] Player can move left/right while rope is active
- [x] Game maintains 60 FPS
- [x] Game Over state still works (player can still die to ball)

**Code Quality:**
- [x] Rope entity in separate file (src/entities/rope.py)
- [x] All magic numbers in config.py
- [x] Rope logic in collision.py, not mixing concerns
- [x] Docstrings on all public methods
- [x] No hardcoded values in code

**Physics & Feel:**
- [x] Rope speed feels responsive (not too slow, not instant)
- [x] Rope movement frame-independent (consistent at any FPS)
- [x] Rope-ball collision is reliable (no missed hits)
- [x] Shooting state prevents double-firing consistently
- [x] Gameplay feels like a natural extension of Phase 2

**Testing:**
- [x] All Phase 1 tests passing (10 tests)
- [x] All Phase 2 tests passing (17 tests)
- [x] New Phase 3 tests passing (8+ tests)
- [x] No regressions in any system

---

## Implementation Notes

**Phase 3 vs. Phase 4 Boundary:**

Phase 3 explicitly does NOT include:
- Ball splitting (Phase 4)
- Win conditions (Phase 4)
- Multiple balls (Phase 6)
- Sound, scoring, or visual polish (Phase 5)

This keeps Phase 3 focused on rope shooting mechanics only. When ball splits are added in Phase 4, the same rope entity will work with both spawned balls.

**Common Pitfalls to Avoid:**

- ❌ Rope disappears before reaching ceiling (check boundary conditions)
- ❌ Multiple ropes can exist simultaneously (check state management)
- ❌ Rope collision detection misses fast-moving ball (check per-frame updates)
- ❌ Player input lag (ensure spacebar checked every frame)
- ✅ Always: input → rope state check → create rope → update → collision → render

**Testing Strategy:**

- **Unit tests**: Isolated rope behavior (movement, collisions)
- **Integration tests**: Rope in full game loop with player and ball
- **Manual testing**: Playtesting for feel and responsiveness
