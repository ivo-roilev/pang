## 1. Config Changes

- [ ] 1.1 Remove `POWER_UP_SPAWN_RATES` key from `CONFIG` in `src/config.py`
- [ ] 1.2 Remove `rarity` field from every entry in `POWER_UP_TYPES`
- [ ] 1.3 Update `unlock_level` for each type: BONUS_SCORE→3, ANCHOR_ROPE→5, SLOW_TIME→7, MULTI_ROPE→9, SPEED_BOOST→11, FREEZE→13, SHIELD→15
- [ ] 1.4 Update `spawn_weight` for each type: BONUS_SCORE→0.15, ANCHOR_ROPE→0.66, SLOW_TIME→0.25, MULTI_ROPE→0.66, SPEED_BOOST→0.20, FREEZE→0.40, SHIELD→0.50
- [ ] 1.5 Set `BONUS_POWER_UP_SCORE` to 1000 and remove `POWER_UP_SCORE` key

## 2. PowerUpManager — Drop Logic Rewrite

- [ ] 2.1 Delete `_roll_spawn_chance` method
- [ ] 2.2 Delete `_select_power_up_type` method
- [ ] 2.3 Implement `_roll_all_types` method: iterate every unlocked type, run independent `random.random() < spawn_weight` roll for each eligible type, return single winner using multi-winner resolution (highest `unlock_level`, tiebreak lowest `spawn_weight`), or `None` if no winners
- [ ] 2.4 Update `spawn_from_ball` to call `_roll_all_types` instead of the two removed methods
- [ ] 2.5 Narrow `_get_active_types` to return only active rope types (MULTI_ROPE, ANCHOR_ROPE) — remove timed effects and on-field entities from exclusion set

## 3. game.py — Splitting Ball Guard

- [ ] 3.1 In `handle_rope_ball_collision_with_ball`, wrap the `spawn_from_ball` call with `if hit_ball.can_split():` guard

## 4. ScoreManager — Power-Up Score Change

- [ ] 4.1 In `score_manager.py`, update `add_power_up_score` so it only awards `BONUS_POWER_UP_SCORE` (1000) for BONUS_SCORE type and returns 0 for all other types with no popup created
- [ ] 4.2 Remove `self.power_up_score` attribute (was 50 pts for any type)

## 5. Tests

- [ ] 5.1 Update or replace tests for `_roll_spawn_chance` / `_select_power_up_type` (now deleted) with tests for `_roll_all_types`
- [ ] 5.2 Add test: no drop when all rolls fail
- [ ] 5.3 Add test: single winner drops correctly
- [ ] 5.4 Add test: multi-winner resolves to highest `unlock_level`
- [ ] 5.5 Add test: multi-winner tiebreak resolves to lowest `spawn_weight`
- [ ] 5.6 Add test: active rope type excluded; active timed type not excluded
- [ ] 5.7 Add test: size level 1 ball never triggers drop roll
- [ ] 5.8 Add test: size level 2+ ball does trigger drop roll
- [ ] 5.9 Update `add_power_up_score` tests — non-BONUS types award 0, BONUS_SCORE awards 1000
- [ ] 5.10 Grep for `rarity` and `POWER_UP_SPAWN_RATES` references in tests; remove or update any found

## 6. Validation

- [ ] 6.1 Run full test suite (`python -m unittest discover tests/`) — all tests pass
- [ ] 6.2 Manual playtest at level 1–2 — confirm no drops
- [ ] 6.3 Manual playtest at level 3 — confirm BONUS_SCORE only, ~15% drop rate
- [ ] 6.4 Manual playtest at level 9+ — confirm frequent drops, rope types dominant, new types surface
- [ ] 6.5 Confirm smallest (level 1) balls never drop power-ups during playtest
- [ ] 6.6 Confirm BONUS_SCORE shows score popup; other types show no popup on collection
- [ ] 6.7 Update DECISIONS.md with the independent-roll architecture decision
- [ ] 6.8 All new game terms documented in GLOSSARY.md (if any new terms introduced)
- [ ] 6.9 All new technical terms documented in TECHNICAL_GLOSSARY.md (if any introduced)
