## ADDED Requirements

### Requirement: Power-up entities spawn from destroyed balls
The system SHALL create a power-up entity at the position of a destroyed ball when the random spawn chance succeeds. The power-up SHALL fall downward under gravity and auto-despawn after 10 seconds if not collected.

#### Scenario: Power-up spawns on ball destruction
- **WHEN** a ball is destroyed by rope collision AND the spawn chance roll succeeds
- **THEN** a power-up entity is created at the destroyed ball's position with a slight random horizontal offset (±10px)
- **AND** the power-up type is selected by weighted random from unlocked types

#### Scenario: Power-up falls with gravity
- **WHEN** a power-up entity exists in the game world
- **THEN** it SHALL move downward each frame using gravity acceleration (CONFIG `POWER_UP_GRAVITY`)
- **AND** it SHALL stop at the ground boundary (velocity set to 0, no bounce, no penetration)

#### Scenario: Power-up despawns after timeout
- **WHEN** a power-up has existed for 10 seconds (CONFIG `POWER_UP_LIFETIME`) without being collected
- **THEN** it SHALL be removed from the game world

#### Scenario: Power-up flickers before despawn
- **WHEN** a power-up's remaining lifetime falls below the `POWER_UP_EXPIRY_WARNING` threshold (1.5 seconds)
- **THEN** the power-up SHALL blink 5 times over the warning period (alternating visible and invisible)
- **AND** each blink divides evenly into the warning duration (0.3 seconds per blink cycle)
- **AND** the power-up is visible during the first half and invisible during the second half of each cycle

#### Scenario: No power-up spawns when chance fails
- **WHEN** a ball is destroyed AND the spawn chance roll fails
- **THEN** no power-up entity is created

#### Scenario: Only one power-up at a time
- **WHEN** a ball is destroyed AND a power-up entity already exists on the field (falling or on ground) OR a power-up effect is currently active on the player
- **THEN** no new power-up entity SHALL be created regardless of spawn chance
- **AND** the next power-up can only spawn after the existing one is collected, despawns, or the active effect expires

---

### Requirement: Player collects power-ups on contact
The player SHALL collect a power-up when the player's collision bounds overlap with the power-up's collision bounds. Collection uses AABB (rectangle-rectangle) collision detection since both player and power-up are rectangular. Collection SHALL immediately activate the power-up's effect and remove the power-up entity from the game world.

#### Scenario: Player walks into power-up
- **WHEN** player collision bounds overlap with a power-up entity
- **THEN** the power-up is removed from the game world
- **AND** the power-up's effect is immediately activated
- **AND** a visual collection effect (particle burst) is triggered

#### Scenario: Power-up replaces active effect
- **WHEN** player collects a power-up while another power-up effect is already active
- **THEN** the current effect is immediately removed
- **AND** the new effect is activated with a fresh duration timer

---

### Requirement: Power-ups have distinct visual appearance per type
Each power-up type SHALL have a unique color and shape to allow players to identify the type before collection. Power-ups SHALL be rendered at 20×20 pixels (CONFIG `POWER_UP_SIZE`). Power-ups SHALL render between the field and the player in the layer order (field → power-ups → player → ropes → particles → UI → text).

#### Scenario: Different power-up types are visually distinguishable
- **WHEN** multiple power-up types are present on screen
- **THEN** each type has a distinct color and geometric shape
- **AND** players can differentiate types at a glance

#### Scenario: Shape-to-type mapping is consistent
- **WHEN** power-ups are rendered
- **THEN** the shape assignments SHALL be: star = Multi-Rope, circle = Speed Boost, shield = Shield, triangle = Piercing Rope, anchor = Anchor Rope, clock = Slow Time, snowflake = Freeze

#### Scenario: Power-up size is consistent
- **WHEN** any power-up entity is rendered
- **THEN** it SHALL be displayed at 20×20 pixels regardless of type

---

### Requirement: Power-up entity has defined attributes and interface
The PowerUp entity SHALL have the following attributes: `x`, `y` (position), `type` (PowerUpType enum), `velocity_y` (falling speed, gravity-affected), `lifetime` (10-second countdown), `collected` (boolean flag), and `spawn_time` (creation timestamp). The entity SHALL expose `update(delta_time)`, `render(renderer)`, `collect()`, and `is_expired()` methods.

#### Scenario: PowerUp entity created with correct attributes
- **WHEN** a new PowerUp entity is created at position (100, 200) with type MULTI_ROPE
- **THEN** it SHALL have x=100, y=200, type=MULTI_ROPE, velocity_y=0, lifetime=10.0, collected=False

#### Scenario: is_expired returns true after lifetime
- **WHEN** a power-up's age exceeds its lifetime value (10 seconds)
- **THEN** `is_expired()` SHALL return True

#### Scenario: collect marks entity as collected
- **WHEN** `collect()` is called on a power-up entity
- **THEN** `collected` SHALL be set to True

---

### Requirement: Power-ups have bobbing animation while falling
Power-up entities SHALL display a gentle floating/bobbing motion (sinusoidal vertical oscillation) overlaid on their gravity-based falling movement. The oscillation uses CONFIG `POWER_UP_BOB_AMPLITUDE` (3px) and `POWER_UP_BOB_FREQUENCY` (2.0 Hz). This makes power-ups visually distinct from other game elements and signals interactivity.

#### Scenario: Power-up bobs while falling
- **WHEN** a power-up is falling under gravity
- **THEN** its rendered position SHALL oscillate vertically using `offset_y = amplitude * sin(time * frequency * 2π)`
- **AND** the oscillation SHALL not affect collision detection (only visual)

#### Scenario: Bobbing stops on ground
- **WHEN** a power-up reaches the ground and stops falling (`on_ground` is True)
- **THEN** the bobbing animation SHALL stop (bob offset is 0)
- **AND** the power-up renders at its actual ground position without oscillation
