## Why

The current power-up drop model uses a single global spawn roll followed by a weighted random pick from the unlocked pool. Adding a new power-up type silently shrinks every other type's effective drop rate (relative weights dilute), and the overall density at higher levels is capped by the global spawn rate table rather than emerging naturally from the number of unlocked types. The system also treats all balls equally — the smallest balls that vanish on hit reward the same drop chance as a large splitting ball, which feels wrong and creates noise on levels where tiny balls dominate.

## What Changes

- **BREAKING**: `spawn_weight` meaning changes from a relative weight (input to `random.choices`) to an **absolute per-ball probability** (independent Bernoulli roll, `random.random() < spawn_weight`).
- **BREAKING**: `POWER_UP_SPAWN_RATES` config key is removed. Level density is now governed entirely by `unlock_level` - new types unlock at every odd level starting at 3, giving a natural 7-step density ramp.
- **BREAKING**: `rarity` field removed from each power-up type config entry — it is superseded by `spawn_weight` + `unlock_level`.
- Power-ups are rolled **independently for every unlocked type** per ball pop. If multiple types win, the one with the highest `unlock_level` drops (tiebreak: lowest `spawn_weight`).
- Power-ups **only drop from splitting balls** (`size_level > 1`). Smallest balls that disappear on hit never drop power-ups.
- **New unlock order** (odd levels, 3 onward): BONUS_SCORE → ANCHOR_ROPE → SLOW_TIME → MULTI_ROPE → SPEED_BOOST → FREEZE → SHIELD.
- **New per-type `spawn_weight` values** calibrated as absolute probabilities, increasing with unlock level so later types drop more frequently:

  | Type | `unlock_level` | `spawn_weight` |
  |---|---|---|
  | BONUS_SCORE | 3 | 0.15 |
  | ANCHOR_ROPE | 5 | 0.66 |
  | SLOW_TIME | 7 | 0.25 |
  | MULTI_ROPE | 9 | 0.66 |
  | SPEED_BOOST | 11 | 0.20 |
  | FREEZE | 13 | 0.40 |
  | SHIELD | 15 | 0.50 |

- Collecting a power-up **no longer awards points** — except BONUS_SCORE, which awards `BONUS_POWER_UP_SCORE` (1000 points, matching the level completion bonus).
- Exclusion rule narrowed: only rope effects (MULTI_ROPE, ANCHOR_ROPE) are blocked from dropping if the **same** rope mode is already active. Timed effects can drop even while active (refreshes the timer on collection).

## Capabilities

### New Capabilities

- `power-up-drop-rework`: Independent per-type drop rolls with unlock-level-gated density ramp, splitting-ball-only constraint, rarity-free config, and rope-exclusivity-only duplication guard.

### Modified Capabilities

- None — no existing `openspec/specs/` spec covers power-up drop selection logic; this is new behaviour.

## Impact

- `src/config.py`: Remove `POWER_UP_SPAWN_RATES`, remove `rarity` from each type entry, update `unlock_level` and `spawn_weight` for all types, update `BONUS_POWER_UP_SCORE` to 1000, remove `POWER_UP_SCORE` (or set to 0).
- `src/entities/power_up_manager.py`: Replace `_roll_spawn_chance` + `_select_power_up_type` with `_roll_all_types` returning the single winner (multi-winner resolution included). Narrow `_get_active_types` to rope effects only.
- `src/game.py`: Guard `spawn_from_ball` call behind `hit_ball.can_split()`. Remove or no-op `add_power_up_score` for non-BONUS_SCORE types.
- `src/entities/score_manager.py`: `add_power_up_score` only awards points for BONUS_SCORE type.
- Tests: Update affected unit tests for new drop logic, scoring, and exclusion rules.
