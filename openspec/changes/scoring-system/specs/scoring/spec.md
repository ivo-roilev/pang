## ADDED Requirements

### Requirement: Core scoring events
The system SHALL award points for gameplay actions and track current score.

#### Scenario: Ball destruction
- **WHEN** a ball is destroyed by rope collision
- **THEN** the system awards base points proportional to ball size

#### Scenario: Power-up collection
- **WHEN** player collects a power-up
- **THEN** the system awards collection points

#### Scenario: Level completion
- **WHEN** all balls are cleared from the field
- **THEN** the system awards level completion bonus points

#### Scenario: Combo scoring
- **WHEN** player performs scoring actions within 2 seconds of previous action
- **THEN** the system applies combo multiplier to current action points

### Requirement: Score persistence
The system SHALL save and load high scores.

#### Scenario: New high score
- **WHEN** player completes a level with score higher than previous best
- **THEN** the system saves the new high score to persistent storage

#### Scenario: Game session start
- **WHEN** the game starts
- **THEN** the system loads existing high scores from storage

### Requirement: Real-time score display
The system SHALL display the current score as a plain number in the top-right corner during gameplay. No combo multiplier or high-score indicator is shown during play.

#### Scenario: Score update
- **WHEN** player earns points
- **THEN** the system updates the score display immediately

#### Scenario: Game over score comparison
- **WHEN** the game ends (player touches a ball)
- **THEN** the game over screen shows the final score
- **AND** displays "NEW HIGH SCORE!" if the overall best was beaten, or "Best: N" with the previous best otherwise

### Requirement: Size-Based Scoring Complexity
Different ball sizes SHALL require different numbers of rope hits to eliminate completely, creating strategic depth.

#### Scenario: Hit count calculation
- **WHEN** player aims to eliminate balls
- **THEN** Level 1 ball requires 1 hit, Level 2 requires 2 hits, Level 3 requires 3 hits, Level 4+ requires 4+ hits (one hit per size tier in the chain)

#### Scenario: Strategic decision making
- **WHEN** multiple ball sizes are present
- **THEN** players can prioritize targets based on hit count requirements (larger balls cost more hits to fully eliminate)

#### Scenario: Progressive difficulty
- **WHEN** levels progress
- **THEN** ball size combinations create varying strategic challenges where larger balls represent greater scoring investment
