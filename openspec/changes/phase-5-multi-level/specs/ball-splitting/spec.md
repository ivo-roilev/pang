# Specification: Ball Splitting - Phase 5 Extensions

## MODIFIED Requirements

### Requirement: Balls split when rope hits non-minimum balls
When a rope collides with a ball whose size tier is greater than the minimum allowed tier, the game SHALL remove the original ball and spawn exactly two child balls of the next smaller size tier.

**Acceptance Criteria:**
- Original ball is removed on rope collision
- Exactly two child balls are created
- Each child ball size tier is one level smaller than the original
- Child balls spawn at the original ball position
- Child balls have same initial upward velocity and opposite horizontal directions (gravity affects vertical over time)
- **Initial ball also follows same velocity pattern** (upward + horizontal toward center/further wall)

#### Scenario: Extra Large ball splits into Large children
- **GIVEN** an Extra Large ball
- **WHEN** rope collision is detected
- **THEN** the original ball is removed
- **AND** two Large balls are created at the collision position
- **AND** both Large balls have same initial upward velocity but opposite horizontal directions

#### Scenario: Large ball splits into Medium children
- **GIVEN** a Large ball
- **WHEN** rope collision is detected
- **THEN** the original ball is removed
- **AND** two Medium balls are created at the collision position
- **AND** both Medium balls have same initial upward velocity but opposite horizontal directions

#### Scenario: Medium ball splits into Small children
- **GIVEN** a Medium ball
- **WHEN** rope collision is detected
- **THEN** the original ball is removed
- **AND** two Small balls are created at the collision position
- **AND** both Small balls have same initial upward velocity but opposite horizontal directions

#### Scenario: Small ball splits into Extra Small children
- **GIVEN** a Small ball
- **WHEN** rope collision is detected
- **THEN** the original ball is removed
- **AND** two Extra Small balls are created at the collision position
- **AND** both Extra Small balls have same initial upward velocity but opposite horizontal directions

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
The game SHALL enforce a minimum ball size tier threshold to prevent infinite splitting.

**Acceptance Criteria:**
- A ball at minimum size tier (Extra Small) is removed when hit by rope
- No child balls are created for minimum-size tier balls
- No ball smaller than minimum size tier is ever spawned

#### Scenario: Extra Small ball disappears
- **GIVEN** an Extra Small ball
- **WHEN** rope collision is detected
- **THEN** the ball is removed
- **AND** no new balls are created

---

### Requirement: Level completes when last ball is removed
The game SHALL detect completion when no balls remain and trigger level progression behavior.

**Acceptance Criteria:**
- Win condition is checked after ball removal/splitting resolution
- Level progression sequence is initiated when active ball count reaches zero
- Player cannot perform normal gameplay actions during transition
- A clear level completion message is shown before countdown

#### Scenario: Last ball removed triggers level progression
- **GIVEN** one remaining ball in play
- **WHEN** rope removes that ball and no children are spawned
- **THEN** active ball count reaches zero
- **AND** level completion message displays
- **AND** countdown sequence begins for next level
