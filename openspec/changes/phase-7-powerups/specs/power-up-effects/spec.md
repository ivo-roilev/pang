## ADDED Requirements

### Requirement: Multi-rope effect allows simultaneous ropes
The multi-rope power-up SHALL allow the player to have up to 3 ropes active simultaneously for the duration of the effect (5 seconds). Each rope press fires a new rope even if others are in flight.

#### Scenario: Player fires multiple ropes with multi-rope active
- **WHEN** multi-rope effect is active AND player presses shoot
- **THEN** a new rope is created even if other ropes are already in flight
- **AND** up to 3 ropes can exist simultaneously

#### Scenario: Multi-rope effect expires
- **WHEN** multi-rope effect duration reaches 0
- **THEN** any ropes currently in flight continue to completion
- **AND** player reverts to single-rope limit for new shots

---

### Requirement: Speed boost effect increases player movement speed
The speed boost power-up SHALL increase the player's movement speed by 50% for 5 seconds.

#### Scenario: Player moves faster with speed boost
- **WHEN** speed boost effect is active
- **THEN** player movement speed is multiplied by 1.5
- **AND** player can cover more distance per frame

#### Scenario: Speed boost effect expires
- **WHEN** speed boost duration reaches 0
- **THEN** player movement speed returns to normal immediately

---

### Requirement: Shield effect grants temporary invincibility
The shield power-up SHALL prevent the player from dying on ball collision for 5 seconds. The player entity SHALL display a visual shield indicator while the effect is active.

#### Scenario: Player survives ball collision with shield
- **WHEN** shield effect is active AND player touches a ball
- **THEN** the player does NOT die (game over is NOT triggered)
- **AND** the ball continues its normal movement (ball is NOT destroyed)

#### Scenario: Shield effect expires
- **WHEN** shield duration reaches 0
- **THEN** player becomes vulnerable to ball collisions again
- **AND** the visual shield indicator is removed

---

### Requirement: Piercing rope effect passes through multiple balls
The piercing rope power-up SHALL cause the next rope fired to continue traveling upward after hitting a ball, destroying all balls it contacts along its path. The effect applies to one rope shot (not time-based). The effect SHALL be implemented by setting an `is_piercing` flag on the player that the rope system checks.

#### Scenario: Piercing rope hits multiple balls
- **WHEN** piercing rope effect is active AND rope collides with a ball
- **THEN** the ball is destroyed (triggers splitting if applicable)
- **AND** the rope continues traveling upward instead of being removed
- **AND** the rope can hit additional balls along its path

#### Scenario: Piercing rope reaches ceiling
- **WHEN** piercing rope reaches the ceiling boundary
- **THEN** the rope is removed normally
- **AND** the piercing effect is consumed (player's `is_piercing` flag is cleared)

---

### Requirement: Anchor rope effect attaches to ceiling
The anchor rope power-up SHALL cause the next rope fired to attach to the ceiling when it reaches it, remaining as a persistent vertical barrier until a ball collides with it. The effect applies to one rope shot. The effect SHALL be implemented by setting an `is_anchor` flag on the player that the rope system checks.

#### Scenario: Anchor rope reaches ceiling and stays
- **WHEN** anchor rope effect is active AND rope reaches the ceiling
- **THEN** the rope remains attached to the ceiling as a vertical barrier
- **AND** the player can immediately fire another rope (normal type)

#### Scenario: Ball hits anchored rope
- **WHEN** a ball collides with an anchored rope
- **THEN** the ball is destroyed (triggers splitting if applicable)
- **AND** the anchored rope is removed
- **AND** the player's `is_anchor` flag is cleared

---

### Requirement: Slow time effect reduces ball speed
The slow time power-up SHALL reduce all ball movement speeds to 25% of normal for 5 seconds. Both horizontal velocity and vertical velocity (including gravity effect) SHALL be scaled.

#### Scenario: Balls move slowly during slow time
- **WHEN** slow time effect is active
- **THEN** all balls move at 25% of their normal speed
- **AND** ball trajectories remain correct (just slower)

#### Scenario: Newly split balls are also slowed
- **WHEN** slow time effect is active AND a ball splits into smaller balls
- **THEN** the newly created balls also move at 25% speed
- **AND** the slow time multiplier applies to all balls regardless of when they were created

#### Scenario: Slow time effect expires
- **WHEN** slow time duration reaches 0
- **THEN** all balls return to normal speed immediately

---

### Requirement: Freeze effect stops all balls
The freeze power-up SHALL completely stop all ball movement for 3 seconds. Balls SHALL display a visual ice effect while frozen. Balls SHALL resume their pre-freeze velocity when the effect expires.

#### Scenario: Balls freeze completely
- **WHEN** freeze effect is active
- **THEN** all balls have zero velocity (no movement at all)
- **AND** balls display a visual ice crystal overlay

#### Scenario: Newly split balls during freeze are also frozen
- **WHEN** freeze effect is active AND a frozen ball is destroyed by a rope and splits
- **THEN** the newly created child balls start frozen (zero velocity)
- **AND** their initial split velocities are stored as pre-freeze velocities for restoration on expiry

#### Scenario: Freeze effect expires
- **WHEN** freeze duration reaches 0
- **THEN** all balls resume their pre-freeze velocity and direction
- **AND** the ice visual effect is removed

---

### Requirement: Expiration warning provides visual feedback
All time-based power-up effects SHALL display a flicker warning during the last 1.5 seconds before expiration. The player or effect visual SHALL flicker 3 times to signal impending expiration.

#### Scenario: Effect nearing expiration shows warning
- **WHEN** a time-based power-up has 1.5 seconds or less remaining
- **THEN** the active effect visual flickers 3 times over the remaining duration
- **AND** the player can anticipate the effect ending

#### Scenario: Non-time-based effects have no warning
- **WHEN** a piercing rope or anchor rope effect is active (shot-based, not time-based)
- **THEN** no flicker warning is displayed

---

### Requirement: All effects can be removed cleanly at once
The effects system SHALL provide a `remove_all_effects(player, balls)` method that clears ALL active power-up modifications from all entities. This SHALL be used on level transitions, game resets, and when replacing an active effect. Internally, `remove_all_effects` SHALL delegate to the individual remove methods for each effect type.

#### Scenario: Remove all effects on level transition
- **WHEN** `remove_all_effects(player, balls)` is called
- **THEN** player speed multiplier returns to 1.0, invincibility is removed, `is_piercing` and `is_anchor` flags are cleared, rope limit returns to 1
- **AND** all ball speed multipliers return to 1.0, frozen balls resume movement
- **AND** all power-up visual effects on entities are cleared

#### Scenario: Remove all effects during effect replacement
- **WHEN** player collects a new power-up while another is active
- **THEN** `remove_all_effects` is called before the new effect is applied
- **AND** entity states are fully restored to defaults before the new effect modifies them

---

### Requirement: Effects system exposes typed apply/remove methods
The effects module SHALL expose individual apply and remove methods per effect type, each accepting the target entities. Apply methods activate an effect; remove methods clean up all modifications for that effect. The manager can activate and deactivate specific effects by name.

#### Scenario: Apply methods have correct signatures
- **WHEN** the effects module is used by the power-up manager to activate an effect
- **THEN** the following apply methods SHALL be available:
- **AND** `apply_multi_rope(player, duration)` — sets `max_ropes` to 3 for simultaneous rope shooting
- **AND** `apply_speed_boost(player, duration)` — increases movement speed by 50%
- **AND** `apply_shield(player, duration)` — grants invincibility with visual aura
- **AND** `apply_piercing_rope(player)` — sets `is_piercing` flag for next rope (shot-based)
- **AND** `apply_anchor_rope(player)` — sets `is_anchor` flag for next rope (shot-based)
- **AND** `apply_slow_time(balls, duration)` — reduces ball speed to 25%
- **AND** `apply_freeze(balls, duration)` — stops all ball movement with ice visual

#### Scenario: Remove methods have correct signatures
- **WHEN** the effects module is used by the power-up manager to deactivate an effect
- **THEN** the following remove methods SHALL be available:
- **AND** `remove_multi_rope(player)` — restores `max_ropes` to 1
- **AND** `remove_speed_boost(player)` — restores speed multiplier to 1.0
- **AND** `remove_shield(player)` — removes invincibility and visual indicator
- **AND** `remove_piercing_rope(player)` — clears `is_piercing` flag
- **AND** `remove_anchor_rope(player)` — clears `is_anchor` flag
- **AND** `remove_slow_time(balls)` — restores all ball speed multipliers to 1.0
- **AND** `remove_freeze(balls)` — restores pre-freeze velocities and removes ice visual
- **AND** `remove_all_effects(player, balls)` — delegates to all individual remove methods
