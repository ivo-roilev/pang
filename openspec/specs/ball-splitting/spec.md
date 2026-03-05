# Specification: Phase 4 - Ball Splitting & Win Condition

## Purpose

Phase 4 adds ball splitting mechanics and win condition. When complete, balls split into smaller balls when hit by rope, and the level completes when all balls are destroyed.

## Requirements

This section defines new capabilities introduced in Phase 4.

---

### Requirement: Balls split when rope hits non-minimum balls

When a rope collides with a ball whose radius is greater than the minimum allowed radius, the game SHALL remove the original ball and spawn exactly two child balls.

**Acceptance Criteria:**
- Original ball is removed on rope collision
- Exactly two child balls are created
- Each child ball radius is half of the original radius
- Child balls spawn at the original ball position
- Child balls have same initial upward velocity and opposite horizontal directions (gravity affects vertical over time)
- **Initial ball also follows same velocity pattern** (upward + horizontal toward center/further wall)

#### Scenario: Large ball splits into two children
- **GIVEN** a ball with radius greater than minimum radius
- **WHEN** rope collision is detected
- **THEN** the original ball is removed
- **AND** two child balls are created at the collision position
- **AND** both child balls have same initial upward velocity but opposite horizontal directions

#### Scenario: Split preserves upward motion behavior
- **GIVEN** a splittable ball is hit by rope
- **WHEN** child balls are spawned
- **THEN** both child balls have the same initial upward velocity
- **AND** the initial velocity is insufficient to hit the ceiling even after multiple consecutive splits
- **AND** gravity will affect vertical velocity over time as expected

#### Scenario: Initial ball follows velocity pattern
- **GIVEN** the game starts with initial ball
- **WHEN** the ball is created
- **THEN** the ball has same initial upward velocity and horizontal direction toward center/further wall
- **AND** gravity affects vertical velocity over time as expected

---

### Requirement: Minimum-size balls are destroyed without further split

The game SHALL enforce a minimum ball radius threshold to prevent infinite splitting.

**Acceptance Criteria:**
- A ball at or below minimum radius is removed when hit by rope
- No child balls are created for minimum-size balls
- No ball smaller than minimum radius is ever spawned

#### Scenario: Minimum-size ball disappears
- **GIVEN** a ball at minimum radius
- **WHEN** rope collision is detected
- **THEN** the ball is removed
- **AND** no new balls are created

---

### Requirement: Multiple balls are updated, rendered, and collidable

The game SHALL support multiple active balls simultaneously and process them each frame.

**Acceptance Criteria:**
- All active balls are updated every frame
- All active balls are rendered every frame
- Rope collision checks include every active ball
- A collision with one ball affects only that ball (and spawned children), not unrelated balls

#### Scenario: Rope collides with one ball among many
- **GIVEN** three active balls in the field
- **WHEN** rope collides with one ball
- **THEN** only the collided ball is removed/split
- **AND** the other balls continue normal motion

---

### Requirement: Level completes when last ball is removed

The game SHALL detect completion when no balls remain and trigger level-win behavior.

**Acceptance Criteria:**
- Win condition is checked after ball removal/splitting resolution
- Level complete state is entered when active ball count reaches zero
- Player cannot perform normal gameplay actions during transition
- A clear level completion message is shown

#### Scenario: Last ball removed triggers level complete
- **GIVEN** one remaining ball in play
- **WHEN** rope removes that ball and no children are spawned
- **THEN** game state transitions to level complete
- **AND** completion feedback is displayed

#### Scenario: Not complete while balls remain
- **GIVEN** at least one active ball remains
- **WHEN** another ball is removed or split
- **THEN** game remains in active gameplay state

---

## Phase Boundaries

Phase 4 includes:
- Ball splitting
- Minimum-size destruction behavior
- Multi-ball runtime handling
- Win condition detection

Phase 4 does not include:
- No game restart upon level completion
- Level progression system
- Scoring system
- Audio feedback
- Power-ups
- Save/load systems
