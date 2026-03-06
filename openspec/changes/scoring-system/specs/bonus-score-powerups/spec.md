## ADDED Requirements

### Requirement: Bonus score power-up type
The system SHALL include a bonus score power-up type that awards instant points without duration-based effects.

#### Scenario: Bonus score power-up spawns
- **WHEN** power-up spawning system selects BONUS_SCORE type
- **THEN** a power-up entity appears with gold color and star shape
- **AND** the power-up follows normal falling physics and collection mechanics
- **AND** the power-up has the same 20×20 pixel size as other power-ups

#### Scenario: Bonus score power-up collection
- **WHEN** player collides with a bonus score power-up
- **THEN** 500 bonus points are immediately added to the player's score
- **AND** a special gold score popup appears showing the bonus points
- **AND** no duration-based effect is activated on the player
- **AND** the power-up entity is removed from the game world

#### Scenario: Bonus score does not replace active effects
- **WHEN** player collects a bonus score power-up while another power-up effect is active
- **THEN** the existing power-up effect remains active with its remaining duration
- **AND** the bonus score points are awarded immediately
- **AND** no effect replacement or interruption occurs

---

### Requirement: Bonus score power-up configuration
The system SHALL configure bonus score power-ups with appropriate spawn rates and unlock levels.

#### Scenario: Bonus score unlock level
- **WHEN** current game level is 2 or higher
- **THEN** bonus score power-ups are included in the spawn pool
- **AND** bonus score power-ups are not available at level 1

#### Scenario: Bonus score spawn weighting
- **WHEN** power-up spawn chance succeeds and bonus score is unlocked
- **THEN** bonus score has a 5% spawn weight among available power-up types
- **AND** the spawn rate is balanced to provide occasional bonus rewards
- **AND** bonus score power-ups are classified as "uncommon" rarity

#### Scenario: Bonus score visual distinction
- **WHEN** bonus score power-up is rendered
- **THEN** it displays in gold color (255, 215, 0) to indicate value
- **AND** it uses a star shape to distinguish from regular power-ups
- **AND** it maintains the same size and animation as other power-ups

---

### Requirement: Bonus score integration with scoring system
The system SHALL integrate bonus score power-ups with the existing scoring and popup systems.

#### Scenario: Bonus score triggers popup
- **WHEN** bonus score power-up is collected
- **THEN** the ScoreManager creates a score popup with bonus points
- **AND** the popup uses special gold coloring to indicate bonus nature
- **AND** the popup may include "BONUS" text for emphasis

#### Scenario: Bonus score and combo interaction
- **WHEN** bonus score power-up is collected during an active combo
- **THEN** the bonus points are awarded with the current combo multiplier applied
- **AND** the combo timer is reset to maintain combo continuity
- **AND** the popup displays the total bonus points including multiplier

#### Scenario: Bonus score statistics tracking
- **WHEN** bonus score power-up is collected
- **THEN** the event is recorded in gameplay statistics
- **AND** total bonus points earned are tracked separately from regular points
- **AND** bonus score collection count is incremented in statistics
