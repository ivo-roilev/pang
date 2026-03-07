# camera-shake Specification

## Purpose
Defines the camera shake effect triggered on player-ball collision. The Camera class manages a screen offset that is applied during rendering to simulate impact feedback. Shake intensity and duration are configurable. Extracted from Phase 6 for independent reuse.
## Requirements
### Requirement: Camera provides screen offset for shake effects
The system SHALL provide a `Camera` class that manages a screen offset (x, y) for visual shake effects. The camera SHALL have a `start_shake(intensity, duration)` method, an `update(delta_time)` method, and a `get_offset()` method that returns the current displacement.

#### Scenario: Camera at rest
- **WHEN** no shake has been triggered
- **THEN** `Camera.get_offset()` SHALL return (0, 0)

#### Scenario: Shake produces random displacement
- **WHEN** `Camera.start_shake(6, 0.3)` is called and `update(delta_time)` is called each frame
- **THEN** `get_offset()` SHALL return random (x, y) values within the current intensity range, with intensity decaying linearly from 6 to 0 over 0.3 seconds

#### Scenario: Shake ends after duration
- **WHEN** the shake duration has fully elapsed
- **THEN** `get_offset()` SHALL return (0, 0) and the camera SHALL be at rest

### Requirement: Renderer supports screen offset
The abstract `Renderer` interface SHALL provide `set_offset(x, y)` and `reset_offset()` methods. When an offset is active, all draw operations (`draw_rect`, `draw_circle`, `draw_line`) SHALL apply the offset to their coordinates. `draw_text` SHALL NOT be affected by the offset. `reset_offset()` SHALL clear the offset to (0, 0).

#### Scenario: Offset applies to draw_rect
- **WHEN** `set_offset(3, -2)` is active and `draw_rect(100, 200, 40, 60, color)` is called
- **THEN** the rectangle SHALL be drawn at screen position (103, 198)

#### Scenario: Offset applies to draw_circle
- **WHEN** `set_offset(3, -2)` is active and `draw_circle(100, 200, 15, color)` is called
- **THEN** the circle SHALL be drawn at screen position (103, 198)

#### Scenario: Offset does not apply to draw_text
- **WHEN** `set_offset(3, -2)` is active and `draw_text("GAME OVER", 400, 300)` is called
- **THEN** the text SHALL be drawn at screen position (400, 300) — unaffected by offset

#### Scenario: Reset offset clears displacement
- **WHEN** `reset_offset()` is called after an active offset
- **THEN** all subsequent draw operations SHALL use original coordinates without displacement

### Requirement: Camera shake triggers on player death
The game SHALL trigger a camera shake when the player collides with a ball (game over condition). The shake SHALL use an intensity of 6 pixels and a duration of 0.3 seconds.

#### Scenario: Player touches ball triggers shake
- **WHEN** the player collides with a ball during the `playing` state
- **THEN** the camera SHALL begin shaking with intensity 6 and duration 0.3 before transitioning to `game_over` state

#### Scenario: Game over text is not shaken
- **WHEN** the camera is shaking and the game over text is displayed
- **THEN** the "GAME OVER" text SHALL remain stable at screen center, not affected by camera shake

