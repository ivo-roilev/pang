## 1. Ball Color Gradient

- [x] 1.1 Add `BALL_COLORS` list to `CONFIG` in `src/config.py` — five RGB tuples for size levels 1-5 (light pink through dark crimson)
- [x] 1.2 Update `Ball.render()` in `src/entities/ball.py` to look up color from `CONFIG["BALL_COLORS"]` by `self.size_level`, capping at the last entry for sizes beyond the list
- [x] 1.3 Add a helper method `Ball.get_color()` that returns the RGB tuple for this ball's size level (used later by particle system for pop color)

## 2. Renderer Offset Support

- [x] 2.1 Add `set_offset(x, y)` and `reset_offset()` abstract methods to `src/rendering/renderer.py`
- [x] 2.2 Implement `set_offset` and `reset_offset` in `src/rendering/pygame_renderer.py` — store offset and apply to `draw_rect`, `draw_circle`, and `draw_line` coordinates (NOT `draw_text`)

## 3. Camera Shake System

- [x] 3.1 Create `src/rendering/camera.py` with `Camera` class — `start_shake(intensity, duration)`, `update(delta_time)`, `get_offset()` methods. Linear decay from intensity to 0 over duration, random (x, y) displacement each frame within current intensity.
- [x] 3.2 Add shake config values to `src/config.py` — `SHAKE_INTENSITY` (6), `SHAKE_DURATION` (0.3)

## 4. Particle System

- [x] 4.1 Create `src/rendering/particle_system.py` with `Particle` class — position, velocity, lifetime, age, color, radius, gravity. Update method advances position, applies gravity, ages particle.
- [x] 4.2 Add `ParticleSystem` class to same file — manages list of particles, `update(delta_time)` updates all and removes dead ones, `render(renderer)` draws all particles as circles with size based on remaining life (linear shrink to 0).
- [x] 4.3 Add `spawn_burst(x, y, color, count, speed_min, speed_max, lifetime, radius, gravity)` method — creates particles with random velocities in all directions
- [x] 4.4 Add particle cap enforcement (max 200) — remove oldest particles when exceeding cap
- [x] 4.5 Add particle config values to `src/config.py` — `POP_PARTICLE_COUNT` (10), `POP_PARTICLE_SPEED_MIN` (50), `POP_PARTICLE_SPEED_MAX` (150), `POP_PARTICLE_LIFETIME` (0.4), `POP_PARTICLE_RADIUS` (2), `POP_PARTICLE_GRAVITY` (200), `MAX_PARTICLES` (200)

## 5. Firework System

- [x] 5.1 Add `spawn_confetti(field_left, field_right, ceiling_y, count, colors, speed_min, speed_max, wobble, lifetime, radius, gravity)` method to `ParticleSystem` — spawns particles at random x across top, drifting downward with slight horizontal wobble
- [x] 5.2 Add firework config values to `src/config.py` — `CONFETTI_RATE` (60), `CONFETTI_COLORS` [(255,0,0), (255,165,0), (255,255,0), (0,255,0), (0,0,255), (75,0,130), (128,0,128)], `CONFETTI_SPEED_MIN` (100), `CONFETTI_SPEED_MAX` (250), `CONFETTI_WOBBLE` (120), `CONFETTI_LIFETIME` (1.5), `CONFETTI_RADIUS` (3), `CONFETTI_GRAVITY` (150)

## 6. Game Integration

- [x] 6.1 Initialize `Camera` and `ParticleSystem` in `Game.init()`
- [x] 6.2 Wire camera shake on player death — when player-ball collision detected, call `camera.start_shake()` before setting state to `game_over`
- [x] 6.3 Wire ball pop particles — when any ball is destroyed via rope collision (in `handle_rope_ball_collision_with_ball`), call `particle_system.spawn_burst()` with the ball's position and color
- [x] 6.4 Wire firework spawning — during `level_complete_pause` update, spawn firework bursts every 0.3 seconds with explosive directional patterns
- [x] 6.5 Update `Game.update()` to call `camera.update(delta_time)` and `particle_system.update(delta_time)` every frame (all states)
- [x] 6.6 Update `Game.render()` — apply camera offset before entity rendering, render particles after entities, reset offset before text overlays

## 7. Countdown Message Skip

- [x] 7.1 Update `update_initial_welcome()` — check for space press, increment message index directly, reset `welcome_start_time` timer when space pressed, use forward-only bounds checking to prevent regression
- [x] 7.2 Update `update_countdown()` — check for space press, increment message index directly, reset `countdown_start_time` timer when space pressed, use forward-only bounds checking to prevent regression  
- [x] 7.3 Update `update_level_complete_pause()` — check for space press, increment message index directly, reset `level_complete_start_time` timer when space pressed, use forward-only bounds checking to prevent regression
- [x] 7.4 Verify all three countdown states inherit input_handler from Game and can check `is_shoot_pressed()` without additional setup

## 8. Testing & Polish

- [ ] 8.1 Add unit tests for `Camera` — shake start, decay, rest state, offset returns (0,0) when no shake
- [ ] 8.2 Add unit tests for `ParticleSystem` — spawn_burst creates correct count, particles age and die, cap enforcement, spawn_confetti creates downward-drifting particles
- [ ] 8.3 Add unit tests for `Ball.get_color()` — correct color per size level, cap behavior for large sizes
- [ ] 8.4 Add unit tests for countdown skip logic — verify message index advances on space press, timer resets, forward-only bounds checking prevents regression
- [ ] 8.5 Manual playtest — verify ball colors readable, pop feels satisfying, camera shake impactful but not annoying, fireworks celebratory, countdown skip responsive and intuitive
- [ ] 8.6 Update both GLOSSARY.md and TECHNICAL_GLOSSARY.md with new terms (Particle, Camera Shake, Fireworks, Ball Color Gradient, Juice, Message Skip, Countdown Skip, Forward-only progression)
