# Specification: Countdown Transitions

## ADDED Requirements

### Requirement: Level Countdown System
The system SHALL implement a countdown timer system before each level starts to provide player preparation time.

#### Scenario: Initial game countdown
- **WHEN** game first starts
- **THEN** system displays "Ready! 5.4.3.2.1" countdown sequence

#### Scenario: Level transition countdown
- **WHEN** player completes a level
- **THEN** system displays "You won level X! 5.4.3.2.1" countdown sequence

#### Scenario: Countdown timing
- **WHEN** countdown is active
- **THEN** each number displays for 1 second with dot notation rhythm

### Requirement: Start Signal Display
The system SHALL display a "Start" message after countdown completion before gameplay begins.

#### Scenario: Start message timing
- **WHEN** countdown completes
- **THEN** "Start" message displays for exactly 1 second

#### Scenario: Game activation
- **WHEN** "Start" message disappears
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
The system SHALL display countdown messages prominently and centered for maximum visibility.

#### Scenario: Countdown text positioning
- **WHEN** countdown numbers display
- **THEN** text is centered horizontally and vertically in playfield

#### Scenario: Text visibility
- **WHEN** countdown is active
- **THEN** text is large enough to be clearly readable during gameplay

#### Scenario: Display consistency
- **WHEN** showing different countdown messages
- **THEN** all countdown text uses consistent styling and positioning
