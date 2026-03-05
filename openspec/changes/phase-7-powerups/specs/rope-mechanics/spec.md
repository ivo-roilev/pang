## ADDED Requirements

### Requirement: Rope system supports multiple simultaneous ropes
When the multi-rope power-up effect is active, the rope system SHALL allow up to 3 ropes to exist simultaneously. Each shoot input creates a new rope regardless of existing active ropes.

#### Scenario: Multiple ropes in flight with multi-rope effect
- **WHEN** multi-rope effect is active AND player presses shoot
- **THEN** a new rope is created at the player's current position
- **AND** existing ropes continue their flight unaffected
- **AND** up to 3 ropes can coexist

#### Scenario: Fourth rope blocked at maximum
- **WHEN** multi-rope effect is active AND 3 ropes are already in flight
- **THEN** shoot input is ignored until a rope completes

#### Scenario: Ropes managed as list instead of single reference
- **WHEN** multi-rope capability is enabled
- **THEN** the game tracks ropes in a list structure
- **AND** each rope updates and renders independently

---

### Requirement: Piercing rope continues through ball collisions
When the piercing rope effect is active, the rope SHALL NOT be removed on ball collision. Instead, it destroys each ball it contacts and continues traveling upward until reaching the ceiling.

#### Scenario: Piercing rope destroys ball and continues
- **WHEN** a rope with piercing flag collides with a ball
- **THEN** the ball is destroyed (triggers splitting)
- **AND** the rope remains active and continues upward

#### Scenario: Piercing rope destroys multiple balls in path
- **WHEN** a piercing rope passes through multiple balls during its flight
- **THEN** each ball is destroyed on contact
- **AND** the rope reaches the ceiling before being removed

---

### Requirement: Anchor rope persists at ceiling as barrier
When the anchor rope effect is active, the rope SHALL attach to the ceiling upon reaching it instead of being removed. The anchored rope remains as a vertical barrier until hit by a ball.

#### Scenario: Rope anchors to ceiling
- **WHEN** a rope with anchor flag reaches the ceiling boundary
- **THEN** the rope remains in place as a static vertical barrier
- **AND** the player can immediately fire a new rope (normal type)

#### Scenario: Anchored rope destroyed by ball
- **WHEN** a ball collides with an anchored rope
- **THEN** the ball is destroyed (triggers splitting)
- **AND** the anchored rope is removed

#### Scenario: Anchored rope visual distinction
- **WHEN** a rope is anchored to the ceiling
- **THEN** it SHALL have a visually distinct appearance from normal ropes
