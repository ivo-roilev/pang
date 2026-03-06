## ADDED Requirements

### Requirement: Ball speed modifier supports slow time effect
The ball entity SHALL support a speed multiplier that can be temporarily set by the slow time power-up. When active, both horizontal velocity and the effective gravity acceleration SHALL be scaled by the multiplier.

#### Scenario: Default speed multiplier is 1.0
- **WHEN** no slow time effect is active
- **THEN** balls move at their normal velocity and gravity values

#### Scenario: Slow time sets multiplier to 0.25
- **WHEN** slow time power-up is active
- **THEN** all balls move at 25% of their normal horizontal velocity
- **AND** gravity effect on balls is scaled to 25%
- **AND** ball trajectories remain physically correct (just slower)

#### Scenario: Slow time expires and speed restores
- **WHEN** slow time effect duration reaches 0
- **THEN** all ball speeds return to their normal values immediately

---

### Requirement: Ball freeze state stops all movement
The ball entity SHALL support a freeze state that sets all velocities to zero and stores the pre-freeze velocities for restoration. Frozen balls SHALL display a visual ice effect.

#### Scenario: Freeze stops all ball movement
- **WHEN** freeze power-up is activated
- **THEN** all balls' velocities are set to zero
- **AND** pre-freeze velocities are stored for later restoration

#### Scenario: Frozen balls display ice visual
- **WHEN** a ball is in frozen state
- **THEN** the ball renders with an ice crystal overlay or tint
- **AND** the visual is distinct from normal ball rendering

#### Scenario: Freeze expires and movement resumes
- **WHEN** freeze effect duration reaches 0
- **THEN** all balls' velocities are restored to their pre-freeze values
- **AND** the ice visual effect is removed
- **AND** balls continue from their frozen positions with original momentum
