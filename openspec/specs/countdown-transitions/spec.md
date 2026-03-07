# countdown-transitions Specification

## Purpose
Defines the countdown and transition message system used between game states. Covers the initial welcome sequence ("Ready?" / "Start!") shown on launch, level countdown messages between levels, and level complete pause messages. Extracted from Phase 5 for independent reuse.
## Requirements
### Requirement: Welcoming Message System
The system SHALL display a welcoming message sequence when the game first starts, separate from level countdowns.

#### Scenario: Initial welcome display
- **WHEN** game first launches
- **THEN** system displays "Welcome to Pang!" message for 1 second

#### Scenario: Welcome to countdown transition
- **WHEN** welcome message completes
- **THEN** system completes initial sequence as "Welcome to Pang!, Copyright (C) 2026 Ivo Roylev, 3, 2"

#### Scenario: Welcome message timing
- **WHEN** welcome messages are displayed
- **THEN** each message displays for exactly 1 second

#### Scenario: Welcome message positioning
- **WHEN** welcome messages display
- **THEN** text is centered using same positioning as GAME OVER message with cyan color

### Requirement: Level Countdown System
The system SHALL implement a countdown timer system before each level starts to provide player preparation time.

#### Scenario: Initial game countdown
- **WHEN** game first starts
- **THEN** system displays "Welcome to Pang!, Copyright (C) 2026 Ivo Roylev, 3, 2" before entering the level-start countdown

#### Scenario: Level transition countdown
- **WHEN** player completes a level
- **THEN** system displays "You won level X!" briefly, then displays "Ready?, Start!" before gameplay resumes

#### Scenario: Countdown timing
- **WHEN** countdown is active
- **THEN** each number displays for 1 second with dot notation rhythm

### Requirement: Start Signal Display
The system SHALL display a "Start!" message after countdown completion before gameplay begins.

#### Scenario: Start message timing
- **WHEN** countdown completes
- **THEN** "Start!" message displays for exactly 1 second

#### Scenario: Game activation
- **WHEN** "Start!" message disappears
- **THEN** game becomes playable and player input is accepted

#### Scenario: Visual feedback
- **WHEN** countdown and start sequence completes
- **THEN** transition is smooth without jarring state changes

### Requirement: Countdown State Management
The system SHALL manage countdown as distinct game states with proper input control.

#### Scenario: Countdown state activation
- **WHEN** level transition begins
- **THEN** game enters countdown state and player input is disabled

#### Scenario: Countdown progression
- **WHEN** in countdown state
- **THEN** system updates display each second but blocks gameplay actions

#### Scenario: State transition completion
- **WHEN** countdown and start sequence finish
- **THEN** system transitions to playing state and enables player input

### Requirement: Level Completion Integration
The system SHALL integrate countdown transitions with level completion detection.

#### Scenario: Level win trigger
- **WHEN** win condition is detected
- **THEN** system displays level complete message briefly before starting countdown

#### Scenario: Progression feedback
- **WHEN** showing level complete message
- **THEN** system displays current level number in completion message

#### Scenario: Seamless transition
- **WHEN** moving from level complete to countdown
- **THEN** transition maintains game state consistency

### Requirement: Countdown Display Positioning
The system SHALL display countdown messages prominently and centered using the same positioning as GAME OVER message.

#### Scenario: Countdown text positioning
- **WHEN** countdown numbers display
- **THEN** text is centered horizontally and vertically in playfield using GAME OVER message positioning

#### Scenario: Text visibility
- **WHEN** countdown is active
- **THEN** text is large enough to be clearly readable during gameplay

#### Scenario: Display consistency
- **WHEN** showing different countdown messages
- **THEN** all countdown text uses consistent styling and positioning matching GAME OVER message

#### Scenario: No level label overlay during countdown
- **WHEN** level-start countdown messages display
- **THEN** system shows only the countdown text (no separate "Level X" text above it)

### Requirement: Game Movement Pause During Countdown
The system SHALL pause all game movement during countdown sequences and resume only after all text disappears.

#### Scenario: Movement pause during countdown
- **WHEN** countdown is active
- **THEN** all balls and player movement are paused

#### Scenario: Movement pause during start message
- **WHEN** "Start!" message is displayed
- **THEN** all game movement remains paused

#### Scenario: Movement resume after countdown
- **WHEN** countdown and start sequence complete
- **THEN** game movement resumes and gameplay begins

