## MODIFIED Requirements

### Requirement: Ball destruction triggers visual feedback
When a ball is destroyed (removed from play by rope collision), the system SHALL spawn a particle burst at the ball's position using the ball's size-based color. This applies to both smallest balls that disappear and larger balls that split — the original ball always produces a pop effect. The split mechanic itself (creating two smaller balls) remains unchanged.

#### Scenario: Smallest ball pop on destruction
- **WHEN** a size-1 ball is hit by the rope and cannot split
- **THEN** the ball SHALL be removed, and 10 particles SHALL spawn at its position in the ball's color

#### Scenario: Splitting ball pop on destruction
- **WHEN** a size-3 ball is hit by the rope
- **THEN** the original ball SHALL be removed, 10 particles SHALL spawn at its position in the size-3 color, and two new size-2 balls SHALL be created moving in opposite directions

#### Scenario: Split mechanics unchanged
- **WHEN** a ball is split by rope collision
- **THEN** the two new balls SHALL have size_level - 1, spawn at the original ball's position, and move in opposite horizontal directions with the same velocity as before Phase 6
