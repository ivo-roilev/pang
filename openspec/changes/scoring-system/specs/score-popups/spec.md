## ADDED Requirements

### Requirement: Score popup display on ball destruction
The system SHALL display floating score text when a ball is destroyed, showing the points earned with animation.

#### Scenario: Ball destroyed creates score popup
- **WHEN** a ball is destroyed by rope collision
- **THEN** a score popup appears at the ball's position showing the points earned
- **AND** the popup text floats upward and fades out over 2 seconds
- **AND** the popup color is white (255, 255, 255)

#### Scenario: Score popup with combo multiplier
- **WHEN** a ball is destroyed while combo multiplier is active
- **THEN** the popup displays "POINTS x MULTIPLIER" format
- **AND** the total points (base × multiplier) are shown
- **AND** the popup color remains white

#### Scenario: Multiple simultaneous popups
- **WHEN** multiple balls are destroyed within a short time frame
- **THEN** each ball creates its own popup at its respective position
- **AND** popups animate independently without interfering with each other

---

### Requirement: Score popup display on power-up collection
The system SHALL display floating score text when a power-up is collected, showing collection points with distinct visual styling.

#### Scenario: Power-up collection creates gold popup
- **WHEN** player collects a regular power-up
- **THEN** a score popup appears at the power-up's position showing collection points
- **AND** the popup color is gold (255, 215, 0) to distinguish from ball destruction
- **AND** the popup follows the same animation pattern as ball popups

#### Scenario: Bonus score power-up creates special popup
- **WHEN** player collects a bonus score power-up
- **THEN** a score popup appears showing the bonus points earned
- **AND** the popup color is bright gold to indicate special reward
- **AND** the popup text may include "BONUS" prefix for emphasis

---

### Requirement: Popup animation and lifecycle
The system SHALL animate score popups with smooth movement and fading effects over their lifetime.

#### Scenario: Popup upward float animation
- **WHEN** a score popup is created
- **THEN** it moves upward with initial velocity of -50 pixels/second
- **AND** gravity affects the velocity creating a natural arc
- **AND** the popup position updates each frame based on elapsed time

#### Scenario: Popup fade out effect
- **WHEN** a score popup's age increases
- **THEN** its transparency decreases linearly over 2 seconds
- **AND** the popup becomes completely invisible at 2 seconds
- **AND** the popup is removed from the active popup list when expired

#### Scenario: Popup cleanup and performance
- **WHEN** popups expire or the game state changes
- **THEN** expired popups are removed from memory
- **AND** the total number of active popups is limited to prevent performance issues
- **AND** popup cleanup happens automatically each frame

---

### Requirement: Popup rendering integration
The system SHALL render score popups as part of the UI overlay system with proper layering and visibility.

#### Scenario: Popup rendering order
- **WHEN** rendering game elements
- **THEN** score popups are rendered after game entities but before UI text
- **AND** popups appear in front of balls and power-ups
- **AND** popups appear behind HUD elements like score display

#### Scenario: Popup text formatting
- **WHEN** rendering popup text
- **THEN** the text is centered on the popup position
- **AND** the font size is appropriate for visibility (18-24 pixels)
- **AND** the text includes only the points value and optional multiplier

#### Scenario: Popup visibility during game states
- **WHEN** game is in active gameplay state
- **THEN** score popups are visible and animate normally
- **AND** popups are automatically cleared when level completes or game ends
- **AND** no new popups are created during non-gameplay states
