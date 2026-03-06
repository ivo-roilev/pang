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

### Requirement: Anchor rope persists at ceiling as barrier
When the anchor rope effect is active, the next rope fired SHALL attach to the ceiling upon reaching it instead of being removed. The anchored rope remains as a vertical barrier until hit by a ball. The anchor effect is consumed per shot — only the next rope fired becomes an anchor, then the effect ends.

#### Scenario: Rope anchors to ceiling
- **WHEN** a rope with anchor flag reaches the ceiling boundary
- **THEN** the rope remains in place as a static vertical barrier
- **AND** the player can immediately fire a new rope (normal type)

#### Scenario: Anchored rope destroyed by ball
- **WHEN** a ball collides with an anchored rope
- **THEN** the ball is destroyed (triggers splitting)
- **AND** the anchored rope is removed

#### Scenario: All ropes during anchor effect are anchor ropes
- **WHEN** anchor rope effect is active AND player fires multiple ropes
- **THEN** every rope fired is an anchor rope
- **AND** the effect persists across all shots until replaced

#### Scenario: Anchored rope visual distinction
- **WHEN** a rope is anchored to the ceiling
- **THEN** it SHALL have a visually distinct appearance from normal ropes (gray color)
