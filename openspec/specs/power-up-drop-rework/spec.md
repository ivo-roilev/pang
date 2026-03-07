# Specification: Power-Up Drop Rework

## Purpose

Replaces the two-stage global spawn-rate + weighted-pool drop system with independent per-type Bernoulli rolls. Each unlocked power-up type rolls on its own probability; if multiple types win, only the most advanced (highest unlock level) drops. Drops only occur from splitting balls, and collecting a power-up awards no score except for the BONUS_SCORE type.

## Requirements

---

### Requirement: Independent per-type drop rolls
Each power-up type that is unlocked for the current level SHALL be evaluated independently with its own Bernoulli trial (`random.random() < spawn_weight`) when a ball is destroyed. The outcome of one type's roll SHALL NOT affect any other type's roll.

**Acceptance Criteria:**
- Each unlocked type rolls independently with `random.random() < spawn_weight`
- A single roll failure does not affect other types
- At most one power-up spawns per ball destruction event

#### Scenario: Single type wins roll
- **WHEN** only one unlocked type's independent roll succeeds
- **THEN** that type drops from the destroyed ball

#### Scenario: No types win roll
- **WHEN** every unlocked type's independent roll fails
- **THEN** no power-up is spawned from the destroyed ball

#### Scenario: Multiple types win roll
- **WHEN** two or more unlocked types' independent rolls succeed simultaneously
- **THEN** exactly one power-up is spawned: the type with the highest `unlock_level`

#### Scenario: Multiple types win with tied unlock level
- **WHEN** two or more winning types share the same highest `unlock_level`
- **THEN** the type with the lowest `spawn_weight` (rarest) is selected

---

### Requirement: Unlock-level density ramp
Power-up types SHALL unlock at the following levels in this order, producing a natural drop-density ramp with no additional spawn-rate table:

| Type | `unlock_level` | `spawn_weight` |
|---|---|---|
| BONUS_SCORE | 3 | 0.15 |
| ANCHOR_ROPE | 5 | 0.66 |
| SLOW_TIME | 7 | 0.25 |
| MULTI_ROPE | 9 | 0.66 |
| SPEED_BOOST | 11 | 0.20 |
| FREEZE | 13 | 0.40 |
| SHIELD | 15 | 0.50 |

**Acceptance Criteria:**
- `POWER_UP_SPAWN_RATES` config key does not exist
- Each type's `unlock_level` matches the table above
- Each type's `spawn_weight` matches the table above

#### Scenario: No drops on levels 1–2
- **WHEN** a ball is destroyed on level 1 or 2
- **THEN** no power-up is spawned (zero types unlocked)

#### Scenario: First drop at level 3
- **WHEN** a ball is destroyed on level 3
- **THEN** only BONUS_SCORE is eligible and rolls at 15% probability

#### Scenario: Full pool at level 15
- **WHEN** a ball is destroyed on level 15 or higher
- **THEN** all seven types participate in independent rolls

---

### Requirement: Drops only from splitting balls
A power-up spawn attempt SHALL only occur when the destroyed ball has `size_level > 1` (i.e., `can_split()` returns True). Balls at size level 1 (the smallest) SHALL never produce a power-up drop.

**Acceptance Criteria:**
- `spawn_from_ball` is only called when `hit_ball.can_split()` is True
- No drop rolls are attempted for size_level == 1 balls

#### Scenario: Splitting ball destroyed
- **WHEN** a rope destroys a ball with size_level ≥ 2
- **THEN** the independent drop rolls are evaluated and a power-up may spawn

#### Scenario: Smallest ball destroyed
- **WHEN** a rope destroys a ball with size_level == 1
- **THEN** no drop roll is attempted and no power-up spawns

---

### Requirement: Full power-up duplicate prevention
A power-up type SHALL NOT be eligible to drop if an instance of that type is already active or uncollected on the field. This applies to all types: rope modes, timed effects, and BONUS_SCORE.

**Acceptance Criteria:**
- `_get_active_types()` returns the union of: the active rope mode (if any), all active timed-effect types, and the type of every uncollected on-field power-up
- No type present in that set can be rolled for a new drop

#### Scenario: Active MULTI_ROPE excluded
- **WHEN** MULTI_ROPE is the player's active rope mode
- **THEN** MULTI_ROPE is excluded from the drop pool for this ball

#### Scenario: Active timed effect excluded
- **WHEN** SPEED_BOOST is already active on the player
- **THEN** SPEED_BOOST is excluded from the drop pool for this ball

#### Scenario: On-field uncollected power-up excluded
- **WHEN** a SHIELD power-up is lying on the field and has not been collected
- **THEN** SHIELD is excluded from the drop pool for this ball

#### Scenario: Inactive rope type eligible
- **WHEN** ANCHOR_ROPE is not the active rope mode
- **THEN** ANCHOR_ROPE participates in the drop roll normally

---

### Requirement: No score for collecting power-ups (except BONUS_SCORE)
Collecting a power-up SHALL award 0 points for all types except BONUS_SCORE. Collecting BONUS_SCORE SHALL award `BONUS_POWER_UP_SCORE` (1000) points at the collection position.

**Acceptance Criteria:**
- `add_power_up_score` returns 0 for all non-BONUS types
- `add_power_up_score` returns 1000 and creates a gold popup for BONUS_SCORE
- No `POWER_UP_SCORE` key exists in config

#### Scenario: Collecting a non-bonus power-up
- **WHEN** the player collects MULTI_ROPE, SPEED_BOOST, SHIELD, ANCHOR_ROPE, SLOW_TIME, or FREEZE
- **THEN** no score popup appears and no points are added

#### Scenario: Collecting BONUS_SCORE
- **WHEN** the player collects a BONUS_SCORE power-up
- **THEN** a score popup appears and 1000 points are added to the player's score

---

### Requirement: Removal of POWER_UP_SPAWN_RATES config
The `POWER_UP_SPAWN_RATES` config key SHALL be removed. No code SHALL reference it. The `rarity` field SHALL be removed from every entry in `POWER_UP_TYPES`.

**Acceptance Criteria:**
- `POWER_UP_SPAWN_RATES` does not exist anywhere in the codebase
- No `rarity` field in any `POWER_UP_TYPES` entry

#### Scenario: Config is clean
- **WHEN** the game is initialised
- **THEN** no reference to `POWER_UP_SPAWN_RATES` or per-type `rarity` exists in any loaded config
