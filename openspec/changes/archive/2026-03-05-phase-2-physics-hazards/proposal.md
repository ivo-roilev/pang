# Phase 2 Proposal: Physics & Hazards

## What

Build the physics engine core: introduce a single ball with gravity, collision detection, and player death mechanics.

Players will now face their first real challenge—a bouncing ball hazard they must avoid.

## Why

Physics simulation and collision detection are fundamental game development skills. Phase 2 teaches:
- **Gravity & velocity** - Frame-independent physics calculations
- **Rigid body collision** - Detecting when objects touch
- **Collision response** - How objects behave when they collide
- **Game state transitions** - Extending beyond "playing" to include loss conditions

## Who

Developers learning incremental game architecture. Game designers understanding physics constraints.

## Key Outcomes

- ✅ Ball entity with position, velocity, gravity (rendered as red circle)
- ✅ Ball bounces off walls and ground (elastic collisions with damping)
- ✅ Ball never escapes above ceiling (gravity limits height)
- ✅ Player dies on ball contact (circle-rectangle collision detection)
- ✅ Visual feedback for game over ("GAME OVER" text display)
- ✅ Accurate collision detection matching visual representation

## Out of Scope

- Ball splitting (Phase 4)
- Ropes/shooting (Phase 3)
- Win conditions (Phase 4)
- Multiple balls (Phase 6)
- Sound or visual polish beyond basic colors (Phase 5)

## Learning Path

Phase 1 → **Phase 2** → Phase 3  
(Player movement) → (Physics & hazards) → (Projectiles)

---

## Acceptance Criteria

Phase 2 is complete when:
- [ ] Single ball renders and moves continuously
- [ ] Ball accelerates downward (gravity ~= 9.8 units/s²)
- [ ] Ball bounces off all walls (left, right, ceiling)
- [ ] Ball bounces off ground and continues up
- [ ] Player dies on ball contact
- [ ] "Game Over" state ends gameplay
- [ ] Can restart game after game over
- [ ] No visual glitches (ball inside walls, teleporting, etc.)
- [ ] Physics feels consistent (ball trajectories make sense)
- [ ] Unit tests pass for collision/physics
