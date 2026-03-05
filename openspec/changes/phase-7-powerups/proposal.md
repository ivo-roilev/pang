## Why

Phase 6 delivered complete visual polish with impressive firework effects. The game now feels responsive and alive with particle effects, camera shake, and color-coded threat assessment. However, gameplay depth is limited to a single rope mechanic and basic survival. Phase 7 introduces strategic power-ups that enhance player abilities, create risk/reward decisions, and add tactical depth to the core gameplay loop.

## What Changes

- **Power-Up Drops**: When balls are destroyed, they have a chance to drop collectible power-ups that enhance player abilities
- **Level-Based Unlocks**: Each power-up type becomes available starting at specific levels (multi-rope at level 3, shield at level 7, etc.)
- **Temporary Effects**: Power-ups last 5 seconds with 3x flicker warning before expiration, creating urgency
- **Non-Stacking**: Only one power-up can be active at a time, forcing strategic decisions
- **Visual Feedback**: Power-up icons, collection effects, and UI indicators for active effects

## Capabilities

### New Capabilities
- `power-up-system`: Spawning, collection, and management of temporary player enhancements
- `power-up-effects`: Temporary ability modifications (multi-rope, shield, speed boost, etc.)
- `power-up-ui`: Visual indicators for active power-ups and remaining duration
- `power-up-progression`: Level-based unlock system with spawn chance management

### Modified Capabilities
- `rope-system`: Enhanced to support multiple simultaneous ropes and special rope types (piercing, anchor)
- `player-movement`: Modified to support speed boost and temporary invincibility
- `ball-system`: Enhanced to support slow-time and freeze effects
- `game-state`: Extended to handle power-up active states and effect expiration

## Impact

- **New files**: `src/entities/power_up.py`, `src/entities/power_up_manager.py`, `src/entities/power_up_effects.py`
- **Modified files**: `src/config.py` (power-up configuration), `src/game.py` (power-up integration), `src/entities/player.py` (power-up effects), `src/entities/rope.py` (multi-rope support), `src/rendering/ui_renderer.py` (power-up indicators)
- **No breaking changes** — all existing gameplay remains functional without power-ups
- **No new dependencies** — built on existing entity and rendering systems

## Risk / Trade-offs

**[Balance complexity]** → Mitigation: Start with 4-6 well-designed power-ups, extensive playtesting, configurable spawn rates
**[Visual clutter]** → Mitigation: Clean icon design, minimal UI footprint, clear effect indicators
**[State management complexity]** → Mitigation: One power-up at a time, clear expiration rules, simple state machine
**[Performance impact]** → Mitigation: Efficient effect calculations, entity pooling, minimal per-frame overhead
