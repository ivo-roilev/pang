# Specification: Phase 4 - Ball Splitting & Win Condition (Delta Format)

## ADDED Requirements

This section defines new capabilities introduced in Phase 4.

---

### Requirement: Balls split when rope hits non-minimum balls

When a rope collides with a ball whose radius is greater than the minimum allowed radius, the game SHALL remove the original ball and spawn exactly two child balls.

**Acceptance Criteria:**
- Original ball is removed on rope collision
- Exactly two child balls are created
- Each child ball radius is half of the original radius
- Child balls spawn at the original ball position
- Child balls move horizontally in opposite directions

#### Scenario: Large ball splits into two children
- **GIVEN** a ball with radius greater than minimum radius
- **WHEN** rope collision is detected
- **THEN** the original ball is removed
- **AND** two child balls are created at the collision position
- **AND** one child has negative horizontal velocity and one has positive horizontal velocity

#### Scenario: Split preserves upward motion behavior
- **GIVEN** a splittable ball is hit by rope
- **WHEN** child balls are spawned
- **THEN** both child balls receive an initial upward velocity component consistent with current physics rules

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

### Requirement: Level progression loads next level configuration

After a level is completed, the game SHALL load the next predefined level configuration.

**Acceptance Criteria:**
- Transition from Level N to Level N+1 occurs automatically
- Next level ball setup is loaded from data/config, not hardcoded in update loop logic
- Higher levels increase challenge via count, speed, or size composition

#### Scenario: Advance from Level 1 to Level 2
- **GIVEN** Level 1 is complete
- **WHEN** transition delay finishes
- **THEN** Level 2 configuration is loaded
- **AND** gameplay resumes with Level 2 ball setup

---

## Phase Boundaries

Phase 4 includes:
- Ball splitting
- Minimum-size destruction behavior
- Multi-ball runtime handling
- Win/level completion and progression

Phase 4 does not include:
- Scoring system
- Audio feedback
- Power-ups
- Save/load systems
