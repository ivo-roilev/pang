# Game Design: Pang

## Core Gameplay

The game `Pang` consists of a static field, surrounded by walls, ceiling and ground. The player moves horizontally on the ground within the walls, left-right only. There is at least one ball following the laws of the physics (gravity, no friction) bouncing within the field. If the ball hits the player - the player dies.

The player has the option to 'shoot' at the balls. The player shoots a rope that slowly extends upwards, from the point of where it was shot. The player can move independently of the rope. If the rope hits the ceiling - it disappears and the player can shoot another rope. Until then the player cannot. If the ball comes with a contact with the rope, the rope disappears and a new rope can be shot, but also the ball is split in two balls, each having half of the diameter of the previous ball, while the previous ball disappears. The new balls star moving in opposite left-righ direction, both moving up, with a predefined speep. If the ball that was hit, was already on the smallest side - it just disappears without splitting. If it was the last ball, the player wins the level and moves to a higher level.

At first level, the game starts with a single, medium-sized ball that moves slowly. Every level up, the game becomes harder, having more, bigger and/or different sized balls.

## Power-ups (Phase 7)

The game has some extras that we may implement at a later phase (Phase 7) where when a ball is hit with the rope, may drop one of two bonus chests:
a) second rope. When the player picks that chest, the user may fire two normal ropes simultaenously.
b) hooked rope. The player can fire only one rope, but when the rope hits the ceiling, it does not disappear but remain there until a ball hits it.

---

## Phase Breakdown

### Phase 1: Core Canvas & Player
**Learning:** Game loop, rendering, input handling

- Static field (walls, ceiling, ground)
- Player movement (left/right only)
- Basic rendering
- Boundary collision

**Not included:** Any balls, ropes, or game mechanics

---

### Phase 2: Physics & Hazards
**Learning:** Physics engine, collision detection

- Single ball with gravity
- Ball bounces off walls/ceiling
- Player dies on ball contact
- "Game Over" state

**Not included:** Ball splitting, ropes, levels

---

### Phase 3: Rope & Ball-Rope Interaction
**Learning:** Projectiles, state management, anchored mechanics

- Player shoots rope upward from spacebar
- Rope anchored at ground level with initial length = player height
- Rope extends upward at constant speed until reaching ceiling
- Rope-ball collision: both disappear, player can shoot again immediately
- Can't shoot while rope active (one rope maximum)
- Still just 1 ball (doesn't split yet)

**Not included:** Ball splitting, win condition

---

### Phase 4: Ball Splitting & Win Condition
**Learning:** Complex interactions, level logic

- Ball splits into 2 smaller balls
- New balls move in opposite X directions
- Smallest ball disappears (no split)
- Win when all balls gone
- Basic level progression (+1)

**Not included:** Sound, score, lives

---

### Phase 5: Sound, Scores & Lives
**Learning:** Game management, persistence

- Sound effects (hit, split, death)
- Score system (points per action)
- Lives system (e.g., 3 lives)
- Game Over when lives = 0
- Display HUD (score, level, lives)

**Not included:** Difficulty scaling

---

### Phase 6: Difficulty Scaling
**Learning:** Game balance, progression

- Level 1: 1 medium ball, slow speed
- Level 2+: More balls, varied sizes
- Faster speeds as difficulty rises
- Full game loop playable

**Not included:** Power-ups

---

### Phase 7: Power-ups (Optional)
**Learning:** Advanced state, item drops

- Random chest drop on ball hit
- Dual rope power (fire 2 at once)
- Hooked rope (stays on ceiling)
- Visual indicator of active bonus

---

## Development Principles

1. **Incremental Complexity:** Each phase adds one major concept
2. **Playable Milestones:** Every phase produces a working (if simple) game
3. **Forward Compatible:** Decisions made early don't block later phases
4. **Learning Focused:** Pace suits junior developer skill building

---

## Architectural Decisions

See [openspec/changes/phase-1-canvas-player/](openspec/changes/phase-1-canvas-player/) for detailed architecture documentation.

**Key patterns:**
- Group code by concern (entities/, physics/, rendering/)
- Separate branches per phase (phase-1, phase-2, etc.)
- Commit per logical task completion
- Unit test pure logic, manually test gameplay feel
- Platform-agnostic where possible