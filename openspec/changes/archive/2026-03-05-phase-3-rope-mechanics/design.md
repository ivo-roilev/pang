# Phase 3 Design: Rope & Ball-Rope Interaction

## Context

**Current System (Phase 2):**
- Game loop with update and render phases
- Player entity with movement constraints
- Ball entity with gravity physics
- Field boundaries (walls, ceiling, ground)
- Collision system for boundary/entity interactions
- Game state machine (PLAYING, GAME_OVER)

**New Requirements:**
- Rope entity that shoots upward from player position
- Rope movement at constant velocity upward
- Rope-ball collision that destroys both
- Rope-ceiling collision that removes rope
- Input handling for "shoot" action
- State tracking to prevent shooting while rope active

**Key Architecture Principle:** Separate concerns by entity type (field, player, ball, **rope**) and system (physics, collision, rendering, input).

---

## Goals / Non-Goals

**Goals:**
- Implement rope entity with proper update/render lifecycle
- Add rope-ball and rope-ceiling collision detection
- Implement shooting state management (one rope at a time)
- Player can move while rope is active
- Responsive input feedback (rope shoots immediately on input)

**Non-Goals:**
- Multiple simultaneous ropes (Phase 7 power-up feature)
- Ball splitting on rope contact (Phase 4)
- Rope length limits (rope always extends to ceiling)
- Rope physics (gravity, bouncing) - rope moves straight up
- Scoring or feedback system for rope hits (Phase 5)

---

## Decisions

### 1. Rope Movement: Straight Line vs. Curved Path
**Decision:** Rope moves straight up at constant velocity.

**Why:** 
- Simplicity: No physics calculations needed for rope (unlike ball with gravity)
- Predictability: Straight line is more strategic for player skill
- Contrast: Different from ball physics makes the rope feel distinct

**Alternatives Considered:**
- Curved/arc rope: More realistic but adds complexity; curves determined by what physics model?
- Rope with gravity: Would pull rope downward, making it hard to reach ceiling—defeats purpose
- Rope follows mouse position: Not feasible in current input model (discrete keys only)

**Trade-off:** Rope feels less "physical" but is simpler and more playable.

---

### 2. One Rope at a Time vs. Multiple Simultaneous Ropes
**Decision:** Only one rope can be active at a time. Player must wait for rope to reach ceiling or hit ball before shooting another.

**Why:**
- Simpler state management (no rope array to track)
- Increases difficulty naturally (creates strategic timing decisions)
- Prevents rope spam and screen clutter
- Scalable to Phase 7 power-up (dual rope power becomes meaningful unlock)

**Alternatives Considered:**
- Multiple ropes allowed: Easier to hit balls but reduces difficulty; requires complex rope array management
- Rope cooldown (fire-wait-fire): Adds complexity without benefit at this phase

**Trade-off:** Less "spray-and-pray" gameplay; more strategic.

---

### 3. Rope Origin: Ground Anchor with Player Height
**Decision:** Rope is anchored at ground level (where player stands) with initial extent equal to player height.

**Why:**
- Visual metaphor: Rope appears to shoot from player's head (at ground + player_height)
- Mechanical clarity: Rope anchor is fixed at ground level, independent of player position
- Gameplay feel: Players sees rope extend from their feet to above their head initially, then continue upward
- Consistent y-coordinate: All ropes anchor at same ground level; only x-position varies with player

**Rope Position Model:**
- Anchor point: `(player.x + player.width/2, field.ground_y)`
- Initial extent: `player.height` (rope from ground to player's head)
- Each frame: extent increases by `ROPE_SPEED * delta_time`
- Rope renders from anchor upward by extent distance

**Alternatives Considered:**
- From player center at player's current position: Rope would follow player up/down with jump mechanics (not in Phase 3)
- From fixed height: Adds complexity; ground anchor is simpler

**Trade-off:** Rope origin doesn't change if player moves left/right; simplifies interaction and visual clarity.

---

### 4. Rope Visibility and Rendering
**Decision:** Rope rendered as a line from origin point to current extent.

**Why:**
- Visual clarity: Player sees exactly where rope is and how far it extends
- Simple rendering: One draw_line() call
- Feedback: Rope growing upward provides visual feedback during flight

**Alternatives Considered:**
- Thick rope (multiple lines): Looks better but requires more rendering calls
- Segmented rope: Allows for curved ropes in future; overkill for Phase 3
- Rope disappears when it hits ball: Loses visual feedback instantly

**Trade-off:** Simple line might look less polished but is clear and functional.

---

### 5. Rope Speed and Time-to-Ceiling
**Decision:** Rope speed is a configurable constant in config.py. Suggests ~800 pixels/second to reach ceiling in ~0.5-1 second.

**Why:**
- Configurable: Easy to balance gameplay feel during testing
- Consistent: Rope movement is deterministic and predictable
- Fast enough: Player feedback is responsive (not frustrating)

**Alternatives Considered:**
- Rope follows physics (accelerating): Unnecessary complexity
- Very fast rope: Too easy to hit balls; removes challenge
- Very slow rope: Feels sluggish and unresponsive

**Trade-off:** Speed is game-feel decision that requires playtesting to finalize.

---

### 6. Rope-Ball Collision Detection Algorithm
**Decision:** Single public collision function with two internal checks:
1. **Head collision**: Point-to-circle (rope tip vs. ball) using `distance² = (rope.x - ball.x)² + (rope.y_head - ball.y)² < radius²`
2. **Side collision**: Line-to-circle (rope shaft vs. ball) using `ball.left < rope.x < ball.right` with vertical overlap check

**Why:** 
- Complete: Head collision catches tip touches; side collision catches shaft passes
- Accurate: Both use precise geometric calculations (Pythagoras + interval overlap)
- Maintainable: Single public interface; implementation details hidden
- Debuggable: Two separate internal functions make collision types clear during testing

**Collision Order:**
1. Check head collision (rope tip, highest priority)
2. Check side collision (rope shaft, if head didn't hit)
3. Return true if either collision detected

**Alternatives Considered:**
- AABB only: Oversimplifies rope to box; insufficient coverage
- Head collision only: Would miss collisions when rope passes beside ball
- Side collision only: Would miss collisions when rope tip hits ball

**Trade-off:** Slightly more code than single check, but ensures reliable collision detection for both scenarios.
---

### 7. Rope State Management
**Decision:** Track rope state in Game class: `rope_active: bool` or store active Rope instance in `self.rope`.

**Why:**
- Centralized: Game class already manages state (PLAYING, GAME_OVER)
- Simple: Single boolean or object tracks all rope state
- Scalable: Easy to extend to multiple ropes in Phase 7

**Alternatives Considered:**
- Rope as optional property in Player class: Mixes concerns; player is movement-focused
- Separate RopeManager class: Overkill for single rope

**Trade-off:** Game class gets slightly larger; acceptable at this scale.

---

### 8. Rendering Layer: Rope Visibility Order
**Decision:** Player is rendered after rope, so player appears on top while overlapping rope.

**Why:**
- Character readability: Player silhouette stays clear and visually dominant
- Desired occlusion behavior: Rope can be hidden behind player while overlapping
- Rendering sequence in game loop: `field` → `ball` → `rope` → `player` (player = topmost)
- Natural reveal: Once player moves away from rope x-position, rope is fully visible again

**Alternatives Considered:**
- Render rope last: Rope always visible, but player cannot visually occlude rope
- Conditional Z-ordering based on overlap: Adds complexity; unnecessary for single rope design
- Separate rope layer manager: Overkill; simple render order sufficient

**Trade-off:** Rope can be partially hidden during overlap, but player readability and intended visual hierarchy are improved.

---

## Risks / Trade-offs

| Risk | Mitigation |
|------|-----------|
| **Rope line doesn't feel responsive** | Configure speed high enough (800+ px/s); playtest and adjust. Sprite/animation in Phase 5 will improve feel. |
| **Rope partially hidden by player during overlap** | Intentional: render order is field → ball → rope → player. Rope becomes fully visible once player no longer overlaps it. |
| **Rope-ball collision occurs "off-screen"** | Rope only travels to ceiling; ball is constrained to field. Edge cases unlikely. Test boundary conditions. |
| **Player shoots rope continuously by holding spacebar** | InputHandler should track key pressed vs. key released. Shoot only on "press" event, not "held". |
| **Rope clipping through ball** | Use AABB collision check each frame; clamping position if needed. Test with ball moving fast. |
| **Rope doesn't feel connected to player** | Render rope from player center; visual feedback that rope originates from player. Particle effects could enhance in Phase 5. |

---

## File Organization

```
src/
├─ entities/
│  ├─ field.py           (unchanged)
│  ├─ player.py          (unchanged)
│  ├─ ball.py            (unchanged)
│  └─ rope.py            ← NEW
├─ physics/
│  └─ collision.py       (extend with rope collision methods)
│     ├─ check_rope_ball_collision()      ← PUBLIC
│     ├─ _check_rope_head_collision()     ← PRIVATE (internal)
│     └─ _check_rope_side_collision()     ← PRIVATE (internal)
├─ input/
│  └─ input_handler.py   (extend with "shoot" action tracking)
├─ game.py               (extend with rope state management)
└─ config.py             (add rope constants: speed, etc.)

tests/
├─ test_collision.py     (add rope collision tests for both head and side)
├─ test_physics.py       (unchanged; rope has no physics)
└─ test_rope.py          ← NEW (rope movement and lifecycle)
```

---

## Open Questions

1. **Rope visual style:** Should rope be a solid line, a segmented chain, an animated texture, or something else? (Deferred to Phase 5 if visual polish added)
2. **Exact rope speed:** Requires playtesting to determine ideal TTL-to-ceiling for engaging gameplay
3. **Rope shooting animation:** Does player sprite change when shooting, or is it purely game state? (Deferred to Phase 5 animation)
4. **Rope cooldown feedback:** Visual/audio feedback when rope is active and player can't shoot? (Deferred to Phase 5 sound/VFX)

---

## Implementation Order (Tasks will detail)

1. **Rope Entity & Initialization** — Create Rope class, add to game, basic rendering
2. **Rope Movement** — Update rope position each frame, extend upward until ceiling
3. **Rope Ceiling Collision** — Remove rope when reaching ceiling; reset state
4. **Rope-Ball Collision Detection** — Detect collision, destroy both entities
5. **Shoot Input & State Management** — Add spacebar input for shoot, track active rope state
6. **Game Loop Integration** — Full integration of rope into update/render phases
7. **Testing & Documentation** — Unit tests and manual validation
