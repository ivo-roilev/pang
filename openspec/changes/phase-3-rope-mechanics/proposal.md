# Phase 3 Proposal: Rope & Ball-Rope Interaction

## Why

The player currently has no way to interact with the hazardous ball—they can only move around and die on contact. Phase 3 introduces the **rope weapon**, the core mechanic that lets players actively engage with hazards. This is essential for the game to transition from a "survival" experience to an "action" experience. The rope mechanism also sets up the foundation for future phases like ball splitting (Phase 4) and scoring (Phase 5).

## What Changes

- **New rope entity** that shoots upward from the player's position
- **Rope-ball collision detection** that destroys both rope and ball on contact
- **Rope-ceiling collision** that retracts/removes the rope when it hits the top boundary
- **Shooting state management** preventing the player from shooting while a rope is already active
- **New input binding** for the rope action (e.g., spacebar)
- **Rendering layer management** ensures rope is always visible on top of the player (never hidden)
- Ball behavior remains the same (gravity, wall bounces, etc.)

## Capabilities

### New Capabilities

- `rope-shooting`: Player can fire a rope upward from their current position. Rope extends toward the ceiling at a fixed speed and disappears when it reaches the ceiling. Player can move left/right while rope is active.
- `rope-ball-collision`: When a rope collides with the ball, both disappear. Player can immediately fire another rope. Sets foundation for ball-splitting in Phase 4.
- `rope-state-management`: Game prevents firing a new rope while one is already active. Tracks rope state (active, inactive, cooldown if any).
- `rope-ceiling-interaction`: Rope automatically disappears when it reaches the ceiling boundary. Reactivates player's ability to shoot again.

### Modified Capabilities

- None (all Phase 1 and Phase 2 capabilities remain unchanged)

## Impact

**Code Changes:**
- New `Rope` entity class in `src/entities/rope.py`
- Add `rope` to game loop (update and render phases)
- Extend `Collision` class with `check_rope_ball_collision()` and `check_rope_ceiling()`
- Extend `InputHandler` to track "shoot" action
- Extend `Game` state machine to track rope active/inactive state
- Update config.py with rope physics constants (speed, length behavior)

**Player-Facing Changes:**
- Players gain ability to shoot ropes with designated key (e.g., spacebar)
- Ball becomes destroyable (previously indestructible)
- Game becomes significantly more interactive and fun

**Testing:**
- Unit tests for rope behavior (movement, collision detection)
- Integration tests for rope-ball interactions
- Manual testing of feel and responsiveness

**Out of Scope for Phase 3:**
- Ball splitting (Phase 4)
- Win conditions (Phase 4)
- Multiple ropes at once (Phase 7 power-up)
- Scoring or tracking destruction (Phase 5)
