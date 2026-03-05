## ADDED Requirements

### Requirement: Power-up entities spawn from destroyed balls
The system SHALL create a power-up entity at the position of a destroyed ball when the random spawn chance succeeds. The power-up SHALL fall downward under gravity and auto-despawn after 10 seconds if not collected.

#### Scenario: Power-up spawns on ball destruction
- **WHEN** a ball is destroyed by rope collision AND the spawn chance roll succeeds
- **THEN** a power-up entity is created at the destroyed ball's position
- **AND** the power-up type is selected by weighted random from unlocked types

#### Scenario: Power-up falls with gravity
- **WHEN** a power-up entity exists in the game world
- **THEN** it SHALL move downward each frame using gravity acceleration
- **AND** it SHALL stop at the ground boundary (no penetration)

#### Scenario: Power-up despawns after timeout
- **WHEN** a power-up has existed for 10 seconds without being collected
- **THEN** it SHALL be removed from the game world

#### Scenario: No power-up spawns when chance fails
- **WHEN** a ball is destroyed AND the spawn chance roll fails
- **THEN** no power-up entity is created

---

### Requirement: Player collects power-ups on contact
The player SHALL collect a power-up when the player's collision bounds overlap with the power-up's collision bounds. Collection SHALL immediately activate the power-up's effect and remove the power-up entity from the game world.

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
Each power-up type SHALL have a unique color and shape to allow players to identify the type before collection. Power-ups SHALL be rendered at 20×20 pixels.

#### Scenario: Different power-up types are visually distinguishable
- **WHEN** multiple power-up types are present on screen
- **THEN** each type has a distinct color and geometric shape
- **AND** players can differentiate types at a glance

#### Scenario: Power-up size is consistent
- **WHEN** any power-up entity is rendered
- **THEN** it SHALL be displayed at 20×20 pixels regardless of type
