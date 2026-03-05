# Phase 2 Design: Physics & Hazards

## Architecture Additions

Building on Phase 1's entity system:

```
Game Loop
  ├─ Update Phase
  │  ├─ input_handler.update()
  │  ├─ player.update(delta_time, input_handler)
  │  ├─ ball.update(delta_time)           ← NEW
  │  ├─ physics.update_ball_velocity()    ← NEW
  │  ├─ Collision.check_player_ball()     ← NEW (game over)
  │  └─ Collision.check_ball_boundaries()
  └─ Render Phase
     ├─ field.render()
     ├─ player.render()
     └─ ball.render()                     ← NEW
```

## Core Systems

### Ball Entity

**Responsibility:** Represent a bouncing ball with physics

**State:**
- `position`: { x, y }
- `velocity`: { x, y } (pixels/second)
- `radius`: Ball diameter ÷ 2
- `gravity_acceleration`: 9.8 units/s² downward (or configurable)

**Methods:**
- `update(delta_time)` - Apply velocity and gravity
- `render(renderer)` - Draw as red circle using draw_circle()
- `get_bounds()` - Return AABB for collision

### Physics System

**Responsibility:** Calculate motion and collision response

**Add to existing Collision class:**
- `apply_gravity(ball, delta_time)` - Update ball velocity downward
- `check_ball_boundaries(ball, field)` - Handle wall bounces and ceiling limit
- `check_player_ball_collision(player, ball)` - Player dies
- `bounce_ball_elastic(ball, boundary_type)` - Calculate bounce velocity (walls & ground only)

**Physics Constants (in config):**
- `GRAVITY`: 9.8 (pixels/s² or adjustable)
- `BALL_RADIUS`: 15 (pixels)
- `BALL_SPEED_X`: 200 (initial pixels/s)
- `BALL_SPEED_Y`: 0 (starts at rest, gravity takes over)
- `BOUNCE_DAMPING`: 0.95 (energy loss, optional)

### Game State Machine

**Extends Game class:**

```
PLAYING → (player touches ball) → GAME_OVER
GAME_OVER → (user closes window or presses restart) → PLAYING
```

**States:**
- `self.state = "playing"` or `"game_over"`
- `self.game_over_message = "..."` (visual feedback)

### Collision Response Strategy

**Wall/Ceiling Bounce:**
- Detect: Ball position goes past boundary
- Response: Clamp position to boundary, reverse velocity component, apply damping

**Player-Ball Collision:**
- Detect: Circle-rectangle collision (finds closest point on player rectangle to ball center)
- Response: Set game state to "game_over", stop all movement

## File Organization

```
src/
├─ entities/
│  ├─ field.py       (unchanged)
│  ├─ player.py      (unchanged)
│  └─ ball.py        ← NEW
├─ physics/
│  └─ collision.py   (extend with ball logic)
├─ game.py           (extend with game state)
└─ config.py         (add GRAVITY, BALL_*, BOUNCE_DAMPING)
```

## Key Implementation Notes

### Gravity Formula

```
velocity_y += gravity * delta_time
position_y += velocity_y * delta_time
```

### Elastic Bounce

When ball hits a wall:
```
velocity_x *= -1  # Reverse direction
velocity_x *= damping  # Loss of energy (optional)
```

When ball hits ground:
```
velocity_y *= -1  # Reverse direction
velocity_y *= damping  # Loss of energy
```

When ball reaches ceiling boundary:
```
# Gravity naturally pulls it down - no bounce needed
# Position is clamped to prevent escaping the ceiling (hard boundary)
if ball.y - radius < ceiling_y:
    ball.y = ceiling_y + radius
# Gravity continues pulling downward next frame
```

**Note:** Both design-level terminology ("hard limit with clamping") and physics-level 
terminology ("gravity-bound behavior prevents reaching ceiling") describe the same mechanism. 
In practice, the ball's upward momentum is exhausted by gravity before reaching the ceiling, 
but code clamping serves as a safety measure.

### Circle-Rectangle Collision (Chosen Approach)

Uses circle-rectangle collision detection by finding the closest point on the player 
rectangle to the ball center, then checking if the distance is less than the ball radius:

```python
# Find closest point on rectangle to circle center
closest_x = max(player_left, min(ball_x, player_right))
closest_y = max(player_top, min(ball_y, player_bottom))

# Calculate distance and check collision
distance_squared = (ball_x - closest_x)² + (ball_y - closest_y)²
collision = distance_squared < (ball_radius)²
```

**Why not AABB?** Axis-aligned bounding box collision would incorrectly trigger when the 
ball is near (but not touching) the player's corners, due to the ball being circular. 
Circle-rectangle collision is more accurate and prevents false positives.

---

### AABB Alternative (Reference Only)

*Note: The following is reference material showing a simpler but less accurate approach 
that was NOT chosen for Phase 2. Phase 2 uses circle-rectangle collision for better accuracy.*

```
player_box = (player.x, player.y, player.width, player.height)
ball_box = (ball.x - radius, ball.y - radius, radius*2, radius*2)

if boxes_overlap(player_box, ball_box):
    game_over()
```

### Game Over Feedback

Options (choose one or combine):
- Ball freezes in place
- Player changes color (red or flash)
- Game stops accepting input
- Display "Game Over" message
- (Sounds will be Phase 5)

## Testing Strategy

Phase 2 unit tests should cover:
- `test_gravity_applies` - Velocity increases downward each frame
- `test_ball_bounces_wall` - Velocity reverses on collision
- `test_ball_bounces_ceiling` - Same as wall
- `test_ball_bounces_ground` - Velocity reverses, ball goes up
- `test_player_ball_collision` - Collision detected correctly
- `test_game_over_state` - Game stops after collision

## Constraints

- **Frame-independent:** All physics use delta_time
- **Platform-agnostic:** No Pygame-specific physics (keep in collision.py)
- **Predictable:** Physics should feel "right", not chaotic
- **No damping:** Initial phase uses perfect elastic bounces (or minimal damping)

## Previous Decisions Reused

- **Renderer abstraction** - Ball renders via `renderer.draw_circle()` for accurate circular representation
- **Entity pattern** - Ball follows same update/render pattern as Player
- **Config over hardcoding** - All values in config.py
- **Separation of concerns** - Physics logic in collision.py, not in entities

---

## Post-Phase 2 (Preview)

After Phase 2 completes, Phase 3 will add:
- Rope entity (projectile)
- Rope-ball collision (both disappear)
- Rope-ceiling collision (rope stops)
- Can't shoot while rope active

This design keeps ball physics independent of rope logic, ready for Phase 3.
