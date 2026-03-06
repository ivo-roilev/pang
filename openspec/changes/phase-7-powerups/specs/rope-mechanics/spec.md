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
When the anchor rope effect is active, all ropes fired SHALL attach to the ceiling upon reaching it instead of being removed. The anchored rope remains as a vertical barrier until hit by a ball. The anchor effect is permanent — it persists until replaced by another power-up or the level ends. While an anchored rope is stuck to the ceiling, the player cannot fire any new ropes until a ball destroys it.

#### Scenario: Rope anchors to ceiling
- **WHEN** a rope with anchor flag reaches the ceiling boundary
- **THEN** the rope remains in place as a static vertical barrier
- **AND** the player cannot fire a new rope until the anchored rope is destroyed by a ball

#### Scenario: Anchored rope destroyed by ball
- **WHEN** a ball collides with an anchored rope
- **THEN** the ball is destroyed (triggers splitting)
- **AND** the anchored rope is removed
- **AND** the player can fire again

#### Scenario: Anchored rope blocks all new shots
- **WHEN** an anchored rope is attached to the ceiling
- **THEN** the player cannot fire any new ropes (multi-rope does NOT apply)
- **AND** the player must wait for a ball to collide with the anchored rope

#### Scenario: All ropes during anchor effect are anchor ropes
- **WHEN** anchor rope effect is active AND player fires multiple ropes
- **THEN** every rope fired is an anchor rope
- **AND** the effect persists across all shots until replaced

#### Scenario: Anchored rope visual distinction
- **WHEN** a rope is anchored to the ceiling
- **THEN** it SHALL have a visually distinct appearance from normal ropes (gray color)
