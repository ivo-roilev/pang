# Game Design: Pang

## Core Gameplay

The game `Pang` consists of a static field, surrounded by walls, ceiling and ground. The player moves horizontally on the ground within the walls, left-right only. There is at least one ball following the laws of the physics (gravity, no friction) bouncing within the field. If the ball hits the player - the player dies.

The player has the option to 'shoot' at the balls. The player shoots a rope that slowly extends upwards, from the point of where it was shot. The player can move independently of the rope. If the rope hits the ceiling - it disappears and the player can shoot another rope. Until then the player cannot. If the ball comes with a contact with the rope, the rope disappears and a new rope can be shot, but also the ball is split in two balls, each having half of the diameter of the previous ball, while the previous ball disappears. The new balls star moving in opposite left-righ direction, both moving up, with a predefined speep. If the ball that was hit, was already on the smallest side - it just disappears without splitting. If it was the last ball, the player wins the level and moves to a higher level.

At first level, the game starts with a single, medium-sized ball that moves slowly. Every level up, the game becomes harder, having more, bigger and/or different sized balls.

## Power-ups

Power-ups drop from destroyed balls as collectible items that fall with gravity. The player must move to collect them before they auto-despawn (10 seconds). Multiple power-ups of different types can exist on the field and be active simultaneously, but the same type cannot spawn again while an instance of it is already on the field or active as an effect. **All power-ups are removed when a level ends; the player starts each new level in a standard state with no active effects.** Power-ups bob gently while falling but rest still on the ground, and flicker 5 times in the last 1.5 seconds before despawning.

Six power-up types unlock progressively through levels:
- **Bonus Score** (level 3): Instantly awards 1000 points — no duration
- **Anchor Rope** (level 5): Every rope fired stays at the ceiling until a ball hits it — permanent until replaced or level ends
- **Slow Time** (level 7): Balls move at 25% speed
- **Multi-Rope** (level 9): Shoot up to 3 ropes simultaneously — permanent until replaced
- **Speed Boost** (level 11): 50% faster movement
- **Freeze** (level 13): Balls stop completely for 3 seconds
- **Shield** (level 15): Single-use invincibility — absorbs one ball hit, then the player flashes 3 times as a grace period before becoming mortal again. The shield is consumed on impact even if the timer has not expired.

Each unlocked type rolls independently on every splitting-ball destruction using its own probability (`spawn_weight`). No drops occur on levels 1–2; density grows as more types unlock. Any type already active as an effect or uncollected on the field is excluded from the drop pool — this covers active rope modes, active timed effects, and on-field uncollected power-ups of the same type. Timed effect durations: Speed Boost lasts 5 seconds, Shield has a 5-second window but is consumed on first hit, Slow Time lasts 10 seconds, Freeze lasts 3 seconds. Rope effects have no timer. Each timed effect flickers independently in its last 1.5 seconds.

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
- "Game Over" state with restart (press any key 3× to restart)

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
- All balls (including initial) have same initial upward velocity and opposite horizontal directions
- Gravity affects vertical velocity over time as expected
- Smallest ball disappears (no split)
- Win when all balls gone
- No automatic progression (Phase 5)

**Not included:** Sound, score, lives

---

### Phase 5: Multi-level & Variants
**Learning:** Content design, level progression

- Progressive level system with size-based progression (Level 1: 1 Medium ball, Level 2: 1 Medium + 1 Small, Level 3: 1 Large ball, Level 4: 1 Large + 1 Small, etc.)
- Multi-tier ball size system: Each ball splits into 2 smaller balls (from extra-large down through large, medium, small, to extra-small), smallest balls disappear when hit
- Consecutive balls move in opposite horizontal directions
- Countdown system for level transitions: "Ready! 5.4.3.2.1" → "Start" → (1 sec) → Game
- Level completion flow: "You won level X! 5.4.3.2.1" → "Start" → (1 sec) → Next level

**Not included:** Visual polish, scoring system, level selection menu

**Phase 6 Considerations:** Visual indicators for different ball sizes (colors/patterns) will be evaluated during polish phase

---

### Phase 6: Polish & Juice
**Learning:** Visual enhancement, game feel

- Visual effects (particles, animations)
- Smooth transitions and feedback
- Enhanced visual indicators
- Screen shake on impacts
- Improved visual hierarchy
- Countdown skip: Player can press any key during welcome intro, level countdown, and level complete pause to advance to the next message instantly (skips delays, one-way only)
- Mouse cursor hidden over the game window

**Not included:** Scoring or progression systems

---

### Phase 7: Power-Ups
**Learning:** Effect systems, manager orchestration, progressive unlocks

- Seven power-up types: Bonus Score, Anchor Rope, Slow Time, Multi-Rope, Speed Boost, Freeze, Shield
- Power-ups drop from destroyed balls, fall with gravity, auto-despawn after 10 seconds
- **Effect stacking:** Speed Boost, Shield, Slow Time, and Freeze stack independently — each has its own timer and they coexist without interfering. Rope effects (Multi-Rope, Anchor Rope) are mutually exclusive — collecting one rope type replaces the other
- Level-based unlocks: Bonus Score (level 3), Anchor Rope (level 5), Slow Time (level 7), Multi-Rope (level 9), Speed Boost (level 11), Freeze (level 13), Shield (level 15)
- Multi-Rope and Anchor Rope are permanent until replaced by another power-up or the level ends
- **Rope slot rules:** Multi-Rope and Anchor Rope are mutually exclusive modes with different slot behaviours. Multi-Rope raises the rope limit to 3; all ropes behave like the standard rope — they extend upward and disappear when they hit the ceiling. Anchor Rope keeps the single-rope limit; fired ropes stick to the ceiling instead of disappearing and hold their slot until a ball destroys them, preventing the player from firing again until then.
- **Independent drop rolls:** Each unlocked type rolls its own independent probability (`spawn_weight`) on every splitting-ball destruction. No drops on levels 1–2; density grows naturally as more types unlock. Smallest balls (size_level 1) never drop power-ups.
- **Full duplicate prevention:** Any type already active as an effect or uncollected on the field is excluded from the drop pool for that ball — this covers active rope modes, active timed effects, and on-field uncollected power-ups of the same type.
- **Score popups:** Dynamic text size and duration based on score value (0.5s-1.2s), no plus symbols, clear on level end
- **Scoring System:** Simple point-based scoring without combo multipliers. Points awarded for ball destruction (based on size), level completion (1000 pts bonus), and BONUS_SCORE power-up collection (1000 pts). All other power-up types grant no score. High score tracking for individual levels and overall best performance.
- **Bonus Score Power-ups:** Special gold star-shaped power-ups that award 1000 points instantly upon collection. Unlocks at level 3.
- Expiration warning: icon/timer flicker in last 1.5 seconds
- Power-Up UI: active icon, duration timer bar, collection particle burst
- Rope enhancements: multiple simultaneous ropes, anchoring
- Ball effect states: slow (25% speed) and freeze (complete stop)

**Not included:** Lives system, sound effects, persistence

---

## Development Principles

1. **Incremental Complexity:** Each phase adds one major concept
2. **Playable Milestones:** Every phase produces a working (if simple) game
3. **Forward Compatible:** Decisions made early don't block later phases
4. **Learning Focused:** Pace suits junior developer skill building

---

## Architectural Decisions

See [openspec/changes/phase-1-canvas-player/](../openspec/changes/phase-1-canvas-player/) for detailed architecture documentation.

**Key patterns:**
- Group code by concern (entities/, physics/, rendering/)
- Separate branches per phase (phase-1, phase-2, etc.)
- Commit per logical task completion
- Unit test pure logic, manually test gameplay feel
- Platform-agnostic where possible