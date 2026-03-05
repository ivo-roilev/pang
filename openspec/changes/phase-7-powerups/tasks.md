## 1. Configuration & Foundation

- [ ] 1.1 Add power-up configuration to `src/config.py` — define all 7 power-up types with unlock levels, rarity weights, durations, colors, and shapes
- [ ] 1.2 Add spawn rate configuration — level-based spawn chance values (15%/20%/25%/30%) and power-up entity settings (size, gravity, lifetime)

## 2. Power-Up Entity

- [ ] 2.1 Create `src/entities/power_up.py` — PowerUp entity class with position, type, velocity, lifetime timer, and collision bounds
- [ ] 2.2 Implement gravity-based falling movement and ground collision — power-up falls downward each frame, stops at ground boundary
- [ ] 2.3 Implement auto-despawn after 10-second lifetime — remove entity when timer expires
- [ ] 2.4 Add distinct visual rendering per type — unique color and geometric shape for each of the 7 power-up types at 20×20px
- [ ] 2.5 Add bobbing animation — sinusoidal vertical oscillation overlaid on gravity fall for visual distinction (render-only, no collision effect)

## 3. Power-Up Manager

- [ ] 3.1 Create `src/entities/power_up_manager.py` — PowerUpManager class that owns the full power-up lifecycle
- [ ] 3.2 Implement level-based unlock tracking — determine which power-up types are available at the current level
- [ ] 3.3 Implement spawn chance calculation — roll spawn probability based on current level range and select type by weighted rarity from unlocked pool
- [ ] 3.4 Implement spawn-from-ball-destruction — create power-up entity at destroyed ball's position (with ±10px random horizontal offset) when spawn roll succeeds
- [ ] 3.5 Implement collection detection — check player-powerup collision each frame, activate effect on contact
- [ ] 3.6 Implement active effect tracking and expiration — track current effect type, duration countdown, and clean removal on expiry
- [ ] 3.7 Implement non-stacking replacement — when collecting a new power-up while one is active, remove current effect before activating new one

## 4. Power-Up Effects

- [ ] 4.1 Create `src/entities/power_up_effects.py` — PowerUpEffects module with apply/remove methods for each effect type
- [ ] 4.2 Implement multi-rope effect — set player max_ropes to 3, restore to 1 on removal
- [ ] 4.3 Implement speed boost effect — set player speed multiplier to 1.5, restore to 1.0 on removal
- [ ] 4.4 Implement shield effect — set player invincible flag to True, restore to False on removal
- [ ] 4.5 Implement piercing rope effect — set player piercing_rope flag, consume on rope fire
- [ ] 4.6 Implement anchor rope effect — set player anchor_rope flag, consume on rope fire
- [ ] 4.7 Implement slow time effect — set ball speed multiplier to 0.25 on all balls, restore to 1.0 on removal
- [ ] 4.8 Implement freeze effect — store ball velocities, set to zero, restore on removal; add frozen visual state
- [ ] 4.9 Implement `remove_all_effects(player, balls)` — clean removal of all active modifications for level transitions and game resets

## 5. Player Integration

- [ ] 5.1 Add power-up state attributes to `src/entities/player.py` — speed_multiplier, is_invincible, max_ropes, piercing_rope, anchor_rope flags
- [ ] 5.2 Apply speed multiplier to player movement calculation — multiply base PLAYER_SPEED by speed_multiplier each frame
- [ ] 5.3 Add shield collision bypass — skip game-over trigger when is_invincible is True during ball-player collision
- [ ] 5.4 Add visual feedback for active power-ups — shield aura rendering, speed trail effect

## 6. Rope System Enhancement

- [ ] 6.1 Refactor rope tracking from single reference to list in `src/entities/rope.py` and `src/game.py` — support multiple simultaneous ropes
- [ ] 6.2 Implement multi-rope shooting — allow new rope creation when ropes exist (up to max_ropes limit)
- [ ] 6.3 Implement piercing rope behavior — on ball collision, destroy ball but keep rope alive and continue upward
- [ ] 6.4 Implement anchor rope behavior — on ceiling contact, rope persists as static barrier until ball collision destroys it
- [ ] 6.5 Add visual distinction for special rope types — different colors or effects for piercing and anchored ropes

## 7. Ball System Enhancement

- [ ] 7.1 Add speed_multiplier attribute to ball entity in `src/entities/ball.py` — scale horizontal velocity and gravity effect by multiplier
- [ ] 7.2 Add freeze state to ball entity — frozen flag, stored pre-freeze velocities, zero velocity while frozen
- [ ] 7.3 Add visual effects for ball states — ice crystal overlay when frozen, slow-motion visual tint when slowed

## 8. UI Rendering

- [ ] 8.1 Create `src/rendering/ui_renderer.py` — UIRenderer class for power-up HUD overlay
- [ ] 8.2 Implement active power-up icon display — render current power-up's color and shape in top-right corner
- [ ] 8.3 Implement duration timer bar — horizontal bar below icon showing remaining time as proportion of total
- [ ] 8.4 Implement expiration flicker warning — 3× flicker during last 1.5 seconds of time-based effects
- [ ] 8.5 Implement collection particle burst — trigger particle effect at power-up position on collection using power-up's color

## 9. Game Loop Integration

- [ ] 9.1 Instantiate PowerUpManager in `src/game.py` and wire into game loop — call update() each frame
- [ ] 9.2 Wire power-up spawning to ball destruction — call spawn_from_ball() when rope-ball collision destroys a ball
- [ ] 9.3 Add power-up entity rendering — render falling power-ups during game render phase
- [ ] 9.4 Add UI rendering — render power-up HUD overlay after game entities
- [ ] 9.5 Handle power-up state on level transitions — clear active effects and power-up entities on level change

## 10. Testing & Documentation

- [ ] 10.1 Add unit tests for PowerUp entity — creation, gravity movement, despawn timer, collision bounds
- [ ] 10.2 Add unit tests for PowerUpManager — spawn chance calculation, level unlocks, weighted type selection, collection, expiration
- [ ] 10.3 Add unit tests for PowerUpEffects — each of the 7 effects applies and removes correctly, state restoration
- [ ] 10.4 Add unit tests for player integration — speed multiplier, invincibility, multi-rope limit
- [ ] 10.5 Add unit tests for rope enhancements — multi-rope tracking, piercing behavior, anchor persistence
- [ ] 10.6 Add unit tests for ball enhancements — speed multiplier, freeze/restore velocity
- [ ] 10.7 Manual playtest for balance and feel — verify spawn rates, effect durations, visual clarity, strategic depth
- [ ] 10.8 Update GLOSSARY.md and TECHNICAL_GLOSSARY.md with power-up terminology
