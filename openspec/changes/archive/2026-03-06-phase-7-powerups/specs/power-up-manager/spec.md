## ADDED Requirements

### Requirement: Power-up manager tracks spawn eligibility by level
The power-up manager SHALL maintain a registry of which power-up types are unlocked based on the current game level. Only unlocked types can be selected during spawn.

#### Scenario: No power-ups spawn before level 3
- **WHEN** current level is 1 or 2
- **THEN** no power-up types are unlocked
- **AND** ball destruction never produces power-up drops

#### Scenario: Power-up types unlock at specified levels
- **WHEN** current level reaches a power-up type's unlock threshold
- **THEN** that type becomes available in the spawn pool
- **AND** remains available for all subsequent levels

#### Scenario: Unlock levels are correct
- **WHEN** checking unlock thresholds
- **THEN** Multi-Rope unlocks at level 3, Speed Boost at level 5, Shield at level 7, Anchor Rope at level 9, Slow Time at level 11, Freeze at level 13

---

### Requirement: Spawn chance scales with level
The power-up manager SHALL calculate spawn probability based on the current level range. Higher levels have higher spawn chances to compensate for increased difficulty.

#### Scenario: Level 1–2 spawn rate
- **WHEN** current level is 1 or 2
- **THEN** spawn chance is 0% per ball destroyed (no bonuses on lower levels)

#### Scenario: Level 3–5 spawn rate
- **WHEN** current level is 3, 4, or 5
- **THEN** spawn chance is 30% per ball destroyed

#### Scenario: Level 6–8 spawn rate
- **WHEN** current level is 6, 7, or 8
- **THEN** spawn chance is 50% per ball destroyed (every second ball drops a bonus)

#### Scenario: Level 9+ spawn rate
- **WHEN** current level is 9 or higher
- **THEN** spawn chance is 100% per ball destroyed (bonus galore!)

---

### Requirement: Power-up type selection uses weighted rarity
When a power-up spawn is triggered, the type SHALL be selected by weighted random from currently unlocked types based on their rarity percentages.

#### Scenario: Only unlocked types can be selected
- **WHEN** a power-up spawn is triggered at level 5
- **THEN** only Multi-Rope (40%) and Speed Boost (30%) are in the selection pool
- **AND** their weights are renormalized to sum to 100%

#### Scenario: Rarity weights determine frequency
- **WHEN** many power-ups spawn over time at a level with all types unlocked
- **THEN** Common types (Multi-Rope 40%, Speed Boost 30%) appear most frequently
- **AND** Ultra-Rare types (Freeze 0.1%) appear extremely rarely

---

### Requirement: Only one power-up effect active at a time
The power-up manager SHALL enforce that at most one power-up effect is active. Collecting a new power-up immediately deactivates the current effect before activating the new one.

#### Scenario: Collecting power-up with no active effect
- **WHEN** player collects a power-up AND no effect is currently active
- **THEN** the new effect is activated with its full duration

#### Scenario: Collecting power-up replaces active effect
- **WHEN** player collects a power-up AND another effect is currently active
- **THEN** the current effect is cleanly removed (state restored)
- **AND** the new effect is activated with its full duration

#### Scenario: Ball destruction attempts to spawn duplicate power-up
- **WHEN** a power-up spawn is attempted AND the same type is already active (on field or as effect)
- **THEN** the manager SHALL re-roll up to 3 times to select a different available power-up type
- **AND** if no different type is available after 3 attempts, the spawn SHALL be skipped

#### Scenario: Power-up spawn succeeds with different type
- **WHEN** a power-up spawn is attempted AND the same type is already active
- **THEN** the manager SHALL successfully select and spawn a different available power-up type
- **AND** the newly spawned power-up SHALL be added to the game world

---

### Requirement: Active effect expires after duration
The power-up manager SHALL track the remaining duration of the active effect and remove it when the timer reaches zero. Effect removal SHALL cleanly restore all modified entity states.

#### Scenario: Time-based effect expires naturally
- **WHEN** a time-based power-up's duration countdown reaches 0
- **THEN** the effect is removed
- **AND** all modified entity attributes are restored to their original values

#### Scenario: Permanent effects persist until replaced
- **WHEN** a Multi-Rope or Anchor Rope effect is active (permanent, no time-based expiry)
- **THEN** the effect persists until the player collects a different power-up
- **AND** all ropes fired while Anchor Rope is active are anchor ropes

### Requirement: Power-up manager has defined attributes and interface
The PowerUpManager SHALL maintain the following state: `active_power_up` (currently active PowerUpType or None), `active_duration_remaining` (seconds until current effect expires), `power_ups` (list of PowerUp entities currently in the game world), and `unlocked_types` (set of PowerUpType available at current level). The manager SHALL expose `update(delta_time)`, `spawn_from_ball(ball_position, level)`, `collect_power_up(power_up)`, `get_spawn_chance(level)`, and `is_type_unlocked(power_type, level)` methods.

#### Scenario: Manager created with empty state
- **WHEN** a new PowerUpManager is created
- **THEN** active_power_up SHALL be None, power_ups list SHALL be empty, and unlocked_types SHALL be empty

#### Scenario: Manager update processes all power-ups
- **WHEN** `update(delta_time)` is called each frame
- **THEN** the manager SHALL update all power-up entity positions, check for player collection, remove expired power-ups, and count down active effect duration

---

### Requirement: Power-up manager integrates with game systems
The PowerUpManager SHALL integrate with ball destruction (spawn trigger), player collision (collection), the effects system (activation/removal), and the UI renderer (active status reporting).

#### Scenario: Ball destruction triggers spawn check
- **WHEN** a ball is destroyed by rope collision
- **THEN** game.py SHALL call `power_up_manager.spawn_from_ball(ball_position, current_level)`

#### Scenario: Manager provides active status for UI
- **WHEN** the UI renderer queries current power-up status
- **THEN** the manager SHALL provide the active power-up type (or None) and remaining duration

---

### Requirement: Power-ups and effects cleared on level completion and game over
When a level is completed or the player dies, ALL power-up entities, active effects, and ropes SHALL be immediately cleared so they don't linger visually during the victory screen, game over screen, or next-level countdown.

#### Scenario: Level completion clears all power-up state
- **WHEN** all balls are destroyed and the level is complete
- **THEN** all uncollected power-up entities are removed from the field
- **AND** any active power-up effect is deactivated and entity states are restored
- **AND** all ropes (including anchored ropes) are removed

#### Scenario: Game over clears all power-up state
- **WHEN** the player is hit by a ball and dies
- **THEN** all uncollected power-up entities are removed
- **AND** any active power-up effect is deactivated and entity states are restored
- **AND** all ropes are removed
