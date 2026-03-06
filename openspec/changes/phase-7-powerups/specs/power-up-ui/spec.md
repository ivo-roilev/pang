## ADDED Requirements

### Requirement: Active power-up icon displayed in HUD
The UI SHALL display an icon representing the currently active power-up in the top-right corner of the screen. The icon SHALL match the power-up's color and shape. When no power-up is active, no icon is displayed.

#### Scenario: Power-up activated shows icon
- **WHEN** a power-up effect becomes active
- **THEN** the corresponding icon appears in the top-right corner of the screen

#### Scenario: Power-up expires hides icon
- **WHEN** the active power-up effect expires or is replaced
- **THEN** the icon is removed (or replaced with the new power-up's icon)

#### Scenario: No active power-up shows nothing
- **WHEN** no power-up effect is active
- **THEN** the top-right corner is empty (no power-up UI elements)

---

### Requirement: Duration timer bar shows remaining time
The UI SHALL display a horizontal bar below the active power-up icon showing the remaining duration as a proportion of total duration. The bar SHALL decrease from full to empty as time passes.

#### Scenario: Timer bar shows full duration at activation
- **WHEN** a time-based power-up is activated
- **THEN** the duration bar appears at full width

#### Scenario: Timer bar decreases over time
- **WHEN** a time-based power-up is active
- **THEN** the bar width decreases proportionally each frame
- **AND** the bar reaches zero width when the effect expires

#### Scenario: Timer bar pulses red near expiration
- **WHEN** a time-based power-up has 1.5 seconds or less remaining
- **THEN** the duration bar and power-up icon SHALL pulse with a red tint
- **AND** the icon SHALL flicker 3 times over the remaining 1.5 seconds

#### Scenario: Permanent effects show no timer bar
- **WHEN** a Multi-Rope or Anchor Rope effect is active
- **THEN** no duration timer bar is displayed (effect is permanent until replaced)

---

### Requirement: Collection effect provides visual feedback
The UI SHALL trigger a small particle burst at the power-up's position when the player collects it. The particles SHALL use the power-up's color.

#### Scenario: Collecting power-up triggers particle burst
- **WHEN** player collects a power-up entity
- **THEN** a particle burst effect is spawned at the power-up's position
- **AND** the particles match the collected power-up's color

---

### Requirement: Power-up UI renders in correct layer order
The power-up UI elements SHALL render after all game entities (field, balls, ropes, player, particles) but before text overlays (game over, countdown messages). Falling power-up entities SHALL render behind the player but in front of the field background.

#### Scenario: Render order during gameplay
- **WHEN** the game renders a frame with power-ups present
- **THEN** the render order SHALL be: field → falling power-ups → player → ropes → particles → UI overlay (icon + timer bar) → text overlays

#### Scenario: UI overlay not affected by camera shake
- **WHEN** camera shake is active AND a power-up UI indicator is displayed
- **THEN** the power-up icon and timer bar SHALL remain stable (not affected by camera offset)
