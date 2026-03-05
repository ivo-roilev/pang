# Phase 4 Proposal: Ball Splitting & Win Condition

## Why

The game currently has rope mechanics that allow players to destroy balls, but there's no progression or win condition. Players can shoot ropes and eliminate balls, but the game never ends - balls just keep respawning or the game runs indefinitely. Phase 4 introduces **ball splitting mechanics** and **win conditions**, transforming the game from an endless survival experience to a goal-oriented progression game. This is essential for creating meaningful gameplay loops and setting up the foundation for level progression in Phase 5.

## What Changes

- **Ball splitting system** that divides balls into smaller balls when hit by rope
- **Size-based splitting logic** where smallest balls disappear without splitting
- **Win condition detection** when all balls are eliminated from playfield
- **Ball count tracking** to determine win/lose states
- **Visual feedback** for level completion

## Capabilities

### New Capabilities

- `ball-splitting`: When a rope hits a ball, the ball splits into two smaller balls with half the diameter. The original ball disappears. All balls (including initial ball) have the same initial upward velocity and opposite horizontal directions (gravity affects vertical over time), with initial velocity calibrated to prevent ceiling hits even after multiple consecutive splits.
- `size-based-splitting`: Balls below minimum size disappear when hit (no further splitting). Prevents infinite micro-balls and maintains performance.
- `win-condition-detection`: Game detects when all balls are eliminated and triggers level complete state.
- `ball-count-tracking`: Real-time tracking of active balls in playfield for win condition logic.

### Modified Capabilities

- None (all Phase 1-3 capabilities remain unchanged, rope mechanics work with split balls)

## Impact

**Code Changes:**
- Extend `Ball` class with size properties and splitting logic
- Add `BallManager` or similar system to track multiple balls
- Extend `Collision` class with `check_rope_ball_splitting()` method
- Extend `Game` state machine with `PLAYING`, `LEVEL_WIN` states
- Update game loop to handle multiple ball updates and rendering

**Player-Facing Changes:**
- Game now has clear win conditions (eliminate all balls)
- Balls become more challenging (split into smaller, faster balls)
- Visual feedback when level is completed
- Increased strategic depth (deciding which balls to split first)

**Testing:**
- Unit tests for ball splitting logic (size calculations, new ball creation)
- Integration tests for multi-ball scenarios
- Win condition detection tests
- Performance testing with multiple balls (ensure 60 FPS maintained)

**Out of Scope for Phase 4:**
- Game restart functionality (Phase 5)
- Level progression system (Phase 5)
- Sound effects (Phase 7)
- Scoring system (Phase 7)
- Lives system (Phase 7)
- Power-ups (Phase 7)
- Multiple level configurations (Phase 5)
