## Why

The game is functionally complete through Phase 5 (multi-level with ball splitting, level progression, countdowns) but visually flat. All balls are identical red circles regardless of size, events like ball destruction and player death have no visual feedback beyond state changes, and level completion feels anticlimactic. Phase 6 adds "juice" — visual polish that communicates game state, rewards the player, and makes the experience feel responsive and alive.

## What Changes

- **Ball color by size level**: Balls render in a red gradient from light pink (smallest) to dark crimson (largest), giving instant visual threat assessment
- **Ball pop particles**: When any ball is destroyed (hit by rope), a burst of ~8-12 small particles spawns at the ball's position in the ball's color, then fades out quickly (~0.4s). Same particle count for all sizes — looks dramatic on small balls, subtler on large ones
- **Camera shake on player death**: When the player touches a ball, the screen shakes briefly (~0.3s, ~6px intensity, linear decay) before showing the Game Over text
- **Confetti on level complete**: When all balls are eliminated, victory-themed confetti (golds, yellows, greens) spawns across the top of the screen and drifts downward during the level complete celebration

## Capabilities

### New Capabilities
- `particle-effects`: Particle system for ball pop bursts and confetti rain — spawning, updating, rendering, and lifetime management of visual-only particles
- `camera-shake`: Camera offset system for screen shake on impacts — intensity, duration, decay, and random displacement per frame
- `ball-visuals`: Size-based ball color gradient using shades of red — color lookup by size level, integrated into ball rendering

### Modified Capabilities
- `ball-splitting`: Ball destruction now triggers a particle burst at the destroyed ball's position (visual feedback addition — no logic change)

## Impact

- **New files**: `src/rendering/particle_system.py`, `src/rendering/camera.py`
- **Modified files**: `src/config.py` (color gradient, particle/shake/confetti config), `src/entities/ball.py` (size-based color), `src/rendering/renderer.py` (add `set_offset`/`reset_offset`), `src/rendering/pygame_renderer.py` (implement offset), `src/game.py` (wire camera, particles, confetti into game loop)
- **No breaking changes** — all existing game logic unchanged, effects are additive
- **No new dependencies** — built on existing Pygame primitives (`draw_circle`, `draw_rect`)
