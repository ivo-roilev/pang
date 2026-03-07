# particle-effects Specification

## Purpose
Defines the particle system used for visual-only effects such as ball destruction bursts and power-up collection sparks. The ParticleSystem manages particle lifecycle (spawn, update, expire) with a configurable cap on total active particles. Extracted from Phase 6 for independent reuse.
## Requirements
### Requirement: Particle system manages visual-only particles
The system SHALL provide a `ParticleSystem` class that manages a collection of `Particle` objects. Each particle has position, velocity, lifetime, age, color, and radius. The system SHALL update all particles each frame and remove particles whose age exceeds their lifetime. The system SHALL cap total active particles at 200.

#### Scenario: Particles update each frame
- **WHEN** `ParticleSystem.update(delta_time)` is called
- **THEN** each particle's position SHALL be updated by its velocity × delta_time, its age SHALL increase by delta_time, and gravity SHALL be applied to its vertical velocity

#### Scenario: Dead particles are removed
- **WHEN** a particle's age exceeds its lifetime
- **THEN** the particle SHALL be removed from the system during the next `update()` call

#### Scenario: Particle cap enforced
- **WHEN** spawning new particles would exceed 200 total active particles
- **THEN** the oldest particles SHALL be removed to make room for new ones

### Requirement: Ball pop burst on ball destruction
The system SHALL spawn a burst of 10 particles at a ball's position when that ball is destroyed (removed from play by rope collision). The particles SHALL use the destroyed ball's size-based color. Particles SHALL have random velocities in all directions with magnitude between 50 and 150 px/s, a lifetime of 0.4 seconds, an initial radius of 2px, and be affected by gravity at 200 px/s².

#### Scenario: Smallest ball destroyed spawns pop
- **WHEN** a size-1 ball is hit by the rope and destroyed (cannot split)
- **THEN** 10 particles SHALL spawn at the ball's position with the ball's color (light pink), random directions, and 0.4s lifetime

#### Scenario: Splitting ball destroyed spawns pop
- **WHEN** a size-3 ball is hit by the rope and splits into two size-2 balls
- **THEN** 10 particles SHALL spawn at the original ball's position with the size-3 ball's color (bright red), in addition to the two new balls being created

#### Scenario: Particles shrink over lifetime
- **WHEN** a particle ages from 0 to its lifetime
- **THEN** its rendered radius SHALL decrease linearly from its initial radius to 0

### Requirement: Confetti on level completion
The system SHALL spawn victory-themed confetti particles continuously during the `level_complete_pause` state. Confetti SHALL spawn at a rate of 30 particles per second across the full field width at the ceiling boundary. Each confetti particle SHALL have a random color from gold (255, 215, 0), yellow (255, 255, 0), or lime green (50, 205, 50). Confetti SHALL drift downward at 80-160 px/s with slight horizontal wobble (±30 px/s), have a lifetime of 3.0 seconds, a radius of 3px, and be affected by gravity at 50 px/s².

#### Scenario: Confetti starts on level complete
- **WHEN** the game enters `level_complete_pause` state after all balls are eliminated
- **THEN** confetti particles SHALL begin spawning across the top of the screen

#### Scenario: Confetti spawns continuously
- **WHEN** the game remains in `level_complete_pause` state
- **THEN** approximately 30 new confetti particles SHALL spawn per second at random x-positions along the ceiling boundary

#### Scenario: Confetti stops when state changes
- **WHEN** the game transitions out of `level_complete_pause` to `level_countdown`
- **THEN** no new confetti SHALL spawn, and existing confetti particles SHALL continue until their lifetime expires

### Requirement: Particles render on top of game objects
The particle system SHALL render all active particles after game entities (field, balls, rope, player) but before state text overlays (game over, countdown messages).

#### Scenario: Particle render order
- **WHEN** the game renders a frame with active particles
- **THEN** particles SHALL appear visually on top of balls, rope, and player, but below text overlays

