# Specification: Phase 2 - Physics & Hazards

## Purpose

Phase 2 adds physics simulation and hazards to the game. When complete, a ball entity falls due to gravity, bounces off walls and ground, and causes game over when touching the player.

## Requirements

This section contains requirements and scenarios for Phase 2 physics and hazards.

### FR-1: Ball Entity

**Requirement:** The game SHALL display a ball that moves continuously

**Implementation:** Ball renders as a red circle using `renderer.draw_circle()` method

#### Scenario: Ball appears in field
When the game starts, a ball appears in the middle of the field, clearly visible as a red circle distinct from the player rectangle.

#### Scenario: Ball has proper dimensions
The ball has a sensible radius (15 pixels) and is visually proportional to the field size, rendered as a true circle.

---

### FR-2: Gravity

**Requirement:** The ball SHALL accelerate downward due to gravity

#### Scenario: Ball falls due to gravity
When the game starts, the ball begins falling downward, accelerating continuously.

#### Scenario: Gravity is frame-independent
The ball's fall speed is consistent regardless of frame rate, using delta_time correctly.

---

### FR-3: Wall Collision - Left

**Requirement:** The ball SHALL bounce off the left wall

#### Scenario: Ball bounces left wall
When a ball moving left hits the left wall, it reverses its horizontal velocity and continues downward.

#### Scenario: No wall penetration
Ball position stays outside the wall boundary without gaps or overlap.

---

### FR-4: Wall Collision - Right

**Requirement:** The ball SHALL bounce off the right wall

#### Scenario: Ball bounces right wall
When a ball moving right hits the right wall, it reverses its horizontal velocity and continues downward.

#### Scenario: Symmetric behavior
Right wall bouncing behaves identically to left wall bouncing.

---

### FR-5: Ceiling Boundary Limit

**Requirement:** The ball SHALL never reach the ceiling - gravity pulls it down before reaching the threshold

**Behavior:**
- Ceiling acts as a hard limit (ball.y - radius ≥ ceiling_y)
- Ball's upward momentum is spent by gravity before reaching ceiling
- If ball position would exceed ceiling, clamp to ceiling boundary
- No bounce occurs - ball just stops moving upward, gravity pulls it down

#### Scenario: Ball reaches ceiling zone
If a ball's upward velocity carries it very high, it approaches the ceiling zone but does not collide/bounce. Instead, gravity decelerates it, it peaks before reaching the boundary, and falls back down naturally.

#### Scenario: Ceiling acts as hard boundary
If physics allows the ball to reach the very top (within ball-radius of ceiling), the position is clamped but no bounce occurs. Gravity simply pulls it downward again.

---

### FR-6: Ground Collision

**Requirement:** The ball SHALL bounce off the ground and continue upward

#### Scenario: Ball bounces ground
When a ball moving downward hits the ground, it reverses and rises, eventually falling again due to gravity.

#### Scenario: Continuous bounce cycle
Ball establishes a predictable bounce pattern: down → bounce → up → peak → down → repeat.

---

### FR-7: Player-Ball Collision

**Requirement:** The player SHALL die when touching the ball (game over)

**Implementation:** Circle-rectangle collision detection
- Finds closest point on player rectangle to ball's center
- Calculates distance from ball center to closest point
- Collision occurs when distance < ball radius
- More accurate than AABB - no false positives in corner gaps

#### Scenario: Player touches ball - game ends
When the player rectangle touches the ball circle, the game immediately enters "Game Over" state. This uses accurate circle-rectangle collision, so the player's corners can safely be near (but not touching) the ball without triggering game over.

#### Scenario: Game over feedback
Visual indication ("GAME OVER" red text) clearly shows the game has ended.

---

### FR-8: Game Over State

**Requirement:** The game SHALL reach an end state and can be restarted

#### Scenario: Game ends after collision
After player-ball collision, movement input stops working and game is frozen.

#### Scenario: Restart capability
Game can be restarted by closing and relaunching the application.

---

### FR-9: Game Loop Integration

**Requirement:** Ball physics SHALL update each frame alongside player and field

#### Scenario: All systems update together
Ball physics, player input, and collision checks all execute each frame in proper order at 60 FPS.

#### Scenario: No missed calculations
Physics calculations happen consistently without skipping frames or losing data.
