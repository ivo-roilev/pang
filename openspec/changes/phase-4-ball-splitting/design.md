# Phase 4 Design: Ball Splitting & Win Condition

## Context

**Current System (Phase 3):**
- Game loop with update and render phases
- Player entity with movement and rope shooting
- Ball entity with gravity physics
- Rope entity with upward movement and collision
- Collision system for rope-ball interactions
- Game state machine (PLAYING, GAME_OVER)
- Single ball that respawns when destroyed

**New Requirements:**
- Ball splitting when hit by rope (creates 2 smaller balls)
- Size-based splitting logic (smallest balls disappear)
- Win condition when all balls eliminated
- Level progression system
- Multiple ball management
- Visual feedback for level completion

**Key Architecture Principle:** Extend existing entity system to handle dynamic ball count while maintaining separation of concerns.

---

## Goals / Non-Goals

**Goals:**
- Implement ball splitting mechanics with size reduction
- Add win condition detection and level progression
- Support multiple simultaneous balls in playfield
- Maintain 60 FPS performance with multiple entities
- Provide clear visual feedback for game state changes

**Non-Goals:**
- Sound effects or audio feedback
- Scoring system or points tracking
- Lives system or game over beyond level failure
- Power-ups or special abilities
- Complex level configurations (basic progression only)

---

## Decisions

### 1. Ball Splitting Algorithm: Size-Based vs. Count-Based
**Decision:** Size-based splitting where balls below minimum size disappear.

**Why:**
- Prevents infinite micro-balls that would hurt performance
- Creates natural difficulty curve (balls get smaller, harder to hit)
- Simple win condition (eliminate all balls = clear endpoint)
- Prevents ball explosion that could fill screen with tiny projectiles

**Splitting Logic:**
- When rope hits ball: check current ball size
- If ball.size > MIN_SIZE: create two new balls at half diameter
- If ball.size <= MIN_SIZE: ball disappears (no split)
- New balls inherit velocity from parent with opposite X directions
- Both new balls get upward velocity component

**Alternatives Considered:**
- Fixed split count (always 2 balls): Could create many tiny balls, performance issues
- Size-based with minimum count: More complex, unclear win condition
- No splitting limit: Could create exponential ball growth, unplayable

**Trade-off:** Limited splitting creates predictable gameplay and prevents performance degradation.

---

### 2. Multiple Ball Management: Array vs. Manager Class
**Decision:** Use BallManager class to track and update multiple balls.

**Why:**
- Separates ball lifecycle management from game loop
- Encapsulates ball spawning, splitting, and removal logic
- Easier to extend for future features (power-ups affecting balls)
- Cleaner game loop (manager.update() vs. individual ball tracking)

**Manager Responsibilities:**
- Track all active balls in list/dictionary
- Handle ball splitting (remove original, add new balls)
- Check win condition (all balls eliminated)
- Provide ball count for game state
- Update and render all balls each frame

**Alternatives Considered:**
- Array in Game class: Simpler but mixes concerns
- Individual ball objects in game loop: Hard to manage splitting logic
- Component-based system: Overkill for current complexity

**Trade-off:** Additional class adds slight complexity but significantly improves maintainability.

---

### 3. Win Condition Detection: Immediate vs. Delayed
**Decision:** Immediate level transition when all balls eliminated.

**Why:**
- Clear feedback loop (action → result → new level)
- Maintains game momentum
- Simple implementation (check ball count == 0 each frame)
- Player can see immediate result of their actions

**Win Flow:**
1. All balls eliminated → Set state to LEVEL_WIN
2. Show "LEVEL COMPLETE!" message for 2 seconds
3. Transition to LEVEL_TRANSITION state
4. Load next level configuration
5. Return to PLAYING state with new balls

**Alternatives Considered:**
- Delayed transition with timer: Adds unnecessary waiting
- Manual "next level" input: Breaks game flow
- No transition (endless play): Defeats purpose of progression

**Trade-off:** Immediate transition keeps game engaging and clear.

---

### 4. New Ball Velocity: Inherited vs. Calculated
**Decision:** New balls inherit parent velocity with opposite X directions.

**Why:**
- Physically plausible (conservation of momentum)
- Predictable gameplay (players can anticipate ball behavior)
- Simple implementation (velocity copying + X reversal)
- Creates strategic gameplay (hit from specific angles)

**Velocity Assignment:**
- Left new ball: velocity.x = -abs(parent.velocity.x), velocity.y = parent.velocity.y
- Right new ball: velocity.x = abs(parent.velocity.x), velocity.y = parent.velocity.y
- Both get upward boost to ensure they move away from collision point

**Alternatives Considered:**
- Random velocities: Unpredictable, less strategic
- Same direction as parent: Balls clump together, less interesting
- Zero velocity (drop straight down): Less dynamic gameplay

**Trade-off:** Inherited velocity creates predictable but strategic ball patterns.

---

### 5. Level Progression: Configuration-Based vs. Algorithmic
**Decision:** Configuration-based progression with predefined level setups.

**Why:**
- Controlled difficulty curve (designer specifies challenge)
- Simple implementation (load level config, spawn balls)
- Playtestable (each level can be tuned individually)
- Extensible for Phase 5 (more complex configurations)

**Level Config Structure:**
- Level 1: 1 medium ball, slow speed
- Level 2+: More balls, varied sizes, faster speeds
- Each level defined in configuration files or data structures

**Alternatives Considered:**
- Algorithmic difficulty (balls = level * 2 + 1): Hard to balance
- Random generation: Unfair difficulty spikes
- Player choice of difficulty: Complex for current scope

**Trade-off:** Configuration-based progression requires manual level design but ensures balanced difficulty.

---

## Risks / Trade-offs

| Risk | Mitigation |
|------|-----------|
| **Performance with many balls** | Limit maximum ball count, test with 10+ balls, optimize collision detection |
| **Ball splitting edge cases** | Handle boundary collisions during split, ensure new balls spawn in valid positions |
| **Win condition false positives** | Double-check ball count removal, ensure all balls are properly eliminated |
| **Level transition bugs** | Test state machine transitions, ensure proper cleanup between levels |
| **Memory leaks with ball creation** | Proper object cleanup in BallManager, test with extended play sessions |

---

## File Organization

```
src/
├─ entities/
│  ├─ field.py           (unchanged)
│  ├─ player.py          (unchanged)
│  ├─ ball.py            (extend with size, splitting logic)
│  ├─ rope.py            (unchanged)
│  └─ ball_manager.py    ← NEW
├─ physics/
│  └─ collision.py       (extend with ball splitting collision)
├─ game.py               (extend with multi-ball state machine)
└─ config.py             (add level progression constants)
```

---

## Open Questions

1. **Minimum ball size:** What's the smallest ball size before it disappears instead of splitting?
2. **Maximum ball count:** Should we limit total balls to prevent performance issues?
3. **Level transition duration:** How long should "LEVEL COMPLETE!" message display?
4. **Ball size reduction formula:** Should balls split exactly in half, or use different ratio?
5. **Visual feedback for splitting:** Should there be particle effects or just instant split?

---

## Implementation Order (Tasks will detail)

1. **Ball Size & Splitting Logic** — Extend Ball class with size properties
2. **Ball Manager System** — Create BallManager for multi-ball tracking
3. **Splitting Collision Detection** — Rope-ball collision that triggers splitting
4. **Win Condition Logic** — Detect when all balls eliminated
5. **Level Progression System** — Configuration loading and advancement
6. **Game State Machine Extension** — Add LEVEL_WIN and LEVEL_TRANSITION states
7. **Game Loop Integration** — Update loop for multiple balls and new states
8. **Testing & Validation** — Unit tests and multi-ball performance testing
