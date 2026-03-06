## ADDED Requirements

### Requirement: High score storage
The system SHALL maintain persistent records of player achievements.

#### Scenario: High score save
- **WHEN** player achieves a new high score for any level
- **THEN** the system saves the record to local JSON storage

#### Scenario: High score retrieval
- **WHEN** the game starts or high score screen is accessed
- **THEN** the system loads all saved high score records

#### Scenario: Multiple level records
- **WHEN** player has completed multiple levels with different scores
- **THEN** the system maintains separate high scores for each level

#### Scenario: Overall high score
- **WHEN** player achieves highest score across all levels
- **THEN** the system tracks this as the overall best score

#### Scenario: Data integrity
- **WHEN** storage file becomes corrupted or missing
- **THEN** the system creates fresh storage with default values
