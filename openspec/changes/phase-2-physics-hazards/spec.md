# Specification: Phase 2 - Physics & Hazards

## Overview

Phase 2 introduces physics simulation and hazard mechanics. A single ball with gravity bounces around the field. When the player touches the ball, the game ends with a "Game Over" state.

---

## ADDED Requirements

### FR-1: Ball Entity

**Requirement:** Display a ball that moves continuously

**Components:**
- Ball has visible representation (circle/rectangle)
- Ball has position (x, y) and velocity (vx, vy)
- Ball starts in the middle of the field, at rest
- Ball is distinct from player and field

**Acceptance Criteria:**
- Ball renders as visible circle or rectangle
- Ball position updates each frame
- Initial position is center of field
- Ball is distinct from player (different color)

#### Scenario: Ball appears in field
When the game starts, a ball appears in the middle of the field, clearly visible and distinct from the player character.

---

### FR-2: Gravity

**Requirement:** Ball accelerates downward due to gravity

**Physics Constants:**
- Gravity acceleration: 9.8 pixels/second² (or configurable)
- Initial velocity: 0 (ball starts at rest)

**Behavior:**
- Ball velocity increases downward each frame
- Velocity change = gravity × delta_time
- Ball position updates using velocity
- Ball accelerates until hitting floor

**Acceptance Criteria:**
- Ball falls when game starts
- Speed increases as ball falls (not constant speed)
- Fall speed feels natural (~9.8 px/s²)
- Gravity applied each frame using delta_time

#### Scenario: Ball falls due to gravity
When the game starts, the ball begins falling downward, accelerating. The ball should reach greater speeds as it falls, demonstrating continuous acceleration.

#### Scenario: Gravity is frame-independent
Whether the game runs at 60 FPS or 30 FPS, the ball should reach the ground in approximately the same real-time duration, proving delta_time is used correctly.

---

### FR-3: Wall Collision - Left Wall

**Requirement:** Ball bounces off the left wall

**Behavior:**
- When ball touches left wall, reverse horizontal velocity
- Ball position clamped to boundary
- Ball continues moving upward/downward unchanged
- Energy loss optional (damping)

**Acceptance Criteria:**
- Ball bounces off left wall
- Ball doesn't overlap or penetrate wall
- Bounce happens at boundary (no gap)
- Ball moves away from wall after bounce

#### Scenario: Ball bounces left wall
When a ball moving left/downward hits the left wall, it reverses its horizontal velocity and continues downward, bouncing away from the wall.

---

### FR-4: Wall Collision - Right Wall

**Requirement:** Ball bounces off the right wall

**Behavior:**
- When ball touches right wall, reverse horizontal velocity
- Ball position clamped to boundary
- Ball continues moving upward/downward unchanged
- Behaves symmetrically to left wall

**Acceptance Criteria:**
- Ball bounces off right wall
- Ball doesn't overlap or penetrate wall
- Bounce happens at boundary (no gap)
- Ball moves away from wall after bounce

#### Scenario: Ball bounces right wall
When a ball moving right/downward hits the right wall, it reverses its horizontal velocity and continues downward, bouncing away from the wall.

---

### FR-5: Ceiling Collision

**Requirement:** Ball bounces off the ceiling

**Behavior:**
- When ball moving upward touches ceiling, reverse vertical velocity
- Ball position clamped to ceiling
- Ball continues moving left/right unchanged
- Ball then falls normally

**Acceptance Criteria:**
- Ball bounces off ceiling
- Ball doesn't penetrate ceiling
- Bounce happens at ceiling (no gap)
- Ball falls normally after ceiling bounce

#### Scenario: Ball bounces ceiling
When a ball moving upward hits the ceiling, it reverses its vertical velocity and continues moving horizontally, then starts falling again.

---

### FR-6: Ground Collision

**Requirement:** Ball bounces off the ground and continues upward

**Behavior:**
- When ball touches ground, reverse vertical velocity
- Ball position clamped to ground
- Ball continues moving left/right unchanged
- Ball rises, decelerating due to gravity, peaks, then falls again

**Acceptance Criteria:**
- Ball bounces off ground
- Ball doesn't penetrate ground
- Ball rises after bounce
- Ball falls again as gravity affects it

#### Scenario: Ball bounces ground
When a ball moving downward hits the ground, it reverses its vertical velocity and rises. As it rises, gravity slows it down until it peaks and falls again.

---

### FR-7: Player-Ball Collision (Hazard)

**Requirement:** Player dies when touching the ball (game over)

**Behavior:**
- Detect overlap between player and ball
- Game transitions to "Game Over" state
- Movement input stops being processed
- Ball and player freeze (or continue briefly, then freeze)
- Visual feedback: Player changes color or game shows "Game Over" message

**Acceptance Criteria:**
- Collision detected correctly
- Game enters "Game Over" state
- Input no longer moves player
- Ball stops moving (no further physics)
- Visual indication of game over

#### Scenario: Player touches ball - game ends
When the player character touches or overlaps with the ball, the game immediately enters a "Game Over" state. The player cannot move, and the ball stops moving. A visual indicator (color change, message) shows the game has ended.

---

### FR-8: Game Over State

**Requirement:** Game reaches an end state and can be restarted

**Behavior:**
- After player-ball collision, game state = "game_over"
- No input processing occurs in game over
- Visual indication: Ball/player color change, message, or freeze
- Pressing ESC or closing window exits
- On restart, game resets to initial state

**Acceptance Criteria:**
- Game clearly indicates game over state
- Input stops being processed
- Game can be restarted (close and reopen, or restart button if added)
- Initial state is reset (ball at center, player at start position)

#### Scenario: Game ends after collision
After the player-ball collision, the game enters a clearly visible "Game Over" state. The player cannot move, and no physics calculations continue.

---

### FR-9: Game Loop Integration

**Requirement:** Ball physics update each frame alongside player and field

**Behavior:**
- Game loop calls ball.update(delta_time)
- Gravity applied via collision.apply_gravity()
- Boundary collisions checked via collision.check_ball_boundaries()
- Player-ball collision checked via collision.check_player_ball_collision()
- Ball renders after field, before or after player (visual layering)

**Acceptance Criteria:**
- Ball updates every frame
- No missing physics calculations
- All collision checks happen in order
- Game loop remains at 60 FPS

#### Scenario: All systems update together
The game loop coordinates ball physics, player input, and collision checks each frame, all at 60 FPS with frame-independent timing.

---

## Non-Functional Requirements

### NFR-1: Physics Accuracy

**Target:** Physics should feel natural and believable

**Constraints:**
- Gravity constant should approximate real physics (~9.8) or be tunable
- Bounce velocities should make sense (no sudden extreme speeds)
- Energy loss (damping) should be optional and controlled

### NFR-2: Performance

**Target:** Maintain 60 FPS

**Constraints:**
- Physics calculations should not exceed frame budget
- Collision detection should be efficient
- No lag when ball bounces

### NFR-3: Code Organization

**Requirement:** Physics logic stays separate from rendering

**Approach:**
- Ball entity in `entities/ball.py`
- Physics calculations in `physics/collision.py`
- Game state in `game.py`
- Rendering calls in entity render methods

---

## Data Model

### Ball Entity

```
Ball {
    position: { x: number, y: number }
    velocity: { x: number, y: number }
    radius: number
    
    update(delta_time: number): void
    render(renderer: Renderer): void
}
```

### Collision Physics Methods

```
Collision {
    apply_gravity(ball, delta_time): void
    check_ball_boundaries(ball, field): void
    bounce_ball(ball, direction): void
    check_player_ball_collision(player, ball): bool
}
```

### Game State

```
Game {
    state: "playing" | "game_over"
    ball: Ball
    
    update(delta_time): void
    handle_game_over(): void
}
```

---

## Edge Cases

### EC-1: Ball in corner
**Scenario:** Ball hits corner (two boundaries at once)

**Expected:** Ball bounces off both (velocity reverses in both components)

---

### EC-2: Ball moving very fast
**Scenario:** Ball velocity is high enough to skip over boundary in one frame

**Expected:** Position clamped to boundary, no teleporting through walls

---

### EC-3: Player at edge of ball
**Scenario:** Player barely touches ball's collision radius

**Expected:** Collision detected immediately, game over triggers

---

## Validation Criteria

Phase 2 is complete when:

- [x] Ball entity renders
- [x] Gravity applied (ball falls)
- [x] Ball bounces off left wall
- [x] Ball bounces off right wall
- [x] Ball bounces off ceiling
- [x] Ball bounces off ground
- [x] Player-ball collision detected
- [x] Game over state triggers
- [x] Game over is visible (color change or message)
- [x] Input stops after game over
- [x] Physics feels natural
- [x] 60 FPS maintained
- [x] Unit tests pass
- [x] No glitches (ball in walls, teleporting, etc.)

---

## Out of Scope

Phase 2 explicitly does NOT include:

- Ball splitting (Phase 4)
- Ropes/shooting (Phase 3)
- Win condition/clearing balls (Phase 4)
- Multiple balls (Phase 6)
- Sound effects (Phase 5)
- Score display (Phase 5)
- Lives system (Phase 5)
- Difficulty progression (Phase 6)

---

## Dependencies

**From Phase 1:**
- Game loop structure
- Renderer interface
- Collision detection framework
- Input handling

**New dependencies:**
- None (Phase 2 is self-contained in physics mechanics)
