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
- Multiple ball management
- Visual feedback for level completion

**Key Architecture Principle:** Extend existing entity system to handle dynamic ball count while maintaining separation of concerns.

---

## Goals / Non-Goals

**Goals:**
- Implement ball splitting mechanics with size reduction
- Add win condition detection
- Support multiple simultaneous balls in playfield
- Maintain 60 FPS performance with multiple entities
- Provide clear visual feedback for game state changes

**Non-Goals:**
- Game restart functionality
- Level progression system
- Sound effects or audio feedback
- Scoring system or points tracking
- Lives system or game over beyond level failure
- Power-ups or special abilities
- Complex level configurations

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
**Decision:** Immediate level completion when all balls eliminated.

**Why:**
- Clear feedback loop (action → result → completion)
- Maintains game momentum
- Simple implementation (check ball count == 0 each frame)
- Player can see immediate result of their actions

**Win Flow:**
1. All balls eliminated → Set state to LEVEL_WIN
2. Show "LEVEL COMPLETE!" message
3. Game remains in LEVEL_WIN state (no automatic progression)

**Alternatives Considered:**
- Delayed transition with timer: Adds unnecessary waiting
- Manual "next level" input: Breaks game flow
- No transition (endless play): Defeats purpose of win condition

**Trade-off:** Immediate completion keeps game engaging and clear.

---

### 4. New Ball Velocity: Inherited vs. Constant Initial
**Decision:** New balls have constant initial velocities (same upward, opposite horizontal).

**Why:**
- Prevents ceiling hits even after multiple consecutive splits
- Predictable gameplay (players know exactly how balls will behave initially)
- Simple implementation (fixed velocity assignment)
- Creates strategic gameplay (balls always move away from collision point)
- Gravity naturally affects vertical velocity over time as expected

**Velocity Assignment:**
- All balls: velocity.y = -SPLIT_UPWARD_VELOCITY (same initial upward velocity)
- Initial ball: velocity.x = direction toward center/further wall
- Left new ball: velocity.x = -SPLIT_HORIZONTAL_VELOCITY
- Right new ball: velocity.x = +SPLIT_HORIZONTAL_VELOCITY
- Velocities are constant regardless of parent ball movement
- Initial velocities calibrated to prevent ceiling hits
- Gravity affects vertical velocity over time as normal physics

**Alternatives Considered:**
- Inherited velocity: Unpredictable, could hit ceiling after multiple splits
- Random velocities: Unpredictable, less strategic
- Same direction as parent: Balls clump together, less interesting
- Zero horizontal velocity: Less dynamic gameplay
- Pure vertical only: Less interesting ball patterns

**Trade-off:** Constant initial velocities create predictable but strategic ball patterns and prevents ceiling collision issues while maintaining realistic physics with gravity.

---

### 5. Game Restart: Manual vs. Automatic
**Decision:** No automatic game restart upon level completion.

**Why:**
- Clear separation between Phase 4 (win condition) and Phase 5 (progression)
- Simpler implementation for current phase
- Player can choose when to restart
- Focus on core mechanics before adding progression

**Completion Flow:**
1. All balls eliminated → Set state to LEVEL_WIN
2. Show "LEVEL COMPLETE!" message
3. Game waits in LEVEL_WIN state
4. Player must manually restart to play again

**Alternatives Considered:**
- Automatic restart: Could be jarring for players
- Automatic level progression: Belongs in Phase 5
- Menu system: Overkill for current scope

**Trade-off:** Manual restart keeps Phase 4 focused on core mechanics.

---

## Risks / Trade-offs

| Risk | Mitigation |
|------|-----------|
| **Performance with many balls** | Limit maximum ball count, test with 10+ balls, optimize collision detection |
| **Ball splitting edge cases** | Handle boundary collisions during split, ensure new balls spawn in valid positions |
| **Win condition false positives** | Double-check ball count removal, ensure all balls are properly eliminated |
| **LEVEL_WIN state bugs** | Test state machine transitions, ensure proper cleanup in win state |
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
└─ config.py             (add ball size constants)
```

---

## Open Questions

1. **Minimum ball size:** What's the smallest ball size before it disappears instead of splitting?
2. **Maximum ball count:** Should we limit total balls to prevent performance issues?
3. **LEVEL_WIN state duration:** How should the win state be handled (no restart)?
4. **Ball size reduction formula:** Should balls split exactly in half, or use different ratio?
5. **Visual feedback for splitting:** Should there be particle effects or just instant split?

---

## Implementation Order (Tasks will detail)

1. **Ball Size & Splitting Logic** — Extend Ball class with size properties
2. **Ball Manager System** — Create BallManager for multi-ball tracking
3. **Splitting Collision Detection** — Rope-ball collision that triggers splitting
4. **Win Condition Logic** — Detect when all balls eliminated
5. **Game State Machine Extension** — Add LEVEL_WIN state
6. **Game Loop Integration** — Update loop for multiple balls and new states
7. **Testing & Validation** — Unit tests and multi-ball performance testing
