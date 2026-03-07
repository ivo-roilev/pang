## Context

Power-ups currently use a two-stage spawn model: a global level-gated roll (`POWER_UP_SPAWN_RATES`) determines whether anything drops at all, then a single weighted pick (`random.choices` with relative `spawn_weight` values) determines which type. This design has two structural problems:

1. **Adding new types dilutes existing rates.** `spawn_weight` values were tuned to sum to ~1.0. Any new type added to the pool reduces every other type's effective probability.
2. **Overall density is capped artificially.** The `POWER_UP_SPAWN_RATES` table hard-caps drops at 30%, 50%, 100% by level tier rather than letting density emerge organically from the number of unlocked types.

Additionally, the smallest balls (size level 1) drop power-ups on destruction despite never splitting — this creates excessive drop noise and rewards a player for clearing throwaway balls rather than for navigating splits.

The fix is a well-known "independent-roll" model where each unlocked type is a separate Bernoulli trial. The `spawn_weight` becomes a flat per-pop probability. Density grows naturally as more types unlock at higher levels. The `POWER_UP_SPAWN_RATES` table is removed.

## Goals / Non-Goals

**Goals:**
- Replace the global spawn roll + weighted pick with independent per-type Bernoulli rolls.
- Remove `POWER_UP_SPAWN_RATES` — level gating is purely via `unlock_level`.
- Remove the `rarity` label from config (superseded by `spawn_weight` + `unlock_level`).
- Recalibrate `spawn_weight` values so they work as absolute probabilities and produce a smooth density ramp from 0% at level 1 to ~91% at level 15.
- Rope effects: keep existing exclusion rule (don't drop if same rope mode is active).
- Timed effects: remove exclusion rule (allow refresh drops while active).
- Restrict drops to splitting balls only (`size_level > 1`).
- Remove points for collecting power-ups (except BONUS_SCORE).
- Change new unlock order so types unlock at every odd level starting at 3.

**Non-Goals:**
- Changing the power-up effect behaviours (speeds, durations, etc.).
- Changing the visual drop or collection animations.
- Rebalancing ball spawn counts per level.
- Adding any new power-up types.

## Decisions

### Decision 1: Independent Bernoulli rolls — not a normalised pool

**Chosen:** For each ball pop, iterate every unlocked type and independently call `random.random() < spawn_weight`. Collect all winners, pick the single best one.

**Why over weighted pool:** A weighted pool (`random.choices`) is a zero-sum system — every entry competes for the same single slot. Adding a new type necessarily reduces every other type's share. Independent rolls are additive: a new type adds its own probability mass without touching others. This is the correct model for a game that will continue adding power-up types.

**Alternative rejected:** Keep the pool but renormalise weights on every new type addition. Rejected because it requires coordinated re-tuning of all existing weights every time a new type is added — fragile and error-prone.

### Decision 2: Multi-winner resolution — highest `unlock_level` wins

**Chosen:** When multiple types win their independent roll, the one with the highest `unlock_level` drops. Tiebreak: lowest `spawn_weight` (rarer type takes precedence).

**Why:** Higher unlock levels imply the power-up was designed for harder stages with more balls — it is the more contextually appropriate and more powerful drop at that level. A player at level 15 who triggers both BONUS_SCORE and SHIELD deserves the SHIELD. This also ensures newly introduced types (always unlocking at a higher level) naturally surface over older ones when both roll lucky simultaneously, which supports the "new types drop more often and feel fresh" goal from the original request.

**Alternative rejected:** Drop all winners simultaneously (multiple pickups in one pop). Rejected because it was not requested and would require spawning multiple entities from the same position, complicating the existing offset logic.

### Decision 3: Remove `POWER_UP_SPAWN_RATES` entirely

**Chosen:** Delete the config key and all code that references it.

**Why:** With independent rolls and `unlock_level` gating, the density ramp is already encoded in the per-type probabilities combined with their unlock levels. An additional layer of level-tier multipliers only adds complexity without expressiveness — and it would work against the design goal of "later levels have more types, therefore more drops".

**Resulting density (P(at least one drop) = 1 − ∏(1 − pᵢ)):**

| Level | Types unlocked | P(drop) |
|---|---|---|
| 1–2 | 0 | 0% |
| 3 | 1 (BONUS_SCORE 15%) | 15% |
| 5 | 2 (+ ANCHOR_ROPE 66%) | 62% |
| 7 | 3 (+ SLOW_TIME 25%) | 72% |
| 9 | 4 (+ MULTI_ROPE 66%) | 90% |
| 11 | 5 (+ SPEED_BOOST 20%) | 92% |
| 13 | 6 (+ FREEZE 40%) | 95% |
| 15 | 7 (+ SHIELD 50%) | 98% |

### Decision 4: Rope exclusion only — timed effects can refresh-drop

**Chosen:** `_get_active_types` only blocks a rope type if the identical rope mode (MULTI_ROPE or ANCHOR_ROPE) is currently active. Timed effects are excluded from the active-type block.

**Why:** A timed effect dropping while already active simply refreshes the timer. This is already how collection works (`activate_effect` overwrites `start_time`). Blocking it would waste a drop event for no gameplay reason. Rope effects are different because there is only one rope mode at a time; collecting the active mode has no effect, so dropping it is genuinely wasteful.

### Decision 5: No score for collecting power-ups (except BONUS_SCORE)

**Chosen:** `add_power_up_score` in `ScoreManager` awards 0 for all types except BONUS_SCORE (which awards 1000).

**Why:** A power-up is a gameplay advantage, not a scoring event. Awarding points for picking up a Shield or Multi-Rope blurs the distinction between skill (shooting balls) and luck (catching drops). BONUS_SCORE is explicitly a score-granting item — its entire purpose is to award points.

**BONUS_POWER_UP_SCORE = 1000** matches `LEVEL_COMPLETION_BONUS`, giving the player a clean mental model: "a bonus score pickup is worth clearing an entire level."

### Decision 6: Splitting balls only

**Chosen:** Guard `spawn_from_ball` in `game.py` behind `hit_ball.can_split()`.

**Why:** Smallest balls (size level 1) are the end product of all splits. By the time a level is nearly cleared, the field is dominated by level-1 balls. Allowing them to drop power-ups means the player gets a burst of drops at the end of the level when they are least under threat — the "reward" is poorly timed and creates visual clutter. Restricting to splitting balls means drops happen mid-combat when bigger balls are being dismantled, which is more dramatic and more useful.

## Risks / Trade-offs

**[Risk] Drop rates feel too high at levels 5+ (ANCHOR_ROPE at 66%)**
→ Mitigation: The `spawn_weight` values are in `config.py` and trivial to tune during playtesting. The architecture does not change; only the numbers do.

**[Risk] Multi-winner resolution bias toward later-unlocking types**
→ This is intentional by design, but could feel unfair if a common type (e.g. BONUS_SCORE) is always outranked. In practice, BONUS_SCORE (unlock 3) will almost never compete with a later type that both rolled lucky simultaneously at low levels — the probability is the product of two independent chances (15% × 66% ≈ 10% at level 5).

**[Risk] Removing `POWER_UP_SCORE` breaks existing tests**
→ Mitigation: Any test asserting that collecting a non-BONUS power-up adds points must be updated. The test surface for `ScoreManager.add_power_up_score` is small and localised.

**[Risk] `rarity` field removal may break string comparisons in tests**
→ Mitigation: `grep` for `rarity` in tests before removing; update or delete affected assertions.
