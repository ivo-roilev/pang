# Pang Game Development - Technical Glossary

## Purpose
This glossary maintains consistent technical terminology across code, specifications, and design documents. It focuses on **developer and architectural concepts**, not game mechanics.

For **game terms explained for players**, see [GLOSSARY.md](GLOSSARY.md).

**Maintenance Requirement:** Add technical glossary entry to every task checklist for Phase 3 onwards.

---

## Project Structure Terms (From Initial Request)

### Phase
A major milestone of the game that adds one big feature. The project has 7 phases planned. [Stage, Iteration, Sprint]

### Branch
A separate copy of code for one phase only. Each phase gets its own branch that builds on the previous one. [Feature branch, Development line, Code version]

### Commit
A saved checkpoint in git with a descriptive message. Done whenever a task completes. [Snapshot, Save point, Checkpoint]

### OpenSpec
A method for documenting projects with design, proposal, specification, and tasks. Used to organize all planning documents. [Process, Workflow, Framework]

### Decision Documentation
Written explanation of why something was chosen, what alternatives existed, and why they were rejected. Stored in DECISIONS.md. [Decision log, Rationale, Justification]

### Platform-Agnostic Design
Code that works on multiple platforms (Windows, Mac, Linux). Achieved by separating game logic from platform-specific parts (rendering, input). [Cross-platform, Platform-independent, Portable]

### Separate Concerns
Grouping related code together and keeping unrelated code apart. Example: physics code separate from rendering code. [Separation of concerns, Modularity, Organization]

### Junior Developer Learning Focus
The project prioritizes learning over speed. Means: ask questions before deciding, explain options, add extra comments, go slow, review frequently. [Teaching approach, Educational focus, Mentoring style]

---

## Game Domain Terms

### Entity
**Definition:** Any game object with position, state, and behavior (e.g., player, ball, field).  
**Context:** OOP architectural pattern for game objects.  
**Synonyms:** Game object, Actor (less common)  
**Example:** "The Ball entity has position, velocity, and radius."  
**See Also:** [Game Object Pattern](#), [Component Pattern](#)

### ScoreManager
**Definition:** Core scoring system component that tracks points, high scores, statistics, and visual score popups without combo multipliers.
**Context:** Central hub for all scoring events including ball destruction, power-up collection, and level completion bonuses.
**Key Methods:** add_score(), add_ball_score(), add_power_up_score(), add_level_completion_bonus(), update_popups(), clear_popups().
**Data Tracked:** current_score, level_score, high_scores (per level), overall_high_score, statistics (games played, balls destroyed, accuracy).
**Persistence:** Saves high scores and statistics to JSON files in user home directory.
**Related:** ScorePopup, UIRenderer, game loop integration, statistics tracking.

### ScorePopup
**Definition:** Visual feedback entity that displays points gained from gameplay actions with floating animation and dynamic duration based on score value.
**Context:** Part of scoring system, provides immediate visual feedback for ball destruction and power-up collection.
**Attributes:** position (x, y), points (int), text_size (int), lifetime (float), age (float), velocity_y (float).
**Methods:** update(delta_time), get_alpha(), get_render_position().
**Related:** ScoreManager, UIRenderer, game loop integration.

### Power-Up Duplicate Prevention
**Definition:** System in PowerUpManager that prevents any power-up type from dropping while an instance of that type is already active or uncollected on the field.
**Context:** Part of power-up spawning system. All three categories are blocked: the active rope mode (MULTI_ROPE or ANCHOR_ROPE), all active timed effects (SPEED_BOOST, SHIELD, SLOW_TIME, FREEZE), and any uncollected on-field power-up of the same type.
**Implementation:** `_get_active_types()` returns the union of: the active rope mode (if any), all keys of `timed_effects`, and the `type` of every uncollected `power_up` in the `power_ups` list. `_roll_all_types()` skips any type present in that set before rolling.
**Related:** PowerUpManager, _get_active_types(), _roll_all_types().

### Player
**Definition:** The controllable character that the user manipulates via keyboard input.  
**Context:** Player character position on ground, moves left/right only.  
**Properties:** Position (x, y), dimensions (width, height), velocity (x, y)  
**Synonyms:** Character (less specific), Avatar (game design term)  
**Example:** "Player stops at left wall due to boundary collision."  
**Related Terms:** [[Field]], [[Input Handler]]

### Ball
**Definition:** A spherical hazard entity that moves due to gravity and bounces off boundaries.  
**Context:** Acts as game-over trigger if touched by player.  
**Properties:** Position (x, y), velocity (x, y), radius  
**Synonyms:** Hazard, Projectile (incorrect—ball is not fired), Sphere (3D terminology, avoid)  
**Example:** "The ball bounces off the ground with velocity reversal."  
**Related Terms:** [[Hazard]], [[Physics]], [[Collision]]

### Hazard
**Definition:** Any entity or mechanism that causes the player to lose/end the game.  
**Context:** Phase 2 hazard is the ball. Phase 3+ may include ropes, hooks, falling blocks, etc.  
**Synonyms:** Danger, Threat, Obstacle (less accurate—obstacles block movement, hazards end game)  
**Example:** "Ball is the Phase 2 hazard; rope will be Phase 3 hazard."  
**Related Terms:** [[Ball]], [[Game Over]]

### Field
**Definition:** The static game boundary container with walls, ceiling, and ground.  
**Context:** Rectangular play area that constrains all entity movement.  
**Properties:** Width, height, wall_thickness  
**Synonyms:** Game Field, Level, Arena (vague), Game Board (Pong terminology, avoid)  
**Example:** "Field boundaries prevent players from moving outside play area."  
**Related Terms:** [[Boundaries]], [[Wall]], [[Ceiling]], [[Ground]]

---

## Boundary Terms

### Boundary
**Definition:** An invisible or visible limit of the game field.  
**Context:** Generic term for any edge or limit.  
**Synonyms:** Edge, Limit, Border  
**Example:** "Check if ball position exceeds any boundary."  
**Specific Types:** [[Wall]], [[Ceiling]], [[Ground]]

### Wall (Left/Right)
**Definition:** The vertical boundaries on the left and right sides of the field.  
**Context:** Solid surfaces that bounce ball and stop player.  
**Properties:** x-position (left_boundary or right_boundary), spans full height  
**Synonyms:** Side wall, Vertical wall, Side boundary  
**Example:** "Ball bounces off left wall with velocity.x reversed."  
**Related Terms:** [[Field]], [[Collision]], [[Bounce]]

### Ceiling
**Definition:** The top boundary of the field. Acts as a hard limit—ball never truly bounces, but gravity prevents reaching it.  
**Context:** Unlike walls/ground, ceiling does NOT create elastic bounces.  
**Properties:** y-position (ceiling_y), spans full width  
**Behavior:** Ball position clamped if it tries to exceed; gravity pulls downward  
**Synonyms:** Top boundary, Roof (informal), Hard limit (behavioral description)  
**Example:** "Gravity pulls ball down before reaching ceiling."  
**Related Terms:** [[Gravity]], [[Hard Limit]], [[Boundary]]. **NOT** [[Bounce]]

### Ground
**Definition:** The bottom boundary of the field. Solid surface that bounces ball upward.  
**Context:** The floor where player stands and where ball bounces.  
**Properties:** y-position (ground_y), spans full width  
**Behavior:** Ball elastic bounce reverses velocity.y; player stands here  
**Synonyms:** Floor, Bottom boundary, Base  
**Example:** "Ball bounces off ground and rises due to velocity reversal."  
**Related Terms:** [[Field]], [[Bounce]], [[Collision]]

### Hard Limit (vs. Elastic Boundary)
**Definition:** A boundary that stops motion without bounce (e.g., ceiling). Contrasts with elastic boundaries (walls, ground) that reverse velocity.  
**Context:** Physics terminology; ceiling is a hard limit, walls/ground are elastic.  
**Synonyms:** Clamped boundary, Non-bouncing limit  
**Example:** "Ceiling is a hard limit; ball never bounces off it."  
**Related Terms:** [[Ceiling]], [[Bounce]], [[Elastic Collision]]

---

## Physics Terms

### Gravity
**Definition:** Constant downward acceleration applied to ball each frame.  
**Context:** Physics constant, measured in pixels/second².  
**Current Value:** 400 pixels/s² (Phase 2)  
**Formula:** `velocity.y += GRAVITY * delta_time`  
**Synonyms:** Gravitational acceleration, Downward acceleration, G-force (less accurate)  
**Example:** "Gravity increases ball velocity downward each frame."  
**Related Terms:** [[Velocity]], [[Acceleration]], [[Physics]]

### Velocity
**Definition:** Rate of change of position (pixels per second), represented as 2D vector (x, y).  
**Context:** Updated each frame by forces (gravity) and collisions (bounces).  
**Properties:** Separate x and y components  
**Synonyms:** Speed (imprecise—speed is scalar), Direction (incomplete)  
**Example:** "Ball velocity.x reverses on wall collision; velocity.y increased by gravity."  
**Related Terms:** [[Position]], [[Delta Time]], [[Acceleration]]

### Position
**Definition:** Current x, y coordinates of an entity's center.  
**Context:** Updated by velocity each frame; clamped to boundaries on collision.  
**Synonyms:** Location, Coordinates (formal)  
**Example:** "Ball position updates from velocity before collision checking."  
**Related Terms:** [[Velocity]], [[Bounds]], [[Collision]]

### Delta Time
**Definition:** Time elapsed since last frame, measured in seconds (typically 1/60 or ~0.0167s at 60 FPS).  
**Context:** Used to make physics frame-rate independent.  
**Formula:** `position += velocity * delta_time`  
**Synonyms:** Time step, Frame time, dt, Elapsed time  
**Example:** "Ball position updated by velocity × delta_time each frame."  
**Related Terms:** [[Velocity]], [[Frame Rate]], [[Physics]]

### Bounce / Elastic Collision
**Definition:** Collision response where velocity component perpendicular to surface is reversed.  
**Context:** Applied to ball with walls and ground. NOT applied to ceiling.  
**Mechanism:** 
  - Wall collision: `velocity.x *= -1`  
  - Ground collision: `velocity.y *= -1`  
**Synonyms:** Elastic response, Velocity reversal, Rebound  
**Example:** "Ball bounces off ground with velocity.y reversed."  
**Related Terms:** [[Damping]], [[Collision]], [[Ceiling]]

### Damping / Bounce Damping
**Definition:** Coefficient (0-1) that reduces vertical energy on ground bounce to simulate realistic energy loss.  
**Context:** Optional for Phase 2, makes vertical bounces gradually lower. Horizontal speed remains constant to ensure balls always chase the player and never come to a complete stop.  
**Current Value:** 0.95 (Phase 2)  
**Formula:** `velocity_y *= BOUNCE_DAMPING` (applied with vertical velocity reversal on ground collision only)  
**Synonyms:** Energy loss, Vertical friction coefficient, Restitution (physics term)  
**Example:** "Bounce damping of 0.95 means each ground bounce retains 95% of vertical energy while horizontal speed stays constant."  
**Related Terms:** [[Bounce]], [[Velocity]], [[Config]]

### Acceleration
**Definition:** Rate of change of velocity (change in velocity per second).  
**Context:** Gravity is the main acceleration in Phase 2.  
**Formula:** `velocity += acceleration * delta_time`  
**Synonyms:** Force (in physics context, less precise)  
**Example:** "Gravity is a constant downward acceleration."  
**Related Terms:** [[Gravity]], [[Velocity]], [[Physics]]

---

## Collision Terms

### Collision Detection
**Definition:** Process of determining if two entities occupy overlapping space.  
**Context:** Checked every frame to determine game interactions.  
**Two Approaches in Project:**
  - **AABB (Axis-Aligned Bounding Box):** For ball-to-walls (simple, fast)  
  - **Circle-Rectangle collision:** For player-to-ball (accurate, prevents false positives)  
**Synonyms:** Hit detection, Overlap detection  
**Example:** "Circle-rectangle collision detection checks if ball touches player."  
**Related Terms:** [[Collision Response]], [[Bounds]], [[AABB]], [[Circle-Rectangle Collision]]

### Collision Response
**Definition:** Action taken when collision is detected (e.g., reverse velocity, end game, clamp position).  
**Context:** Applied after collision detection; varies by entity pair.  
**Examples:**
  - Ball-to-wall: Velocity reversal + position clamping  
  - Ball-to-player: Game over  
  - Player-to-wall: Position clamping only  
**Synonyms:** Collision resolution, Collision handling  
**Example:** "Collision response for ball-to-ground is velocity.y reversal and position clamp."  
**Related Terms:** [[Collision Detection]], [[Bounce]], [[Game Over]]

### AABB (Axis-Aligned Bounding Box)
**Definition:** Collision detection method using rectangular bounds aligned to x/y axes.  
**Context:** Fast but less accurate; used for ball-to-wall collision.  
**Implementation:** Compare boundary coordinates (left, right, top, bottom).  
**Pros:** Simple, fast, predictable  
**Cons:** False positives for circular objects in corners  
**Synonyms:** Box collision, Rectangle collision, Rectangular bounds  
**Example:** "Ball AABB collision with walls is checked using get_bounds()."  
**Related Terms:** [[Bounds]], [[Collision Detection]], [[Circle-Rectangle Collision]]

### Circle-Rectangle Collision
**Definition:** Collision detection between a circle (ball) and rectangle (player) using closest-point algorithm.  
**Context:** Accurate method for ball-to-player collision; prevents false positives.  
**Algorithm:** 
  1. Find closest point on rectangle to circle center  
  2. Calculate distance from center to closest point  
  3. Collision if distance < radius  
**Why Not AABB:** AABB would trigger false positives when ball is near player corners.  
**Synonyms:** Circle-box collision, Accurate collision, Closest-point collision  
**Example:** "Player-ball collision uses circle-rectangle algorithm to avoid corner false positives."  
**Related Terms:** [[AABB]], [[Collision Detection]], [[Bounds]]

### Rope Head Collision (Phase 3+)
**Definition:** Point-to-circle collision detection between the rope's tip (a point) and the ball (a circle).  
**Context:** Detects when the rope tip reaches the ball during upward flight.  
**Algorithm:** `distance² = (rope.x - ball.x)² + (rope.y_head - ball.y)² < radius²` (Pythagorean distance)  
**Accuracy:** Perfect for detecting rope tip touches  
**Synonyms:** Tip collision, Head-ball collision  
**Example:** "Rope head collision uses Pythagorean distance formula to detect precise contacts."  
**Related Terms:** [[Rope Side Collision]], [[Rope Ball Collision]], [[Circle-Rectangle Collision]]

### Rope Side Collision (Phase 3+)
**Definition:** Line-to-circle collision detection between the rope's shaft (a vertical line) and the ball (a circle).  
**Context:** Detects when the rope passes through the ball's column as rope extends upward.  
**Algorithm:** Check if `ball.left < rope.x < ball.right` AND vertical bounds overlap  
**Accuracy:** Catches collisions when rope shaft passes beside ball  
**Synonyms:** Shaft collision, Side-ball collision, Line collision  
**Example:** "Rope side collision checks if rope's X is within ball's left/right boundaries."  
**Related Terms:** [[Rope Head Collision]], [[Rope Ball Collision]], [[Bounds]]

### Rope Ball Collision (Phase 3+)
**Definition:** Unified collision check between rope and ball that internally uses both head and side collision detection.  
**Context:** Public interface for rope-ball collision; returns true if either head or side collision occurs.  
**Algorithm:** 
  1. Check rope head collision first (priority)  
  2. Check rope side collision if head didn't hit  
  3. Return true if either collision detected  
**Purpose:** Complete coverage of all rope-ball contact scenarios  
**Implementation:** Single public function; two private helper functions  
**Synonyms:** Rope collision detection, Combined collision  
**Example:** "Single check_rope_ball_collision() function handles both head and side collisions."  
**Related Terms:** [[Rope Head Collision]], [[Rope Side Collision]], [[Collision Detection]]

### Bounds / Bounding Box
**Definition:** Geometric representation (AABB) of an entity used for collision detection.  
**Context:** Simplified shape enclosing entity; stored as left, right, top, bottom coordinates.  
**Method:** `entity.get_bounds()` returns dict or object with boundary coordinates.  
**Synonyms:** Bounding box, Hitbox (game dev term), Collision box  
**Example:** "Ball bounds are checked against field boundaries each frame."  
**Related Terms:** [[AABB]], [[Collision Detection]], [[Position]]

### Penetration / Clamp
**Definition:** When entity position exceeds boundary; resolved by repositioning entity back inside boundary.  
**Context:** Prevents visual overlap with walls; ensures collision response accuracy.  
**Mechanism:** 
  ```
  if position < boundary:
    position = boundary  # Clamp to boundary
  ```
**Synonyms:** Intersection (physics term), Overlap (collision context)  
**Example:** "On wall collision, ball position is clamped to prevent penetration."  
**Related Terms:** [[Collision Response]], [[Boundary]], [[Position]]

---

## Game State Terms

### Game Over
**Definition:** Terminal game state entered when player touches ball hazard.  
**Context:** Stops all physics updates and input processing. Player can restart by pressing any key 3 times within 2 seconds.  
**Triggered By:** `Collision.check_player_ball_collision()` returns true  
**Restart:** `update_game_over()` tracks key presses with a 2-second timeout; after 3 presses, calls `restart_game()` which resets all game state (level, balls, player, power-ups, ropes, visual effects) and returns to initial welcome.  
**Visual Feedback:** "GAME OVER" text displayed; game loop continues rendering but not updating  
**Synonyms:** Lose state, End state, Defeat  
**Example:** "Player touched ball → game over triggered → GAME OVER text displayed → press any key 3× to restart."  
**Related Terms:** [[Playing]], [[State Machine]], [[Hazard]]

### Playing
**Definition:** Active game state where ball moves, player can move, and collisions are checked.  
**Context:** Normal gameplay state; all updates occur.  
**Behavior:** Gravity applied, physics updated, input processed, collisions checked  
**Synonyms:** Active state, Running state  
**Example:** "While playing, ball falls due to gravity and bounces."  
**Related Terms:** [[Game Over]], [[State Machine]]

### State Machine
**Definition:** System managing which game state is active and transitions between states.  
**Context:** Controls game behavior: PLAYING → (collision) → GAME_OVER → (3 key presses) → INITIAL_WELCOME, PLAYING → (win) → LEVEL_WIN.  
**Synonyms:** State system, FSM (Finite State Machine)  
**Example:** "State machine transitions to GAME_OVER when player collides with ball."  
**Related Terms:** [[Playing]], [[Game Over]], [[Level Win]]

### Level Win (Phase 4+)
**Definition:** Game state triggered when all balls are eliminated from playfield.  
**Context:** Success condition opposite of game over; allows level progression.  
**Behavior:** Input disabled, success message shown, transition to next level or game complete.  
**Synonyms:** Victory state, Level complete, Success state  
**Example:** "Level win state displays 'LEVEL COMPLETE!' and prepares next level."  
**Related Terms:** [[Game Over]], [[State Machine]], [[Win Condition]]

### Win Condition (Phase 4+)
**Definition:** Criteria for achieving level victory (no balls remaining).  
**Context:** Checked each frame during gameplay; triggers level win state when met.  
**Implementation:** BallManager.check_win_condition() returns True when ball count is 0.  
**Synonyms:** Victory condition, Success criteria, Level completion  
**Example:** "Win condition satisfied when BallManager reports zero active balls."  
**Related Terms:** [[Level Win]], [[BallManager]], [[State Machine]]

---

## Visual Effects Terms (Phase 6+)

### Particle System
**Definition:** Manager class for creating, updating, and rendering visual-only particles that appear briefly and disappear.  
**Context:** Used for ball pop effects and confetti celebrations; particles have no collision or gameplay impact.  
**Implementation:** `ParticleSystem` class manages list of `Particle` objects with physics simulation (position, velocity, gravity, aging).  
**Synonyms:** Visual effects system, Particle manager, Effects engine  
**Example:** "Particle system spawns 10 particles when ball is destroyed by rope."  
**Related Terms:** [[Particle]], [[Camera]], [[Visual Effects]]

### Particle
**Definition:** Small visual element with position, velocity, and lifetime that appears briefly and fades away.  
**Context:** Individual particle objects managed by ParticleSystem; used for pop effects and confetti.  
**Properties:** Position (x, y), velocity (vx, vy), color, radius, lifetime, age, gravity  
**Behavior:** Updates position each frame, ages linearly, shrinks to zero radius, removed when dead  
**Synonyms:** Visual particle, Effect particle, Sprite particle  
**Example:** "Particle flies outward from ball pop position and fades over 0.4 seconds."  
**Related Terms:** [[Particle System]], [[Pop Effect]], [[Confetti]]

### Camera
**Definition:** System that provides screen offset for visual effects like screen shake.  
**Context:** Generates (x, y) offset values applied to rendering coordinates for shake effects.  
**Implementation:** `Camera` class with `start_shake()`, `update()`, and `get_offset()` methods using linear decay.  
**Synonyms:** Camera system, Screen shake system, View offset system  
**Example:** "Camera starts shake when player dies, providing (6px, 6px) random offset."  
**Related Terms:** [[Camera Shake]], [[Renderer Offset]]

### Camera Shake
**Definition:** Visual effect where screen randomly displaces within intensity bounds for a duration, then linearly decays to rest.  
**Context:** Triggered on player death to make game over moment feel impactful.  
**Algorithm:** Random offset within current intensity, intensity decreases linearly over duration.  
**Parameters:** Intensity (6px max), Duration (0.3s), Linear decay  
**Synonyms:** Screen shake, View shake, Impact shake  
**Example:** "Camera shake with 6px intensity for 0.3s when player touches ball."  
**Related Terms:** [[Camera]], [[Visual Effects]]

### Renderer Offset
**Definition:** Coordinate translation applied to all drawing operations to implement camera effects.  
**Context:** Abstract methods `set_offset(x, y)` and `reset_offset()` added to Renderer interface.  
**Implementation:** PygameRenderer stores offset and adds to draw_rect, draw_circle, draw_line coordinates.  
**Synonyms:** Draw offset, Coordinate offset, View translation  
**Example:** "Renderer offset of (3, -2) shifts all entity rendering right 3px and up 2px."  
**Related Terms:** [[Camera]], [[Renderer]], [[Camera Shake]]

### Ball Color Gradient
**Definition:** Size-based color system where balls display different red shades based on size level.  
**Context:** Visual threat assessment - smaller balls are lighter (less dangerous), larger balls are darker (more dangerous).  
**Implementation:** `CONFIG["BALL_COLORS"]` list indexed by size level, capped at last entry for large sizes.  
**Color Progression:** Light pink → Salmon → Bright red → Deep red → Dark crimson  
**Synonyms:** Size-based coloring, Threat coloring, Visual difficulty indicator  
**Example:** "Size 1 balls render as light pink, size 5+ balls as dark crimson."  
**Related Terms:** [[Ball]], [[Size Level]], [[Visual Feedback]]

### Pop Effect / Ball Pop
**Definition:** Particle burst effect triggered when ball is destroyed by rope collision.  
**Context:** Creates satisfying visual feedback with particles matching ball's color flying outward.  
**Implementation:** `ParticleSystem.spawn_burst()` called in `handle_rope_ball_collision_with_ball()`.  
**Parameters:** 10 particles, random velocities 50-150 px/s, 0.4s lifetime, 2px radius, 200 px/s² gravity  
**Synonyms:** Destruction effect, Ball destruction, Hit effect  
**Example:** "Pop effect spawns 10 red particles when medium ball is destroyed."  
**Related Terms:** [[Particle System]], [[Particle]], [[Rope Ball Collision]]

### Fireworks
**Definition:** Explosive particle effects that burst at random positions during level completion victory celebrations.  
**Context:** Creates dramatic celebration displays with realistic explosion physics and bright colors.  
**Implementation:** `ParticleSystem.spawn_confetti()` called periodically during `level_complete_pause` with angular explosion patterns.  
**Parameters:** 60% downward, 20% upward, 20% sideways particle distribution; 100-250 px/s velocities; 1.5s lifetime.  
**Synonyms:** Victory particles, Celebration effects, Explosive particles  
**Example:** "Fireworks burst every 0.3 seconds during 2-second level complete celebration."  
**Related Terms:** [[Particle System]], [[Particle]], [[Level Complete Pause]]

### Visual Effects / Juice
**Definition:** Game developer term for visual polish and satisfying feedback that makes game feel alive and responsive.  
**Context:** Encompasses particle effects, camera shake, color gradients, and other enhancements.  
**Purpose:** Improves game feel, provides feedback, makes interactions satisfying.  
**Components:** Particle bursts, screen shake, color coding, animated transitions  
**Synonyms:** Game juice, Visual polish, Feedback effects, Game feel  
**Example:** "Juice includes ball pop particles, camera shake on death, and color-coded threat levels."  
**Related Terms:** [[Particle System]], [[Camera Shake]], [[Visual Feedback]]

### Visual Feedback
**Definition:** Visual cues that communicate game state and player actions to enhance understanding and satisfaction.  
**Context:** Includes color gradients (threat level), particles (destruction), shake (impact), confetti (victory).  
**Purpose:** Makes game state instantly readable, actions feel impactful, victories celebratory.  
**Types:** Color coding, particle effects, screen effects, animated transitions  
**Synonyms:** Game feedback, Visual communication, Player feedback  
**Example:** "Visual feedback system uses red gradient for ball threat levels."  
**Related Terms:** [[Visual Effects]], [[Ball Color Gradient]], [[Pop Effect]]

---

## Level Management Terms (Phase 5+)

### Level Manager (Phase 5+)
**Definition:** Component responsible for tracking current level, generating level configurations, and managing progression.  
**Context:** Creates appropriate ball patterns for each level following size-based progression, handles level transitions, and tracks game completion.  
**Implementation:** Generates ball configurations based on size combinations (Level 1: 1 Medium, Level 2: 1 Medium + 1 Small, Level 3: 1 Large, etc.).  
**Synonyms:** Level system, Progression manager, Stage controller  
**Example:** "Level manager creates Level 1 configuration with 1 Medium ball that splits into 2 Small balls."  
**Related Terms:** [[Level Progression]], [[Ball Configuration]], [[Countdown System]]

### Level Progression (Phase 5+)
**Definition:** Systematic advancement through increasingly difficult levels using size-based progression.  
**Context:** Levels progress through ball size combinations: Level 1: 1 Medium ball, Level 2: 1 Medium + 1 Small, Level 3: 1 Large ball, etc.  
**Algorithm:** Each level adds complexity through different ball size combinations and positioning.  
**Synonyms:** Stage progression, Difficulty scaling, Level advancement  
**Example:** "Level progression creates Level 3 with 1 Large ball instead of multiple smaller balls from previous levels."  
**Related Terms:** [[Level Manager]], [[Ball Configuration]], [[Level Win]]

### Ball Configuration (Phase 5+)
**Definition:** Specification of ball properties for a given level (count, size, positions, velocities).  
**Context:** Multi-tier system: Each ball size splits into 2 smaller balls, creating cascading complexity.  
**Properties:** Ball count per level, multiple size categories, initial positions, opposite horizontal directions.  
**Synonyms:** Ball setup, Level configuration, Ball pattern  
**Example:** "Ball configuration for Level 4: 1 large ball + 1 small ball positioned across the field width."  
**Related Terms:** [[Level Manager]], [[Ball Size Hierarchy]], [[Opposite Direction Movement]]

### Ball Size Hierarchy (Phase 5+)
**Definition:** Multi-tier ball size system where each ball splits into 2 smaller balls when hit.  
**Context:** Creates cascading splitting behavior (Large → Medium → Small), with smallest balls disappearing. Unlimited large sizes can exist.  
**Implementation:** Smallest balls are 5px radius, each size is double the smaller one.  
**Synonyms:** Ball tiers, Size categories, Splitting hierarchy  
**Example:** "Ball size hierarchy allows Large balls to split into Medium, which split into Small."  
**Related Terms:** [[Ball Splitting]], [[Ball Configuration]], [[Minimum Ball Size]]

### Ball Size Tier (Phase 5+)
**Definition:** Every ball splits into two balls each having half of its size (apart from the smallest one).  
**Context:** Creates progressive difficulty with unlimited larger sizes possible.  
**Properties:** Splits into 2 balls of next smaller tier, visual distinction.  
**Synonyms:** Ball category, Size level, Tier level  
**Related Terms:** [[Ball Size Hierarchy]], [[Ball Splitting]], [[Minimum Ball Size]]

### Opposite Direction Movement (Phase 5+)
**Definition:** Movement pattern where consecutive balls travel in opposite horizontal directions.  
**Context:** Prevents ball clustering, creates dynamic spread patterns, enhances gameplay variety.  
**Implementation:** Ball 1 moves left, Ball 2 moves right, Ball 3 moves left, etc.  
**Synonyms:** Alternating directions, Spread pattern, Divergent movement  
**Example:** "Opposite direction movement ensures balls spread across the field naturally."  
**Related Terms:** [[Ball Configuration]], [[Ball Velocity]], [[Horizontal Movement]]

### Countdown System (Phase 5+)
**Definition:** Timed transition system between levels using countdown display and start signal.  
**Context:** Provides player preparation time, creates rhythmic pacing, ensures smooth level transitions.  
**Sequence:** "Ready! 5.4.3.2.1" → "Start" → (1 second pause) → Game begins.  
**Synonyms:** Level countdown, Transition timer, Start countdown  
**Example:** "Countdown system shows 'You won level 3! 5.4.3.2.1' before Level 4 starts."  
**Related Terms:** [[Level Manager]], [[Level Progression]], [[State Machine]], [[Message Skip]]

---

## Input and Interaction Terms (Phase 6+)

### Message Skip / Countdown Skip (Phase 6+)
**Definition:** Player ability to advance countdown sequences instantly by pressing any key; each press advances exactly one message and resets the timer.  
**Context:** Applied to welcome intro, level countdown, and level complete pause sequences; prevents waiting through delays.  
**Behavior:** One-way progression only — pressing a key cannot go back to previous messages. Rapid presses skip multiple messages in succession.  
**Implementation:** Any-key press (`input_handler.is_any_key_pressed()`) increments message index and resets associated timer (`*_start_time`). Forward-only bounds checking prevents regression. The `is_any_key_pressed()` method is edge-triggered (fires once per press, not while held).  
**Synonyms:** Instant advance, Message advance, Skip input  
**Example:** "Pressing Enter twice during countdown advances from 'Ready!' to '5' to '4', skipping delays."  
**Related Terms:** [[Countdown System]], [[Input Handler]], [[Forward-only Progression]]

### Forward-only Progression (Phase 6+)
**Definition:** Design pattern where state index can only stay the same or increase; never decrease/regress to previous states.  
**Context:** Prevents bugs where timed calculation on next frame overwrites the index with a lower value after intentional skip.  
**Algorithm:** 
  ```
  calculated_value = calculate_new_index()
  if calculated_value > current_value:
    current_value = calculated_value  # Only apply if it's a step forward
  ```
**Usage:** Timer reset on skip means first frame after skip has minimal elapsed time (~0ms), so calculated_index would be lower than current. Check prevents this regression.  
**Synonyms:** Monotonic progression, One-way state tracking, Non-regressive update  
**Example:** "Forward-only check ensures skip advances message, then stays there until auto-advance after 1 second."  
**Related Terms:** [[Message Skip]], [[Timer Management]], [[State Update]]

### Timer Reset (Phase 6+)
**Definition:** Setting a time reference to current time when state changes, so next frame's elapsed time calculation is relative to the new state.  
**Context:** Critical for message skip feature — resetting timer when space pressed gives new message a fresh 1-second window.  
**Mechanism:** `*_start_time = time.time()` captures current time; next frame elapsed time is `time.time() - *_start_time ≈ small_value`  
**Why Needed:** Without reset, elapsed time would accumulate from previous message, causing index calculation to jump and new message to skip instantly.  
**Synonyms:** Time anchor, Reference reset, Frame reference  
**Example:** "On space press, countdown_start_time resets so 'Ready!' message has fresh 1-second window before auto-advancing."  
**Related Terms:** [[Message Skip]], [[Forward-only Progression]], [[Delta Time]]

---

## Rendering/System Terms

### Renderer
**Definition:** Abstract interface for drawing game entities; implemented differently per platform.  
**Context:** Separates game logic from rendering details (Pygame, etc.).  
**Methods:** `draw_rect()`, `draw_circle()`, `draw_text()`  
**Synonyms:** Graphics engine, Display system  
**Example:** "Renderer.draw_circle() draws ball as red circle."  
**Related Terms:** [[PygameRenderer]], [[Render Context]]

### PygameRenderer
**Definition:** Concrete implementation of Renderer interface using Pygame library.  
**Context:** Phase 1-2 implementation; allows swapping renderers for other platforms.  
**Synonyms:** Pygame implementation, Platform implementation  
**Example:** "PygameRenderer implements draw_circle() using pygame.draw.circle()."  
**Related Terms:** [[Renderer]], [[Platform Abstraction]]

### Update Phase
**Definition:** First half of game loop: logic updates (physics, collisions, input).  
**Context:** Happens before rendering; determines new state.  
**Order:** Input → Physics → Collision → State update  
**Synonyms:** Logic phase, Simulation phase  
**Example:** "During update phase, gravity applied to ball, then collisions checked."  
**Related Terms:** [[Render Phase]], [[Game Loop]], [[Delta Time]]

### Render Phase
**Definition:** Second half of game loop: drawing all entities to screen.  
**Context:** Happens after update phase; shows current state.  
**Order:** Draw field → Draw player → Draw ball → Draw UI (e.g., game over text)  
**Synonyms:** Drawing phase, Display phase  
**Example:** "During render phase, all entities are drawn with their updated positions."  
**Related Terms:** [[Update Phase]], [[Game Loop]]

### Game Loop
**Definition:** Main repeating cycle: input → update → render → repeat (typically 60 times per second).  
**Context:** Core of real-time game engine.  
**Structure:**
  ```
  while game_running:
    update_phase()
    render_phase()
  ```
**Frame Rate:** Target 60 FPS (60 loops/second, ~16.67ms per frame)  
**Synonyms:** Main loop, Event loop  
**Example:** "Game loop runs 60 times per second, updating then rendering."  
**Related Terms:** [[Update Phase]], [[Render Phase]], [[Delta Time]]

### Frame Rate / FPS
**Definition:** Number of complete game loops executed per second (frames per second).  
**Context:** Target 60 FPS for smooth gameplay.  
**Calculation:** `1 / delta_time ≈ frame_rate`  
**Synonyms:** Refresh rate, Loop frequency  
**Example:** "Game maintains 60 FPS for smooth collision detection."  
**Related Terms:** [[Delta Time]], [[Game Loop]]

---

## Architecture/Code Terms

### Config / Configuration
**Definition:** Dictionary/file storing all game constants (gravity, sizes, speeds, damping).  
**Context:** Centralized values to avoid hardcoding; enables easy tweaking.  
**Example Config Keys:** `GRAVITY`, `BALL_RADIUS`, `PLAYER_WIDTH`, `BOUNCE_DAMPING`  
**Location:** `src/config.py`  
**Synonyms:** Configuration file, Settings, Constants (less specific)  
**Example:** "GRAVITY constant defined in config.py, imported everywhere needed."  
**Related Terms:** [[Constants]], [[Import]]

### Constants / Constant Values
**Definition:** Fixed values that don't change during runtime (colors, math values).  
**Context:** Distinguish from config (gameplay tweaks) vs. constants (code structure).  
**Example Constants:** Color definitions (RGB tuples)  
**Location:** `src/constants.py`  
**Synonyms:** Hardcoded values (when undesirable), Fixed values  
**Example:** "Color constants imported from constants.py, not hardcoded in rendering."  
**Related Terms:** [[Config]], [[Magic Numbers]]

### Import / Module Import
**Definition:** Loading external code (classes, functions) from other Python files.  
**Context:** Used to compose modules; follows separation-of-concerns principle.  
**Syntax:** `from physics.collision import Collision`  
**Synonyms:** Require (JS term), Include (C term)  
**Example:** "Collision class imported from physics.collision module."  
**Related Terms:** [[Module]], [[Package]]

### Method / Member Function
**Definition:** Function defined within a class; operates on class instances or class itself.  
**Context:** Object-oriented programming concept.  
**Types:** Instance methods, Static methods (@staticmethod), Class methods (@classmethod)  
**Synonyms:** Member function, Function (less precise), Behavior  
**Example:** "Collision.check_player_boundaries() is a static method."  
**Related Terms:** [[Class]], [[Function]]

### Docstring
**Definition:** Documentation text in code explaining what a function/class does, its parameters, and return value.  
**Context:** Required for all public classes/methods in this project (learning focus).  
**Format:** Triple-quoted string immediately after function/class definition.  
**Synonyms:** Documentation comment, Doc comment, Inline documentation  
**Example:** 
```python
def check_player_boundaries(player, field):
    """Keep player within field boundaries."""
```  
**Related Terms:** [[Comment]], [[Code Quality]]

---

## Common Synonyms Table

| Preferred Term | Synonyms | Context | Avoid? |
|---|---|---|---|
| **Ball** | Hazard, Sphere | Ball is specific entity; hazard is generic. Sphere is 3D term. | Avoid "sphere" in 2D context |
| **Field** | Game board, Arena, Level | Field is neutral. "Game board" implies Pong. | Avoid "board" |
| **Boundary** | Edge, Limit, Border | Generic umbrella term | None |
| **Wall** | Side wall, Vertical wall | Specific to left/right | None |
| **Ceiling** | Top boundary, Roof, Hard limit | Hard limit describes behavior | Use "hard limit" for physics context |
| **Ground** | Floor, Bottom boundary, Base | Generic | None |
| **Gravity** | Downward acceleration | Gravity is physics term | Don't say "pull force" |
| **Bounce** | Elastic response, Rebound, Velocity reversal | Bounce = casual; velocity reversal = technical | None |
| **Damping** | Energy loss, Friction coefficient, Restitution | Damping = common; restitution = physics term | None |
| **Collision** | Hit detection, Overlap detection | Generic | None |
| **AABB** | Box collision, Rectangle bounds | Acronym OK in code context | None |
| **Circle-Rectangle** | Circle-box collision, Closest-point collision | Be specific | Avoid generic "collision" |
| **Entity** | Game object, Actor, Sprite | Entity = generic; Actor/Sprite = design terms | None |
| **Velocity** | Speed | Speed is scalar; velocity is vector | Don't use "speed" for (x,y) pairs |
| **Position** | Location, Coordinates | Generic | None |
| **Delta Time** | Time step, Frame time, dt, Elapsed time | All acceptable | None |
| **Game Over** | Lose state, End state, Defeat | Game Over = canonical | None |
| **Playing** | Active state, Running state | Playing = most common | None |
| **State Machine** | FSM, State system | FSM = formal; state system = casual | None |
| **Renderer** | Graphics engine, Display system | Renderer = abstraction term | None |
| **Update Phase** | Logic phase, Simulation phase | Update = most common in game loops | None |
| **Render Phase** | Drawing phase, Display phase | Render = standard term | None |
| **Game Loop** | Main loop, Event loop | Game loop = canonical | None |
| **Countdown** | Level countdown, Transition timer | Countdown = canonical | None |
| **Message Skip** | Instant advance, Skip input | Skip = intuitive; advance = descriptive | None |
| **Despawn Flicker** | Blink animation, Entity flicker | Flicker = visual toggle; blink = common synonym | None |
| **Forward-only** | Monotonic, One-way state, Non-regressive | Forward-only = implementation context | None |
| **Timer Reset** | Time anchor, Reference reset | Reset = most common | None |
| **Particle** | Visual particle, Effect sprite | Particle = standard term | Avoid "sprite" in 2D physics context |
| **Camera Shake** | Screen shake, View shake, Impact shake | Shake = describes effect; camera = source | None |
| **Juice** | Visual polish, Game feel, Feedback effects | Juice = game dev term; polish = generic | None |
| **FPS** | Frame rate, Refresh rate | FPS = common; frame rate = formal | None |
| **Config** | Settings, Constants file | Config = tweakable; constants = fixed | Distinguish from constants.py |
| **Methods** | Functions, Behaviors | Method = OOP term; function = generic | In OOP context, say "method" |
| **Power-Up** | Collectible, Drop, Pickup, Buff | Power-up = canonical; drop = spawn context | Avoid "buff" (MMO terminology) |
| **Power-Up Manager** | Drop manager, Power-up controller | Manager = matches existing codebase pattern | None |
| **Power-Up Effects** | Effect system, Buff system | Effects = module name; system = generic | None |
| **Effect Stacking** | Stackable effects, Independent timers | Effect stacking = current system (rope effects still exclusive) | None |
| **Spawn Chance** | Drop rate, Spawn probability | Spawn chance = in-game; drop rate = loot context | None |
| **Weighted Rarity** | Loot table, Weighted random | Rarity = power-up context; loot table = generic | None |
| **Expiration Warning** | Expiry warning, Timeout flicker | Warning = user-facing; flicker = visual | None |

---

## Power-Up System Terms (Phase 7+)

### Power-Up Entity
**Definition:** A collectible game object that spawns at a destroyed ball's position, falls with gravity, and grants a temporary effect when the player collides with it.  
**Context:** Extends the entity pattern used by Player, Ball, and Field. Has position, velocity, type, lifetime, and collected state.  
**Properties:** x, y, type, velocity_y, lifetime (10s), collected (bool), spawn_time  
**Methods:** `update(delta_time)`, `render(renderer)`, `collect()`, `is_expired()`  
**Implementation:** `src/entities/power_up.py`  
**Synonyms:** Power-up, Collectible, Drop, Pickup  
**Example:** "Power-up entity spawns at ball's death position with ±10px offset and falls at 200 px/s²."  
**Related Terms:** [[Entity]], [[Power-Up Manager]], [[Power-Up Effects]]

### Power-Up Manager
**Definition:** Orchestrator component that owns the power-up lifecycle: spawn decisions, active tracking, collection detection, and expiration management.  
**Context:** Follows the same manager pattern as `BallManager` and `LevelManager`. Called from the game loop each frame via `update()`.  
**Properties:** rope_effect (type or None — permanent rope mode), timed_effects (Dict[type, {start_time, duration}] — independent timers), power_ups (list), current_level  
**Methods:** `update(delta_time)`, `spawn_from_ball(x, y)`, `check_collection(player_bounds)`, `activate_effect(type)`, `get_and_clear_expired_effects()`, `get_rope_effect()`, `get_timed_effects()`, `get_effect_progress(type)`, `should_show_expiry_warning(type)`  
**Implementation:** `src/entities/power_up_manager.py`  
**Synonyms:** Power-up controller, Power-up system, Drop manager  
**Example:** "Power-up manager checks spawn chance (20%) when ball destroyed at level 4, then selects weighted type."  
**Related Terms:** [[Power-Up Entity]], [[Power-Up Effects]], [[Ball Manager]], [[Level Manager]]

### Power-Up Effects
**Definition:** Dedicated module that applies and removes temporary modifications to player, rope, and ball systems when power-ups are collected or expire.  
**Context:** Separates effect logic from entity logic (separation of concerns). The effects module knows about players, ropes, and balls, but those entities don't need to know about power-up states.  
**Methods:** `apply_effect(type, player, balls)`, `remove_effect(type, player, balls)`, `remove_all_effects(player, balls)`  
**Implementation:** `src/entities/power_up_effects.py`  
**Synonyms:** Effect system, Ability modifier, Buff system  
**Example:** "Power-up effects module applies speed boost by setting player.speed_multiplier = 1.5."  
**Related Terms:** [[Power-Up Manager]], [[Effect Stacking]], [[Expiration Warning]]

### Power-Up UI / UI Renderer
**Definition:** HUD overlay module that displays active power-up status — icon indicator, duration timer bar, collection burst, and expiration warning effects.  
**Context:** Rendered as a separate layer on top of gameplay, not affected by camera shake. Follows the explicit render order: field → power-ups → player → ropes → particles → UI → text.  
**Implementation:** `src/rendering/ui_renderer.py`  
**Synonyms:** HUD overlay, Power-up HUD, Status display  
**Example:** "UI renderer renders one row per active effect: rope mode icon (no bar) at top, then each timed effect with its own progress bar."  
**Related Terms:** [[Renderer]], [[Render Phase]], [[Camera Shake]]

### Effect Stacking
**Definition:** System in which timed effects (Speed Boost, Shield, Slow Time, Freeze) can all be active simultaneously, each with its own independent timer. Collecting the same type refreshes its timer. Rope effects (Multi-Rope, Anchor Rope) remain mutually exclusive — collecting one replaces the other. Multi-Rope raises the rope limit to 3; all ropes behave like the standard rope (disappear at ceiling). Anchor Rope keeps the single-rope limit but ropes stick to the ceiling until a ball destroys them, holding the slot the entire time.  
**Context:** Allows the player to benefit from multiple power-ups at once (e.g. Shield + Slow Time + Speed Boost simultaneously), creating richer tactical decisions without exponential complexity, because rope effects still exclude each other.  
**Implementation:** Manager uses two-category state: `rope_effect` (single Optional type) and `timed_effects` (Dict keyed by type). `activate_effect()` adds/refreshes timed entries or replaces `rope_effect` and returns the replaced type. `get_and_clear_expired_effects()` supplies game.py with a list of types to remove from entities. Spawn guard removed — multiple power-ups can exist on the field simultaneously.  
**Synonyms:** Stackable effects, Independent timers, Multi-effect system  
**Example:** "Player has Slow Time (8s remaining), Shield (3s remaining), and Multi-Rope active at the same time."  
**Related Terms:** [[Power-Up Manager]], [[Power-Up Effects]]

### Level-Based Unlock
**Definition:** System where power-up types become available progressively as the player advances through levels.  
**Context:** Multi-Rope unlocks at level 3, each subsequent type at higher levels (5, 7, 9, 11, 13). The spawn weighted selection only includes unlocked types.  
**Implementation:** `is_type_unlocked(type, level)` checks type's `unlock_level` against current level.  
**Synonyms:** Progressive unlock, Level gate, Unlock threshold  
**Example:** "At level 7, Shield becomes available in the spawn pool alongside Multi-Rope and Speed Boost."  
**Related Terms:** [[Power-Up Manager]], [[Spawn Chance]], [[Weighted Rarity]]

### Spawn Chance
**Definition:** Probability that a destroyed ball produces a power-up entity, scaling with the current level.  
**Context:** Base rates: 15% (levels 1–2), 20% (levels 3–5), 25% (levels 6–8), 30% (level 9+). When triggered, a specific type is chosen via weighted rarity.  
**Implementation:** `get_spawn_chance(level)` returns float; compared against random roll in `spawn_from_ball()`.  
**Synonyms:** Drop rate, Spawn probability, Drop chance  
**Example:** "Spawn chance at level 6 is 25%; if roll succeeds, weighted rarity selects from unlocked types."  
**Related Terms:** [[Weighted Rarity]], [[Level-Based Unlock]], [[Power-Up Manager]]

### Weighted Rarity
**Definition:** Selection algorithm that chooses a power-up type from unlocked types based on each type's `spawn_weight` (rarity tier).  
**Context:** Tiers: Common (30–40%), Uncommon (10–15%), Rare (0.9–4%), Ultra-Rare (0.1%). Weights are normalized across currently unlocked types.  
**Implementation:** Sum unlocked weights, generate random value, iterate types accumulating weight until threshold crossed.  
**Synonyms:** Weighted random selection, Rarity system, Loot table  
**Example:** "At level 9, weighted rarity pool includes Multi-Rope (40%), Speed Boost (30%), Shield (15%), Anchor Rope (4%)."  
**Related Terms:** [[Spawn Chance]], [[Level-Based Unlock]], [[Power-Up Manager]]

### Expiration Warning
**Definition:** Two distinct visual feedback systems that alert the player about power-up expiry: (1) HUD flicker — icon/timer flash 3 times during the last 1.5 seconds of an active effect, timer bar turns red and pulses. (2) Entity flicker — uncollected power-ups on the field blink 5 times during the last 1.5 seconds before auto-despawn.  
**Context:** Prevents surprise removal of active effects and signals impending despawn of uncollected power-ups.  
**Implementation:** HUD: UI renderer calls `should_show_expiry_warning(type)` per active timed effect and toggles visibility of that effect's row independently. Entity: `render()` checks `self.lifetime <= POWER_UP_EXPIRY_WARNING` and divides warning period into 5 blink cycles.  
**Synonyms:** Expiry warning, Duration alert, Timeout flicker  
**Example:** "Shield timer bar turns red and pulses 3 times before its 5-second window expires; if a ball hits the player first, the shield is consumed immediately and the player flashes 3 times as a grace period before becoming mortal again; uncollected star on the ground blinks 5 times before vanishing."  
**Related Terms:** [[Power-Up UI]], [[Power-Up Effects]], [[Despawn Flicker]]

### Bobbing Animation
**Definition:** Gentle vertical oscillation applied to power-up entities while falling, using sine wave motion. Stops once the power-up lands on the ground.  
**Context:** Makes falling power-ups visually distinct from static entities and draws player attention. Once on ground, power-ups rest still at their landed position.  
**Parameters:** Amplitude: 3px, Frequency: 2.0 Hz  
**Formula:** `offset_y = BOB_AMPLITUDE * sin(time * BOB_FREQUENCY * 2π)` when `not on_ground`, else `offset_y = 0`  
**Synonyms:** Float animation, Hover effect, Oscillation  
**Example:** "Power-up bobs ±3px while falling, then sits still on the ground."  
**Related Terms:** [[Power-Up Entity]], [[Visual Feedback]], [[Despawn Flicker]]

### Spawn Offset
**Definition:** Random horizontal displacement (±10px) applied when spawning a power-up from a destroyed ball's position.  
**Context:** Provides slight variation in spawn position for visual variety.  
**Implementation:** `random.uniform(-10, 10)` added to ball's x-position for power-up spawn.  
**Synonyms:** Position jitter, Random offset, Displacement  
**Example:** "Power-up spawns at ball.x + random(-10, 10) for slight positional variety."  
**Related Terms:** [[Power-Up Entity]], [[Power-Up Manager]]

### Despawn Flicker
**Definition:** Visual blink animation applied to uncollected power-up entities during the last 1.5 seconds of their lifetime, consisting of 5 full blink cycles (visible/invisible alternation).  
**Context:** Warns the player that an uncollected power-up is about to disappear, giving them a last chance to collect it.  
**Implementation:** In `render()`, when `self.lifetime <= POWER_UP_EXPIRY_WARNING`, divide the warning period into 5 equal segments; render the power-up only during the first half of each segment (skip render during second half).  
**Synonyms:** Despawn warning, Entity flicker, Blink animation  
**Example:** "Star power-up on the ground blinks 5 times over 1.5 seconds, then vanishes."  
**Related Terms:** [[Power-Up Entity]], [[Expiration Warning]], [[Bobbing Animation]]

---

## Phrase Guidelines

### Correct Phrasing Examples

**Gravity & Physics:**
- ✅ "Gravity pulls ball downward"
- ✅ "Ball accelerates due to gravity"
- ❌ "Gravity pushes ball down" (incorrect direction metaphor)
- ❌ "Gravity is a force" (simplistic)

**Collisions:**
- ✅ "Ball bounces off ground"
- ✅ "Collision detected between player and ball"
- ✅ "Circle-rectangle collision prevents false positives"
- ❌ "Ball hits a wall" (vague—doesn't distinguish bounce vs. game over)
- ❌ "Collision checking" (imprecise—collision detection vs. collision response)

**Boundaries:**
- ✅ "Ball never reaches ceiling (gravity prevents it)"
- ✅ "Ceiling is a hard limit"
- ✅ "Ball bounces off ground"
- ❌ "Ceiling bounds the ball" (unclear—hard limit vs. bounce)
- ❌ "Ball blows off ceiling" (invalid phrasing)

**State:**
- ✅ "Game transitions to GAME_OVER when player touches ball"
- ✅ "While PLAYING, physics updates occur"
- ❌ "Game ends when..." (vague—could be win or lose)

---

## Update Instructions

When implementing new features or phases:

1. **Identify New Terms:** List all new game concepts (e.g., "rope," "cannon," "power-up")
2. **Define Clearly:** Write definition, context, and example usage (2-3 sentences)
3. **Document Synonyms:** Include alternatives used in docs (to catch inconsistencies)
4. **Add to Glossary:** Insert alphabetically in appropriate section
5. **Update Tasks.md:** Add "Update GLOSSARY.md" checkbox to Phase task validation

**Last Updated:** Phase 7 post-playtest adjustments (bobbing fix, despawn flicker, any-key skip, one-at-a-time limit)  
**By:** Phase 7 retrospective  
**Next Update:** During next phase implementation
