## Context

Phase 5 completed a fully playable multi-level Pang game with ball splitting, level progression, and countdown transitions. Visually, the game uses flat-colored primitives: all balls are red regardless of size, events have no visual feedback beyond state text, and transitions are instant text swaps on a black background.

The existing rendering architecture uses an abstract `Renderer` interface (`clear`, `draw_rect`, `draw_circle`, `draw_line`, `draw_text`, `present`, `should_quit`) with a `PygameRenderer` implementation. All entities call renderer methods directly. There is no camera/offset layer and no particle system.

Current file structure relevant to Phase 6:
- `src/entities/ball.py` — hardcodes `"red"` in `render()`
- `src/rendering/renderer.py` — abstract interface (7 methods)
- `src/rendering/pygame_renderer.py` — Pygame implementation with color/font caching
- `src/game.py` — main loop with state machine (`initial_welcome`, `level_countdown`, `playing`, `level_complete_pause`, `game_over`)
- `src/config.py` — all game constants in a single `CONFIG` dict + `COLORS` dict

## Goals / Non-Goals

**Goals:**
- Give the player instant visual feedback on ball size (threat level) via color
- Add satisfying particle burst when balls are destroyed (any size)
- Add screen shake on player death for impactful game-over feel
- Add victory confetti during level-complete celebration
- Keep the renderer interface stable and platform-agnostic
- Build reusable visual systems (particles, camera) that Phase 7 could leverage

**Non-Goals:**
- Scoring, lives, sound effects, or HUD changes (Phase 7)
- Animated player sprite or ball sprite sheets
- Background art, textures, or gradient fills on boundaries
- Ball trail effects or motion blur
- Persistent visual changes between levels

## Decisions

### 1. Ball Color Gradient — Config-driven red shades

**Decision:** Store a list of RGB tuples in `CONFIG["BALL_COLORS"]` indexed by size level. `Ball.render()` looks up its color by `self.size_level`. Colors cap at the highest defined entry — any size level beyond the list uses the last (darkest) color.

**Gradient:**
| Size Level | Radius | Color | RGB |
|---|---|---|---|
| 1 | 5px | Light pink | (255, 180, 180) |
| 2 | 10px | Salmon | (255, 100, 100) |
| 3 | 20px | Bright red | (255, 50, 50) |
| 4 | 40px | Deep red | (200, 0, 0) |
| 5+ | 80px+ | Dark crimson | (140, 0, 0) |

**Why shades of red:** Maintains the existing "balls are red" identity while adding instant readability. Lighter = less threatening, darker = more dangerous. All shades contrast well against the black background.

**Alternative considered:** Different hue per size (green → yellow → red). Rejected — breaks the established red-ball visual identity and could confuse color-blind players with the green ground boundary.

### 2. Particle System — Visual-only module in rendering/

**Decision:** Create `src/rendering/particle_system.py` containing a `Particle` dataclass and a `ParticleSystem` manager class. Particles are visual-only — no collision, no game logic. The system provides `spawn_burst()` for ball pops and `spawn_confetti()` for level-complete celebration.

**Particle lifecycle:**
```
spawn → update(dt) each frame → render(renderer) → remove when age > lifetime
```

**Why `rendering/` not `entities/`:** Particles have no game logic interaction. They don't collide, don't affect state, and exist purely for visual feedback. Placing them in `rendering/` keeps the `entities/` directory focused on game objects with meaningful state.

**Alternative considered:** Putting particles in `entities/` for consistency with update/render pattern. Rejected — particles are a rendering concern, and mixing them with gameplay entities would blur the separation of concerns.

### 3. Ball Pop — Uniform burst for all sizes

**Decision:** When any ball is destroyed (removed by rope collision), spawn a burst of 10 particles at the ball's position. All bursts use the same particle count and speed range. The ball's size-based color is used for the particles.

**Parameters:**
- Count: 10 particles
- Velocity: random direction, 50-150 px/s magnitude
- Lifetime: 0.4 seconds
- Particle radius: 2px (constant, all particles same tiny size)
- Gravity on particles: 200 px/s² (particles arc downward)
- Fade: particles shrink linearly to 0 radius over their lifetime

**Why uniform count:** Same burst looks dramatic on a 5px ball ("big explosion relative to size") but subtle on a 40px ball ("small sparks relative to size"). This creates natural visual scaling without extra complexity.

**Alternative considered:** Scale particle count by ball size. Rejected — adds complexity and the uniform approach already produces the right feel due to relative size differences.

### 4. Camera Shake — Renderer offset approach

**Decision:** Create `src/rendering/camera.py` with a `Camera` class that produces an (x, y) offset. Add `set_offset(x, y)` and `reset_offset()` to the abstract `Renderer` interface. `PygameRenderer` applies the offset to all draw calls internally.

**Shake algorithm:**
1. `Camera.start_shake(intensity, duration)` — begins shake
2. Each frame: `Camera.update(delta_time)` — decays intensity linearly, picks random offset within remaining intensity
3. `Camera.get_offset()` — returns current (x, y) displacement
4. Game calls `renderer.set_offset(offset_x, offset_y)` before rendering, `renderer.reset_offset()` after

**Parameters:**
- Intensity: 6 pixels max displacement
- Duration: 0.3 seconds
- Decay: linear (intensity × (1 - elapsed/duration))

**Why renderer offset:** All existing entity render code stays unchanged. The offset is applied transparently at the renderer level. This is the least invasive approach and maintains platform-agnosticism — any renderer implementation can support `set_offset`.

**Alternative considered:** Pass offset to each entity's `render()` method. Rejected — requires changing the render signature of every entity, and new entities would need to remember to apply offset. Renderer-level offset is centralized and automatic.

### 5. Fireworks — Explosive burst celebration

**Decision:** When level complete state activates, spawn firework bursts at random positions across the screen. Fireworks use bright, saturated colors and explode in all directions with realistic physics.

**Parameters:**
- Spawn pattern: Periodic bursts every 0.3 seconds, 3 simultaneous burst points
- Initial celebration: 5 simultaneous bursts at level completion
- Burst area: 100px wide clusters at random positions (150-650px x, 30-150px y)
- Particles per burst: 15-20 particles
- Explosion pattern: 60% downward, 20% upward, 20% sideways
- Velocity: 100-250 px/s with angular explosion physics
- Wobble: ±60 px/s extra chaos for natural movement
- Lifetime: 1.5 seconds (quick disappearance to avoid next level interference)
- Particle radius: 3px (sparkle-sized)
- Colors: bright firework colors [(255,0,0), (255,165,0), (255,255,0), (0,255,0), (0,0,255), (75,0,130), (128,0,128)] (rainbow spectrum)
- Gravity: 150 px/s² (stronger for realistic firework arcs)

**Why burst pattern (not continuous stream):** Fireworks should explode in dramatic bursts, not rain continuously. Periodic explosions create the "fireworks display" feel with clear visual impact and quick resolution.

### 6. Game Loop Integration — Camera and particles as top-level systems

**Decision:** `Game` owns a `Camera` instance and a `ParticleSystem` instance, initialized in `Game.init()`. The game loop calls their `update()` and `render()` methods alongside existing systems.

**Integration points:**
- Ball destroyed → `particle_system.spawn_burst(ball.position, ball_color)`
- Player death → `camera.start_shake(6, 0.3)`
- Level complete → start firework bursts during `level_complete_pause` state
- Every frame → `camera.update(dt)`, `particle_system.update(dt)`, `particle_system.render(renderer)`

**Render order:**
```
1. renderer.set_offset(camera.get_offset())
2. field.render()
3. ball_manager.render_all()
4. rope.render() (if active)
5. player.render()
6. particle_system.render()    ← new (fireworks on top of game objects)
7. renderer.reset_offset()
8. State text overlays (game over, countdown, etc.)  ← NOT affected by shake
```

**Why text after reset_offset:** State text (Game Over, countdown, level complete) should not shake — it would feel wrong and be hard to read. Only game objects shake.

## Risks / Trade-offs

**[Performance with many particles]** → Mitigation: Cap total particles at 1000. With 20 per pop and firework bursts (45 particles every 0.3s), max concurrent is well within budget. ParticleSystem removes dead particles each frame.

**[Renderer interface expansion]** → Mitigation: Only 2 new methods (`set_offset`, `reset_offset`), both trivially implementable on any platform. Default implementation could be no-op for renderers that don't support it.

**[Color readability on small balls]** → Mitigation: Size 1 balls (5px radius) use light pink (255, 180, 180) which has good contrast on black. Tested visually during exploration.

**[Camera shake feels jarring]** → Mitigation: Short duration (0.3s) and moderate intensity (6px). Linear decay ensures it settles quickly. Can tune CONFIG values without code changes.

---

## 7. Countdown Message Skip — Non-blocking skip via space key

**Decision:** During countdown delays (`initial_welcome`, `level_countdown`, `level_complete_pause` states), pressing the space key advances to the next message immediately and resets the timer for that message. Skip is **one-way only** — each space press advances exactly one message and does not allow backward navigation. Rapid presses skip multiple messages in succession.

**Implementation logic:**
- Capture space press input (`input_handler.is_shoot_pressed()`)
- On space press: increment `current_message_index` and reset the `*_start_time` timer
- On no space press: calculate elapsed time since timer start and update message index only if it represents forward progress (prevents regression to previous messages)

**Timer reset on skip:**
When space is pressed, the timer is immediately reset (`self.welcome_start_time = time.time()` or `self.countdown_start_time = time.time()`). This ensures the new message appears for its full 1-second window before auto-advancing, rather than inheriting the elapsed time from the previous message.

**Comparison of approaches:**
| Behavior | Before Skip | After Skip | 
|----------|---|---|
| Message index | Based on elapsed time | Incremented by 1, timer reset |
| Timer state | Continuous from state start | Reset to current time |
| Next frame calculation | `int(elapsed_time)` overwrites index | `int(new_elapsed)` but only applied if > current (no regression) |
| Result | Each message lasts ~1 second automatically | Each message lasts ~1 second OR skips instantly to next |

**Why prevent backward progression:** Without bounds checking, a space press followed immediately by the next frame's auto-calculation could cause the index to regress if timed between messages. The check `if calculated_index > current_index: update()` prevents any backward movement, ensuring skip is always forward.

**Why reset timer on skip:** If the timer wasn't reset, the next frame would have a very small elapsed time (~0ms), causing `int(elapsed)` to stay at the same message index. Resetting the timer gives the new message a fresh 1-second window, making the skip feel intentional and responsive.

**Affected countdown states:**
1. `initial_welcome` — skip through welcome intro messages (e.g., "Welcome!", "Get ready!", "Choose speed")
2. `level_countdown` — skip through "Ready?", numeric countdown (5, 4, 3, 2, 1), "Go!" 
3. `level_complete_pause` — skip through "Level X complete!", particle celebration, and transition to next level countdown

**Input consideration:** Space key is already mapped to `input_handler.is_shoot_pressed()` for gameplay shooting mode. During countdown states, the same input is reused for message skipping. This provides familiar control and avoids introducing new key bindings.
