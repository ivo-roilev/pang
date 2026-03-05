## Why

The game is functionally complete through Phase 5 (multi-level with ball splitting, level progression, countdowns) but visually flat. All balls are identical red circles regardless of size, events like ball destruction and player death have no visual feedback beyond state changes, and level completion feels anticlimactic. Phase 6 adds "juice" — visual polish that communicates game state, rewards the player, and makes the experience feel responsive and alive.

## What Changes

- **Ball color by size level**: Balls render in a red gradient from light pink (smallest) to dark crimson (largest), giving instant visual threat assessment
- **Ball pop particles**: When any ball is destroyed (hit by rope), a burst of ~8-12 small particles spawns at the ball's position in the ball's color, then fades out quickly (~0.4s). Same particle count for all sizes — looks dramatic on small balls, subtler on large ones
- **Camera shake on player death**: When the player touches a ball, the screen shakes briefly (~0.3s, ~6px intensity, linear decay) before showing the Game Over text
- **Fireworks on level complete**: When all balls are eliminated, explosive firework bursts appear across the screen during the level complete celebration
- **Message skip by space key**: Player can press space during countdown delays (welcome intro, level countdown, level complete pause) to advance to the next message instantly without waiting. Skip is one-way — pressing space once advances exactly one message and resets the timer for that message

## Capabilities

### New Capabilities
- `particle-effects`: Particle system for ball pop bursts and firework explosions — spawning, updating, rendering, and lifetime management of visual-only particles
- `camera-shake`: Camera offset system for screen shake on impacts — intensity, duration, decay, and random displacement per frame
- `ball-visuals`: Size-based ball color gradient using shades of red — color lookup by size level, integrated into ball rendering
- `countdown-skip`: Player can advance countdown messages (welcome, level ready, level complete) by pressing space to skip delays without waiting

### Modified Capabilities
- `ball-splitting`: Ball destruction now triggers a particle burst at the destroyed ball's position (visual feedback addition — no logic change)
- `game-state`: Countdown state transitions now support instant skip via space key (input and timing logic addition — no state logic change)

## Impact

- **New files**: `src/rendering/particle_system.py`, `src/rendering/camera.py`
- **Modified files**: `src/config.py` (color gradient, particle/shake/firework config), `src/entities/ball.py` (size-based color), `src/rendering/renderer.py` (add `set_offset`/`reset_offset`), `src/rendering/pygame_renderer.py` (implement offset), `src/game.py` (wire camera, particles, fireworks into game loop)
- **No breaking changes** — all existing game logic unchanged, effects are additive
- **No new dependencies** — built on existing Pygame primitives (`draw_circle`, `draw_rect`)
