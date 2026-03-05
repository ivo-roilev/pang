# Specification: Phase 3 - Rope & Ball-Rope Interaction

## Purpose

Phase 3 adds rope shooting mechanics and ball-rope collision. When complete, the player can fire a rope upward that extends toward the ceiling, and both rope and ball disappear on collision.

## Requirements

This section contains new capabilities introduced in Phase 3.

---

### Requirement: Player can shoot rope upward

The player SHALL be able to fire a rope weapon upward from their current position at any time (except while a rope is already active). The rope SHALL extend linearly toward the ceiling at a constant velocity. The rope SHALL originate from the player's center position.

**Acceptance Criteria:**
- Rope is visible when active (rendered as a line or shape)
- Rope moves upward at constant speed
- Rope originates from ground level, anchored beneath player (at player's feet)
- Rope has initial length equal to player height (extends from ground to above player head)
- Player can move independently while rope is active
- Player cannot shoot another rope while one is in flight

#### Scenario: Player shoots rope with spacebar
- **WHEN** player presses spacebar
- **THEN** a rope appears anchored at ground level, starting from below player
- **AND** rope has initial length equal to player height
- **AND** rope begins extending upward toward the ceiling

#### Scenario: Rope continues to extend while player moves
- **WHEN** rope is active and player moves left or right
- **THEN** rope continues extending upward unaffected by player movement
- **AND** rope remains anchored at its starting position (ground level, fixed x-coordinate)

#### Scenario: Player cannot shoot while rope is active
- **WHEN** rope is already active in flight
- **THEN** pressing spacebar has no effect (no new rope spawns)

---

### Requirement: Rope extends until reaching ceiling

The rope SHALL extend upward each frame by a fixed distance until it reaches the field ceiling boundary. Once the rope reaches or exceeds the ceiling position, it SHALL be immediately removed and the player regains the ability to shoot.

**Acceptance Criteria:**
- Rope grows upward each frame
- Rope stops at ceiling boundary (does not penetrate)
- Rope removal is immediate upon reaching ceiling
- Player can shoot another rope immediately after rope reaches ceiling

#### Scenario: Rope reaches ceiling and disappears
- **WHEN** rope's top position reaches or exceeds the ceiling boundary
- **THEN** rope is immediately removed from the game
- **AND** player can fire another rope on next spacebar press

#### Scenario: Rope time-to-ceiling is consistent
- **WHEN** rope is fired with constant upward velocity
- **THEN** rope reaches ceiling in approximately 0.5-1 second (configurable)
- **AND** timing is independent of frame rate (uses delta_time)

---

### Requirement: Rope disappears on ball collision

When the rope collides with the ball, BOTH the rope and the ball SHALL immediately disappear from the game. The player immediately regains the ability to shoot another rope. The ball is considered destroyed (sets foundation for Phase 4 ball splitting).

**Acceptance Criteria:**
- Rope-ball collision is detected during rope flight
- Both rope and ball entities are removed on collision
- Collision detection is per-frame and reliable
- Player can shoot another rope immediately
- No scoring or effects in Phase 3 (reserved for Phase 5)

#### Scenario: Rope hits ball in mid-flight
- **WHEN** rope collision bounds overlap with ball collision bounds
- **THEN** rope is immediately removed
- **AND** ball is immediately removed
- **AND** player can fire another rope on next spacebar press

#### Scenario: Rope hits ball multiple times during flight
- **WHEN** a rope passes through multiple balls (should not happen in Phase 3 with one ball)
- **THEN** rope and first ball contacted are removed
- **AND** rope does not continue to exist or hit other objects

---

### Requirement: Game state prevents shooting while rope active

The game SHALL maintain state tracking whether a rope is currently active. The player SHALL NOT be able to fire a new rope while one is in flight. This prevents multiple simultaneous ropes.

**Acceptance Criteria:**
- Game tracks rope active/inactive state
- Input is checked against this state
- Only one rope exists at a time (max)
- State is properly reset when rope reaches ceiling or hits ball

#### Scenario: Game prevents double-shooting
- **WHEN** player is holding spacebar while rope is active
- **THEN** no new rope is created
- **AND** game maintains single-rope rule

#### Scenario: Game resets rope state after ceiling collision
- **WHEN** rope reaches ceiling
- **THEN** game state is updated to allow shooting
- **AND** next spacebar press fires a new rope successfully

#### Scenario: Game resets rope state after ball collision
- **WHEN** rope collides with ball
- **THEN** game state is updated to allow shooting
- **AND** next spacebar press fires a new rope successfully

---

### Requirement: Rope rendering is visible and distinct

The rope entity SHALL render in a visually distinct way, clearly separate from the player, ball, and field boundaries. Rope SHALL be rendered each frame at its current extent.

**Acceptance Criteria:**
- Rope is rendered as a visible line or shape
- Rope color contrasts with field background and other entities
- Rope updates position each frame (appears to grow upward)
- Rope rendering doesn't interfere with other entity rendering

#### Scenario: Rope renders as it extends
- **WHEN** rope is active and extending upward
- **THEN** rope is clearly visible
- **AND** rope appears to grow from player position toward ceiling each frame
- **AND** rope can be partially occluded while player overlaps its x-position

#### Scenario: Rope stops rendering after removal
- **WHEN** rope reaches ceiling or hits ball
- **THEN** rope is no longer rendered in the next frame

#### Scenario: Rope is fully visible after player moves away
- **WHEN** player no longer overlaps the rope trajectory
- **THEN** the rope is fully visible again along its full current extent
- **AND** render order keeps player as top visual layer while overlapping

---

### Requirement: Game loop includes rope update and render phases

The main game loop SHALL include the rope entity in the update and render phases, consistent with how player and ball are handled. Rope update must occur before collision detection. Rope rendering must occur after ball rendering to ensure proper visual layering.

**Acceptance Criteria:**
- Rope update called each frame (if rope is active)
- Rope collision checks occur after rope update
- Rope render called in render phase
- Order: player, ball, rope layer (visual clarity)

#### Scenario: Rope updates and renders in game loop
- **WHEN** game loop runs each frame
- **THEN** rope position is updated (if active)
- **AND** rope is rendered at new position
- **AND** rope rendering occurs after field/ball and before player
- **AND** player appears as the topmost visual layer

---

## Phase 2 Compatibility

Phase 3 does not modify any Phase 1 or Phase 2 requirements. All previous capabilities remain:
- Player movement (left/right)
- Field boundaries
- Ball physics (gravity, wall bounces, ceiling limit, ground bounce)
- Player-ball collision detection (game over)
- Game state machine (PLAYING, GAME_OVER)

Phase 3 extends the game by adding rope as a new interactive element.
