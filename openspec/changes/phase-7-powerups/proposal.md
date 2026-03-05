## Why

Phase 6 delivered visual polish with particle effects, camera shake, and color-coded ball threats. Gameplay is solid but limited — the player has only a single rope mechanic and basic survival strategy. Phase 7 introduces collectible power-ups that drop from destroyed balls, adding strategic depth through temporary ability enhancements. Power-ups create risk/reward decisions (collect vs. reposition), progressive discovery (level-based unlocks), and exciting tactical moments that reward skilled play.

## What Changes

- **Power-Up Entity System**: Collectible power-up items that spawn from destroyed balls, fall with gravity, and auto-despawn after 10 seconds if not collected
- **Seven Power-Up Types**: Multi-Rope, Speed Boost, Shield, Piercing Rope, Anchor Rope, Slow Time, and Freeze — each with distinct gameplay effects and visual identity
- **Level-Based Unlocks**: Power-up types unlock progressively (Multi-Rope at level 3, Shield at level 7, Freeze at level 15), giving players new tools as difficulty increases
- **Temporary Effects System**: Power-ups last 5 seconds with a 3× flicker warning before expiration; only one power-up active at a time (non-stacking)
- **Spawn Chance Scaling**: Base spawn rate increases with level (15% at levels 1–2, up to 30% at level 9+), with rarity tiers controlling type distribution
- **Power-Up UI**: Active power-up icon indicator, duration timer bar, collection particle burst, and expiration warning effects
- **Rope Enhancements**: Support for multiple simultaneous ropes, piercing ropes that pass through balls, and anchor ropes that persist on the ceiling
- **Ball Effect States**: Balls can be slowed (25% speed) or frozen (complete stop) by power-up effects

## Capabilities

### New Capabilities
- `power-up-system`: Core power-up entity — spawning from ball destruction, gravity-based falling, lifetime management, collection via player collision, and despawn logic
- `power-up-effects`: Seven temporary ability modifications applied to player, rope, and ball systems — multi-rope, speed boost, shield, piercing rope, anchor rope, slow time, and freeze
- `power-up-manager`: Orchestrates power-up lifecycle — level-based unlock tracking, spawn chance calculation, active effect management, expiration timers, and non-stacking rules
- `power-up-ui`: Visual indicators for active power-ups — icon display, duration timer bar, collection effects, and expiration flicker warning

### Modified Capabilities
- `rope-mechanics`: Enhanced to support multiple simultaneous ropes (multi-rope effect) and special rope behaviors (piercing through balls, anchoring to ceiling)
- `canvas-player`: Player entity gains power-up state management — effect application/removal, shield invincibility, speed boost modifier, and visual feedback for active effects
- `physics-hazards`: Ball entities gain speed modification support (slow time at 25%) and freeze state (complete stop) with corresponding visual effects

## Impact

- **New files**: `src/entities/power_up.py`, `src/entities/power_up_manager.py`, `src/entities/power_up_effects.py`, `src/rendering/ui_renderer.py`
- **Modified files**: `src/config.py` (power-up configuration), `src/game.py` (power-up integration into game loop), `src/entities/player.py` (power-up state and effects), `src/entities/rope.py` (multi-rope and special rope types), `src/entities/ball.py` (slow/freeze states)
- **No breaking changes** — all existing gameplay remains functional; power-ups are additive
- **No new dependencies** — built entirely on existing entity, physics, and rendering systems
