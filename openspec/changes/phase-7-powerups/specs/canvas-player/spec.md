## ADDED Requirements

### Requirement: Player has power-up state management
The player entity SHALL track whether a power-up effect is currently active, including the effect type and remaining duration. The player SHALL expose methods for applying and removing power-up effects.

#### Scenario: Player starts with no active power-up
- **WHEN** the game begins or a new level starts
- **THEN** the player has no active power-up effect
- **AND** all movement and collision behaviors are default

#### Scenario: Power-up effect modifies player attributes
- **WHEN** a power-up effect is applied to the player
- **THEN** the relevant player attributes are modified (speed, invincibility, rope count)
- **AND** the modifications persist until the effect is removed

#### Scenario: Power-up removal restores original attributes
- **WHEN** a power-up effect expires or is replaced
- **THEN** all modified attributes return to their original values

---

### Requirement: Player speed modifier supports temporary changes
The player entity SHALL support a speed multiplier that can be temporarily modified by power-up effects. The base speed from config SHALL be multiplied by this modifier each frame.

#### Scenario: Default speed multiplier is 1.0
- **WHEN** no speed-modifying power-up is active
- **THEN** the player moves at base speed (CONFIG PLAYER_SPEED × 1.0)

#### Scenario: Speed boost sets multiplier to 1.5
- **WHEN** speed boost power-up is active
- **THEN** the player moves at 150% speed (CONFIG PLAYER_SPEED × 1.5)

---

### Requirement: Player shield state prevents death on ball collision
The player entity SHALL support a shield state that prevents game over when colliding with balls. When shielded, ball-player collisions are detected but do not trigger death.

#### Scenario: Shielded player survives ball contact
- **WHEN** player has shield effect active AND touches a ball
- **THEN** the collision is detected but game over is NOT triggered

#### Scenario: Shield visual feedback
- **WHEN** shield effect is active
- **THEN** the player entity renders with a visible shield indicator (aura or bubble)
