# Key Decisions & Rationale

This document captures architectural and process decisions made during project planning.

## Development Process

### Phase-Based Development
**Decision:** Implement game in 7 incremental phases

**Rationale:**
- Supports learning-focused approach (junior developer)
- Each phase adds one major concept
- Produces playable milestones for validation
- Allows revisiting earlier phases without disrupting later work

**Phases (implemented):**
1. Core Canvas & Player (rendering, input)
2. Physics & Hazards (gravity, collision)
3. Rope & Ball-Rope Interaction (projectiles)
4. Ball Splitting & Win Condition (complexity)
5. Multi-level & Variants (content depth)
6. Polish & Juice (visual enhancements)
7. Power-ups (fully implemented — see Phase Structure Evolution below)

See [GAME_DESIGN.md](GAME_DESIGN.md) for detailed phase descriptions and rationale.

---

### Terminology Consistency
**Decision:** Maintain dual glossaries as living artifacts; update on every phase

**Rationale:**
- Prevents terminology drift across 7 phases
- Separates player-focused game terms (GLOSSARY.md) from developer-focused technical terms (TECHNICAL_GLOSSARY.md)
- Catches inconsistencies between design docs, code, and game concepts
- Clarifies synonyms used in different phases
- Helps junior developer learn consistent language (both as player and developer)

**Process:**
- GLOSSARY.md: Game concepts (Ball, Rope, Hazard, etc.) explained for players
- TECHNICAL_GLOSSARY.md: Technical concepts (Entity, Collision, Physics, etc.) explained for developers
- Phase task checklists include "Update both glossaries" validation
- Pre-commit check: Are new terms documented in the appropriate glossary?

**References:** 
- [GLOSSARY.md](GLOSSARY.md) (Game terms)
- [TECHNICAL_GLOSSARY.md](TECHNICAL_GLOSSARY.md) (Technical terms)

---

### Branch Strategy
**Decision:** Cascading branches per phase

**Structure:**
```
main
 └─ phase-1
     └─ phase-2
         └─ phase-3
             └─ ...
```

**Rationale:**
- Each phase builds on previous (natural dependency)
- Clear isolation of phase work
- Changes to earlier phases trigger rebases of dependent branches
- Merge to `main` after Phase 7 completion (full game playable)

**Alternatives considered:**
- Independent branches per phase → Rejected (too much duplicate work)
- Merge each phase to main immediately → Rejected (main stays clean until complete)

---

### Commit Granularity
**Decision:** Commit per logical task completion

**Examples:**
- ✅ "Add player movement boundaries"
- ✅ "Implement ball-rope collision detection"
- ❌ "Update player.py" (too vague)
- ❌ "Fix typo" (unless critical bug)

**Rationale:**
- Git history tells story of development
- Easy to understand what changed and why
- Supports learning review (see progression)
- Reasonable commit messages are auto-generated per rule

**Alternatives considered:**
- Commit on every file save → Rejected (noisy history, hard to understand)
- Commit once per phase → Rejected (too coarse, loses detail)

---

## Code Architecture

### File Organization
**Decision:** Group by concern (not one file per class)

**Structure:**
```
src/
├─ entities/      (ball.py, player.py, rope.py, ball_manager.py, level_manager.py)
├─ physics/       (collision.py)
├─ rendering/     (renderer.py, pygame_renderer.py, camera.py, particle_system.py, ui_renderer.py)
├─ input/         (input_handler.py)
└─ game.py
```

**Rationale:**
- Encourages thinking about separation of concerns
- Scales better as complexity grows
- Easier to swap implementations (e.g., different renderers)
- Can flatten later if folders have single files

**Alternatives considered:**
- One file per class → Rejected (doesn't scale, harder to navigate)
- Start with monolith, refactor later → Rejected (builds bad habits, harder to refactor)

---

### Testing Strategy
**Decision:** Unit tests for pure logic, manual playtesting for feel

**Unit testable:**
- Physics calculations (ball split, collision math)
- Boundary checks
- Score calculations
- State transitions

**Manually validated:**
- Movement feel (too fast/slow?)
- Visual smoothness
- Game balance
- Fun factor

**Rationale:**
- Games are experiential - "does it feel right?" requires humans
- Pure logic benefits from automated tests (fast feedback)
- Focus testing effort where it provides value

**Alternatives considered:**
- Test everything → Rejected (impossible to test "fun")
- Test nothing → Rejected (misses easy bugs in logic)

---

## Technical Decisions

### Platform Agnosticism
**Decision:** Defer technology choice as late as possible (Rule 8)

**Open decisions (deferred to Phase 1 implementation):**
- Rendering: Canvas? Console? Native (SDL/Raylib)?
- Language: JavaScript? TypeScript? Python? C#?
- Coordinate system: Top-left or bottom-left origin?
- Units: Pixels? Abstract units?

**Rationale:**
- Keeps options open during planning
- Choose when we have context (after exploring requirements)
- Ensures design doesn't assume specific tech
- Supports multiple platform implementations

**Design patterns enabling flexibility:**
- Abstract `Renderer` interface
- Dependency injection (entities receive renderer, don't create it)
- Separation of game logic from platform code

---

### Entity System
**Decision:** Object-oriented entities (not full ECS)

**Pattern:**
```python
class Entity:
    def __init__(self):
        self.position = {"x": 0, "y": 0}
        self.velocity = {"x": 0, "y": 0}
        self.dimensions = {"width": 0, "height": 0}

    def update(self, delta_time): ...
    def render(self, renderer): ...
```

**Rationale:**
- Simple enough for learning
- Scales to Phase 4 complexity (multiple balls, ropes)
- Easy to refactor to ECS if needed later
- Meets Rule 10 (separate files)

**Alternatives considered:**
- Full ECS (Entity-Component-System) → Rejected (overkill for Phase 1-4)
- Procedural (no classes) → Rejected (doesn't teach OOP, harder to scale)

---

### Game Loop Pattern
**Decision:** Standard game loop (update before render)

**Structure:**
```python
def start(self):
    while self.running:
        delta_time = ...
        self.input_handler.update()
        self.update(delta_time)
        self.render()
```

**Rationale:**
- Industry-standard pattern
- Separates logic from presentation
- Smooth animation via deltaTime
- Easy to understand and debug

---

## Scope Management

### Phase 1 Scope
**In scope:**
- Field rendering, player movement, boundary collision

**Out of scope:**
- Physics, balls, ropes, sound, score, levels

**Rationale:**
- Prove core loop works before adding complexity
- Validate platform choice with minimal code
- Build foundation for all later phases

---

### Phase 7 — Power-ups (Fully Implemented)
**Original decision:** Power-ups marked as optional stretch goal

**Actual outcome:** Power-ups were fully implemented in Phase 7, including:
- 6 power-up types: Speed Boost, Shield, Multi-Rope, Anchor Rope, Slow Time, Freeze
- Stacking timed effects with independent timers
- Exclusive rope modes (Multi-Rope vs Anchor Rope)
- Power-up HUD overlay, particle effects on collection
- Level-gated unlock system and weighted random spawning

Phases 1–7 produce the complete game.

---

## Process Decisions

### Documentation
**Decision:** Document all decisions with rationale and alternatives

**Captured in:**
- This file (high-level decisions)
- OpenSpec artifacts (phase-specific details)
- GAME_DESIGN.md (gameplay decisions)
- Code comments (implementation choices)

**Rationale:**
- Learning-focused (understand *why*, not just *what*)
- Future team members (or future you) understand context
- Justifies decisions if questioned
- Supports revisiting phases (know what was tried)

---

### Merge to Main
**Decision:** Merge after Phase 7 completion (or earlier if justified)

**Rationale:**
- `main` represents "production-ready" code
- Full game playable after Phase 7
- Keeps main clean during development
- Could merge earlier for deployment/sharing

**Alternatives considered:**
- Merge each phase immediately → Rejected (main has incomplete game)
- Never merge (branches are truth) → Rejected (need stable main)

---

## Open Questions (Resolved)

All originally deferred questions have been resolved:

1. **Technology stack** ✅ — Python 3.9+ with Pygame 2.x. See [TECHNOLOGY_DECISION.md](TECHNOLOGY_DECISION.md) for full rationale.
2. **Score calculation** ✅ — Size-based points (10/20/40/80/160) with combo multiplier up to 10×, power-up bonuses, and level completion bonus. Implemented in scoring-system change.
3. **Lives system** ✅ (descoped) — Lives system was intentionally removed from scope. Single life per game; game over on ball contact. Restart by pressing any key 3 times.
4. **Difficulty curve** ✅ — Progressive ball count and size scaling per level via mathematical generation formula in LevelManager.
5. **Power-up drop rates** ✅ — Independent per-type Bernoulli rolls (power-up-drop-rework). Each unlocked type independently rolls `random.random() < spawn_weight`. Density emerges naturally from unlock count. See change notes below.

---

## Technology Stack

**Decision:** Python 3.9+ with Pygame 2.x (entry point: `src/main.py`, install: `pip install pygame`)

Full rationale, porting strategy, and alternatives considered are documented in [TECHNOLOGY_DECISION.md](TECHNOLOGY_DECISION.md).

---

## Phase Structure Evolution (Historical)

The Phase 5-7 plan changed once during development. Both versions are recorded here as history.

**Original plan (Phase 1-2 planning era):**
- Phase 5: Sound, Scores & Lives
- Phase 6: Difficulty Scaling
- Phase 7: Power-ups (Optional)

**Implemented plan (decided after Phase 3 completion):**
- Phase 5: Multi-level & Variants
- Phase 6: Polish & Juice
- Phase 7: Scoring & Progression (power-ups fully implemented, not optional)

**Why the Change:**
1. **Better Complexity Progression:** Multi-level content before visual polish creates more logical flow
2. **Content Depth First:** Adding level variants before scoring provides more gameplay variety
3. **Polish After Core Mechanics:** Visual enhancements make more sense when all game systems are complete
4. **Scoring as Final System:** Complex game management (lives, scoring, persistence) fits better as final core feature

**Impact:**
- All documentation updated to reflect new structure
- Phase 4 planning now has clearer roadmap
- Power-ups moved to future expansion category
- Better alignment with actual development progression

**Date:** March 5, 2026

---

## Change Log

- **2026-03-05:** Initial planning complete, Phase 1 proposal created
  - Expanded from 5 to 7 phases (added Phase 5: Sound/Score/Lives)
  - Defined cascading branch strategy
  - Chose group-by-concern file organization
  - Deferred all technology decisions to Phase 1 implementation
  
- **2026-03-05 (revised):** Technology decision made
  - Chose Python + Pygame for Phase 1
  - Emphasized platform-agnostic architecture
  - Documented porting strategy (web, Rust)
  - Created TECHNOLOGY_DECISION.md with full rationale
  
- **2026-03-05 (phase structure update):** Updated Phase 5-7 structure based on newer decisions
  - Phase 5: Multi-level & Variants (content depth first)
  - Phase 6: Polish & Juice (visual enhancements after core mechanics)
  - Phase 7: Scoring & Progression (complex game management as final feature)
  - Moved power-ups to future expansion category
  - Updated all documentation to reflect unified structure

- **2026-03-06 (post-playtest adjustments):** Five gameplay refinements after Phase 7 playtesting
  - **Power-up bobbing:** Bobbing animation now stops when power-up lands on ground (was floating in place)
  - **Despawn flicker:** Power-ups blink 5 times during last 1.5s before despawn (visible expiry warning)
  - **Hidden cursor:** Mouse cursor hidden over game window for cleaner visual presentation
  - **Any-key countdown skip:** Changed countdown skip from space-only to any key via new `is_any_key_pressed()` input method
  - **One power-up limit (superseded):** Originally only one power-up could exist at a time (on field or as active effect). This rule was later redesigned — see "stacking power-up system" entry below.
- **2026-03-07 (power-up-drop-rework):** Overhauled power-up drop selection model
  - **Independent per-type rolls:** Replaced the single global spawn roll + weighted `random.choices` pool with independent Bernoulli trials per unlocked type. `spawn_weight` is now an absolute per-ball probability, not a relative share. Adding new types no longer dilutes existing drop rates.
  - **Multi-winner resolution:** When multiple types win their roll, the one with the highest `unlock_level` drops (tiebreak: lowest `spawn_weight`). This ensures newer, higher-level types surface preferentially when two types roll lucky simultaneously.
  - **New unlock order (odd levels from 3):** BONUS_SCORE (3) → ANCHOR_ROPE (5) → SLOW_TIME (7) → MULTI_ROPE (9) → SPEED_BOOST (11) → FREEZE (13) → SHIELD (15). Density ramp: 0% at levels 1–2, ~15% at 3, ~62% at 5, ~72% at 7, ~90% at 9, ~92% at 11, ~95% at 13, ~98% at 15.
  - **Rope-only exclusion:** Only the active rope mode is blocked from dropping again. Timed effects can drop while already active (refreshes their timer on collection).
  - **Splitting balls only:** Smallest balls (size_level == 1) never produce drops — `can_split()` guard added before `spawn_from_ball` in `game.py`.
  - **No score for collecting power-ups:** Collecting any type except BONUS_SCORE now awards 0 points. BONUS_SCORE awards 1000 (matching level completion bonus). Power-ups are gameplay advantages, not scoring events.
  - **`POWER_UP_SPAWN_RATES` removed:** The tier-based global spawn rate table is gone. Level gating is entirely handled by per-type `unlock_level`.
  - **`rarity` field removed:** Superseded by `spawn_weight` + `unlock_level` — no longer meaningful.

- **2026-03-06 (power-up rebalance):** Three power-up changes after further playtesting
  - **Piercing Rope removed:** Eliminated entirely — overlapped conceptually with Anchor Rope, simplified rope system to one special type. Enum, config, effects, player flag, rope flag, tests all cleaned up.
  - **Multi-Rope permanent:** Duration changed from 5.0s to None (no time-based expiry). Effect persists until replaced by collecting a different power-up.
  - **Anchor Rope permanent:** Was already duration=None but flag was consumed per shot (one-use). Now the anchor_rope flag persists — every rope fired while the effect is active is an anchor rope, until replaced by another power-up.
  - **Unlock levels shifted:** Anchor Rope 11→9, Slow Time 13→11, Freeze 15→13 to fill the gap left by Piercing Rope removal.
- **2026-03-06 (game restart system):** Added in-game restart from game over state
  - **Restart mechanic:** Press any key 3 times within 2 seconds during game over to restart (prevents accidental restarts)
  - **Full state reset:** `restart_game()` resets level manager, balls, power-ups, player position/state, ropes, camera shake, particles, and returns to initial welcome screen
  - **Game over update loop:** New `update_game_over()` method tracks key press count with a 2-second rolling timeout window
- **2026-03-06 (stacking power-up system):** Overhauled power-up architecture to allow simultaneous effects
  - **Multiple field items:** Removed the all-or-nothing one-at-a-time spawn guard; different types of power-ups can now coexist on the field and as active effects. Per-type uniqueness is enforced — the same type cannot spawn while already on the field (falling or resting) or active as an effect.
  - **Effect stacking:** Timed effects (Speed Boost, Shield, Slow Time, Freeze) stack independently — each maintains its own timer. All can be active at once. The old single-effect rule is removed.
  - **Rope effects remain exclusive:** Multi-Rope and Anchor Rope are still mutually exclusive. Collecting one replaces the other; the removed rope's entity-side modifications are cleaned up immediately.
  - **Slow Time duration:** Changed from 5.0s to 10.0s — more impactful and clearly distinguishable from Speed Boost/Shield at 5.0s.
  - **can_shoot_rope() (initial fix):** Added mode-aware rope slot counting. Single-rope mode (`max_ropes == 1`): all active ropes block firing. Multi-rope mode (`max_ropes > 1`): only non-anchored rising ropes count. Note: because Multi-Rope and Anchor Rope are mutually exclusive, Multi-Rope ropes are never anchored in practice (they disappear at the ceiling like normal ropes); the branch is a correct no-op for that case.
  - **Manager rewrite:** `PowerUpManager` replaced single-effect state with dual-category state: `rope_effect` (permanent rope mode) + `timed_effects` dict (per-type timers). Expiry API changed to `get_and_clear_expired_effects()` — game.py removes entity effects per type instead of a blanket `remove_all`.
  - **Stacked HUD:** `UIRenderer` now renders one row per active effect — rope icon at top (no timer bar, permanent), timed effects below each with their own progress bars and independent flicker warnings.
- **2026-03-06 (anchor rope multi-fire bug fix):** Corrected a regression in `can_shoot_rope()` that allowed the player to fire unlimited anchor ropes.
  - **Root cause:** The anchored-rope exclusion (`not r.anchored`) was applied unconditionally in the in-flight count. Multi-Rope ropes never anchor (they disappear at the ceiling like normal ropes), so the exclusion is a no-op for that mode. But Anchor Rope ropes do anchor (`is_anchor=True` at creation), and with `max_ropes=1` the single rope sticking to the ceiling dropped the count to 0 — permitting a second shot.
  - **Fix:** `can_shoot_rope()` now gates the anchored-rope exclusion on `max_ropes > 1`. When `max_ropes == 1` (default or Anchor Rope mode) all active ropes — rising or ceiling-anchored — count toward the limit. When `max_ropes > 1` (Multi-Rope mode) non-anchored rising ropes count; since Multi-Rope ropes never anchor, this is equivalent to counting all active ropes.
  - **Tests updated:** `test_anchored_rope_does_not_block_new_shots` (wrong for single-rope mode) replaced with two explicit tests: `test_anchored_rope_blocks_shot_in_single_rope_mode` and `test_anchored_rope_does_not_block_new_shots_in_multi_rope_mode`.
- **2026-03-06 (shield single-use mechanic):** Changed Shield from passive timer-based invincibility to a single-use hit absorber.
  - **Change:** When a ball hits the shielded player the shield is consumed immediately — even if the 5-second timer has not expired. The player then flashes 3 times (0.9 s total, configurable via `SHIELD_FLASH_COUNT` / `SHIELD_FLASH_DURATION` in config) as a visual grace period before becoming mortal again.
  - **Why:** A time-only shield felt passive and anti-climactic. A hit-absorbing shield creates a memorable moment ("that was close!") and is tactically interesting — you know you have one safe ball contact, not just a brief window.
  - **Flash mechanic:** During the flash grace period the player is still invincible (to prevent being immediately killed when a ball is right on top of them when the shield pops). The flash alternates the player's visibility at `SHIELD_FLASH_COUNT` cycles over `SHIELD_FLASH_DURATION` seconds.
  - **Implementation:** `game._consume_shield()` calls `power_up_manager.force_expire_effect(SHIELD)` (removes from timed_effects without touching the expiry queue) then `PowerUpEffects.remove_effect(SHIELD, ...)` (sets `is_invincible=False`) then starts `player.shield_flash_active=True`. `_remove_shield` also resets flash state so level resets/restarts are always clean.
  - **Config additions:** `SHIELD_FLASH_COUNT=3`, `SHIELD_FLASH_DURATION=0.9`.
- **2026-03-07 (contradiction analysis resolved):** Resolved 3 cross-document contradictions found during Phase 1–2 review. `CONTRADICTION_ANALYSIS.md` folded into this change log and deleted.
  - **Finding 1 — Player-ball collision algorithm (HIGH, fixed):** `copilot-instructions.md` incorrectly described player-ball collision as "AABB". Actual implementation in `src/physics/collision.py` uses circle-rectangle detection (finds closest point on player rectangle to ball center, checks distance < ball radius). Fixed: updated `copilot-instructions.md` to say "circle-rectangle collision". *Prevention:* Always verify documentation terms against actual implementation; "AABB" is the simpler reference algorithm, not what was chosen.
  - **Finding 2 — Ceiling behavior terminology (MEDIUM, no code change needed):** `design.md` called the ceiling a "hard limit", while `spec.md` and `tasks.md` described it as "gravity-bound behavior". Both are correct — they describe the same physics mechanism from different perspectives (implementation framing vs. physics framing). No contradiction exists; both descriptions are accurate. *Prevention:* When a concept has multiple valid framings, note both in the glossary or a comment to prevent future confusion.
  - **Finding 3 — Ball rendering (LOW, no action):** All three sources (design.md, spec.md, tasks.md) consistently described ball rendering as a red circle using `draw_circle()`. Implementation matches. No changes required.
