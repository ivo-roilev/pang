# Tasks: Phase 4 - Ball Splitting & Win Condition

## Overview

7 concrete implementation tasks broken down from Phase 4 specification. See **specs/ball-splitting/spec.md** for complete requirements and acceptance criteria.

## Prerequisites

- [x] Phase 3 complete (rope mechanics working)
- [x] Game loop established with multi-entity support
- [x] Collision system ready for extension
- [x] Ball and Rope entities implemented
- [x] DECISION: Minimum ball size threshold (5 pixels radius)

---

## Task 1: Ball Size & Splitting Logic

**Goal:** Extend Ball class with size properties and splitting mechanics

**Inputs:** Phase 3 Ball class, design decisions

**Outputs:**
- Ball class extended with radius and size_category properties
- split() method that returns Ball[] or null
- Size-based splitting logic (MIN_BALL_RADIUS check)
- Updated constructor to handle size initialization

**Acceptance Criteria:**
- [x] Ball has size properties (radius, size_category)
- [x] split() method implemented with size check
- [x] Large balls split into two smaller balls
- [x] Minimum size balls disappear without splitting
- [x] New balls have correct velocities (same initial upward, opposite horizontal directions)
- [x] Initial ball follows same velocity pattern (upward + horizontal toward center/further wall)

**Spec Reference:** FR-1, FR-2 (Ball Splitting Mechanics, Size-Based Splitting Logic)

**Commit:** `feat: Extend Ball class with size and splitting logic`

---

## Task 2: Ball Manager System

**Goal:** Create BallManager to handle multiple balls simultaneously

**Inputs:** Extended Ball class, design patterns

**Outputs:**
- BallManager class with ball collection management
- add_ball(), remove_ball(), split_ball() methods
- update_all(deltaTime) for batch updates
- check_win_condition() for win detection
- Integration with game loop

**Acceptance Criteria:**
- [x] BallManager tracks all active balls
- [x] Can add/remove balls dynamically
- [x] Handles splitting through manager interface
- [x] Provides ball count for win condition
- [x] Updates all balls efficiently

**Spec Reference:** FR-4 (Multiple Ball Management)

**Commit:** `feat: Add BallManager for multi-ball tracking`

---

## Task 3: Splitting Collision Detection

**Goal:** Extend collision system to handle ball splitting when hit by rope

**Inputs:** BallManager, existing Collision class, rope collision

**Outputs:**
- Extended check_rope_ball_collision() with splitting logic
- Integration with BallManager.split_ball()
- Proper removal of original ball and addition of new balls
- Collision detection works with any ball in manager

**Acceptance Criteria:**
- [x] Rope collision triggers ball splitting
- [x] Original ball removed from playfield
- [x] New balls added to BallManager
- [x] Splitting respects minimum size logic
- [x] Collision works with multiple balls

**Spec Reference:** FR-1 (Ball Splitting Mechanics)

**Commit:** `feat: Add ball splitting collision detection`

---

## Task 4: Win Condition Detection

**Goal:** Implement win condition detection when all balls are eliminated

**Inputs:** BallManager, existing game state machine

**Outputs:**
- Win condition detection when ball_count == 0
- Game state extension with LEVEL_WIN state
- "LEVEL COMPLETE!" visual feedback

**Acceptance Criteria:**
- [x] Win condition triggers immediately when last ball eliminated
- [x] Visual feedback shows level completion
- [x] Player input disabled during win state

**Spec Reference:** FR-3 (Win Condition Detection)

**Commit:** `feat: Add win condition detection`

---

## Task 5: Game State Machine Extension

**Goal:** Extend game state machine for LEVEL_WIN state

**Inputs:** Existing Game class, win condition requirements

**Outputs:**
- Extended state machine: PLAYING, LEVEL_WIN
- State transition logic with proper cleanup
- Input handling respect for win state
- Visual feedback management for win state

**Acceptance Criteria:**
- [x] LEVEL_WIN state implemented correctly
- [x] Smooth transition from PLAYING to LEVEL_WIN
- [x] Proper cleanup during state changes
- [x] Input handling respects win state
- [x] Visual feedback matches win state

**Spec Reference:** NFR-2 (State Management Consistency)

**Commit:** `feat: Extend game state machine for win condition`

---

## Task 6: Game Loop Integration

**Goal:** Update game loop to handle multiple balls and new states

**Inputs:** BallManager, extended game states

**Outputs:**
- Game loop updates BallManager instead of single ball
- Rendering handles multiple balls
- State machine updates each frame
- Win condition checked each frame
- Performance maintained with multiple entities

**Acceptance Criteria:**
- [x] All balls update and render correctly
- [x] Game loop calls BallManager methods
- [x] State machine integrated into loop
- [x] Win condition checked each frame
- [x] 60 FPS maintained with multiple balls

**Spec Reference:** FR-4 (Multiple Ball Management), NFR-1 (Performance)

**Commit:** `feat: Integrate BallManager into game loop`


---

## Task 7: Testing & Performance Validation

**Goal:** Add comprehensive tests and validate performance

**Inputs:** All Phase 4 code, specifications

**Outputs:**
- Unit tests for ball splitting logic
- Integration tests for multi-ball scenarios
- Performance tests with 10+ simultaneous balls
- Win condition detection tests
- Manual playtesting for game feel

**Acceptance Criteria:**
- [x] Unit tests cover all splitting scenarios
- [x] Integration tests validate multi-ball interactions
- [x] Performance tests maintain 60 FPS under load
- [x] Win condition tests pass
- [x] Manual validation confirms gameplay feel
- [x] All tests can run: `python -m unittest discover tests/`

**Spec Reference:** All Phase 4 requirements

**Commits:** 
- `test(ball-splitting): Add unit tests for splitting logic`
- `test(multi-ball): Add integration tests for BallManager`
- `test(performance): Add performance validation tests`
- `docs: Update documentation for Phase 4 completion`

---

## Validation Checklist

Before marking Phase 4 complete, verify all criteria from **specs/ball-splitting/spec.md** Validation Criteria section:

**Visual & Gameplay:**
- [x] Balls split correctly when hit by rope
- [x] Small balls disappear without splitting
- [x] Win condition triggers when all balls eliminated
- [~] Level progression works correctly (Out of Scope - Phase 5)
- [x] Multiple balls render and move smoothly

**Code Quality:**
- [x] BallManager encapsulates multi-ball logic
- [x] Ball splitting logic is size-based and correct
- [x] Game state machine handles new states properly
- [~] Level configurations are data-driven (Out of Scope - Phase 5)

**Performance:**
- [x] 60 FPS maintained with maximum ball count
- [x] Memory usage stable during extended play
- [x] No performance degradation during splitting

**Testing:**
- [x] Unit tests for splitting logic
- [x] Integration tests for multi-ball scenarios
- [x] Performance tests with 10+ balls
- [x] Win condition detection tests
- [x] Manual playtesting confirms gameplay feel

---

## Implementation Notes

**Common Pitfalls:**

- ❌ Forgetting to update BallManager in game loop
- ❌ Splitting logic doesn't check minimum size
- ❌ New balls spawn at wrong position or with wrong velocity
- ❌ Win condition checked at wrong time or with wrong logic
- ❌ State transitions don't clean up properly
- ❌ Performance degradation with too many balls

**Performance Considerations:**

- Optimize collision detection for multiple balls
- Use object pooling for frequent ball creation/destruction
- Test with maximum expected ball count
- Profile memory usage during extended play sessions

**State Management Order:**

Each frame update sequence:
1. Handle input (respect current state)
2. Update BallManager (all balls)
3. Check all collisions (rope-ball, ball-boundaries)
4. Check win condition (ball count == 0)
5. Update game state if needed
6. Render all entities (field, player, rope, all balls)

---

## Related Documents

- **proposal.md** - High-level overview and context
- **design.md** - Architecture and technical decisions
- **specs/ball-splitting/spec.md** - Complete functional/non-functional requirements
