# level-management Specification

## Purpose
Defines the progressive level system where each level increases difficulty through size-based ball configurations. The LevelManager generates level content using a mathematical formula that scales ball count and size with level number. Extracted from Phase 5 for independent reuse.
## Requirements
### Requirement: Progressive Level System
The system SHALL implement a progressive level system where each level increases difficulty through size-based ball configurations.

#### Scenario: Level progression initialization
- **WHEN** game starts
- **THEN** system begins at Level 1 with 1 medium ball configuration

#### Scenario: Level advancement
- **WHEN** player completes current level by eliminating all balls
- **THEN** system advances to next level with appropriate ball configuration

#### Scenario: Unlimited progression
- **WHEN** player continues completing levels
- **THEN** system generates new levels indefinitely without artificial caps

### Requirement: Size-Based Level Configuration
The system SHALL generate level configurations based on ball size combinations rather than simple count increases.

#### Scenario: Level 1 configuration
- **WHEN** system generates Level 1
- **THEN** configuration contains 1 Medium ball positioned at field center

#### Scenario: Level 1 splitting behavior
- **WHEN** Level 1 Medium ball is hit by rope
- **THEN** it splits into 2 Small balls that disappear when hit

#### Scenario: Level 2 configuration
- **WHEN** system generates Level 2
- **THEN** configuration contains 1 Medium ball + 1 Small ball with opposite horizontal directions

#### Scenario: Level 3 configuration
- **WHEN** system generates Level 3
- **THEN** configuration contains 1 Large ball positioned at field center

#### Scenario: Progressive complexity
- **WHEN** generating subsequent levels
- **THEN** system creates varied combinations of ball sizes to provide strategic variety

### Requirement: Level State Tracking
The system SHALL track current level number and manage level-specific game state.

#### Scenario: Level number tracking
- **WHEN** player advances levels
- **THEN** system increments and stores current level number

#### Scenario: Level configuration retrieval
- **WHEN** starting new level
- **THEN** system generates appropriate ball configuration for current level number

#### Scenario: Level completion detection
- **WHEN** all balls are eliminated from playfield
- **THEN** system triggers level completion sequence

### Requirement: Ball Position Generation
The system SHALL generate appropriate starting positions for balls based on level configuration.

#### Scenario: Single ball positioning
- **WHEN** level has 1 ball
- **THEN** ball is positioned at field center horizontally

#### Scenario: Multiple ball positioning
- **WHEN** level has multiple balls
- **THEN** balls are distributed across field width with appropriate spacing

#### Scenario: Opposite direction setup for split balls
- **WHEN** a ball is split via rope collision
- **THEN** the two new smaller balls receive opposite horizontal velocities

#### Scenario: Opposite direction setup for generated balls
- **WHEN** level configuration is generated with multiple balls
- **THEN** consecutive balls recursively alternate their horizontal directions during generation
- **AND** the first (largest) ball's direction is based on its size_level parity
- **AND** each subsequent smaller ball receives the negated direction of its predecessor

Example: Level 2 generates [Medium(+1), Small(-1)] → Level 5 generates [Large(+1), Medium(-1)]

