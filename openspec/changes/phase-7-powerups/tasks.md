## 1. Configuration & Foundation

- [x] 1.1 Add power-up configuration to src/config.py — define all 6 power-up types with unlock levels, rarity weights, durations, colors, and shapes
- [x] 1.2 Add spawn rate configuration — level-based spawn chance values (15%/20%/25%/30%) and power-up entity settings (size, gravity, lifetime)

## 2. Power-Up Entity

- [x] 2.1 Create `src/entities/power_up.py` — PowerUp entity class with position, type, velocity, lifetime timer, and collision bounds
- [x] 2.2 Implement gravity-based falling movement and ground collision — power-up falls downward each frame, stops at ground boundary
- [x] 2.3 Implement auto-despawn after 10-second lifetime — remove entity when timer expires
- [x] 2.4 Add distinct visual rendering per type — unique color and geometric shape for each of the 6 power-up types at 20×20px
- [x] 2.5 Add bobbing animation — sinusoidal vertical oscillation overlaid on gravity fall for visual distinction (render-only, no collision effect)

## 3. Power-Up Manager

- [x] 3.1 Create `src/entities/power_up_manager.py` — PowerUpManager class that owns the full power-up lifecycle
- [x] 3.2 Implement level-based unlock tracking — determine which power-up types are available at the current level
- [x] 3.3 Implement spawn chance calculation — roll spawn probability based on current level range and select type by weighted rarity from unlocked pool
- [x] 3.4 Implement spawn-from-ball-destruction — create power-up entity at destroyed ball's position (with ±10px random horizontal offset) when spawn roll succeeds
- [x] 3.5 Implement collection detection — check player-powerup collision each frame, activate effect on contact
- [x] 3.6 Implement active effect tracking and expiration — track current effect type, duration countdown, and clean removal on expiry
- [x] 3.7 Implement non-stacking replacement — when collecting a new power-up while one is active, remove current effect before activating new one

## 4. Power-Up Effects

- [x] 4.1 Create `src/entities/power_up_effects.py` — PowerUpEffects module with apply/remove methods for each effect type
- [x] 4.2 Implement multi-rope effect — set player max_ropes to 3, restore to 1 on removal
- [x] 4.3 Implement speed boost effect — set player speed multiplier to 1.5, restore to 1.0 on removal
- [x] 4.4 Implement shield effect — set player invincible flag to True, restore to False on removal
- [x] 4.5 ~~Implement piercing rope effect~~ (removed in task 12.1)
- [x] 4.6 Implement anchor rope effect — set player anchor_rope flag, persistent until replaced
- [x] 4.7 Implement slow time effect — set ball speed multiplier to 0.25 on all balls, restore to 1.0 on removal
- [x] 4.8 Implement freeze effect — store ball velocities, set to zero, restore on removal; add frozen visual state
- [x] 4.9 Implement `remove_all_effects(player, balls)` — clean removal of all active modifications for level transitions and game resets

## 5. Player Integration

- [x] 5.1 Add power-up state attributes to `src/entities/player.py` — speed_multiplier, is_invincible, max_ropes, anchor_rope flags
- [x] 5.2 Apply speed multiplier to player movement calculation — multiply base PLAYER_SPEED by speed_multiplier each frame
- [x] 5.3 Add shield collision bypass — skip game-over trigger when is_invincible is True during ball-player collision
- [x] 5.4 Add visual feedback for active power-ups — shield aura rendering, speed trail effect

## 6. Rope System Enhancement

- [x] 6.1 Refactor rope tracking from single reference to list in `src/entities/rope.py` and `src/game.py` — support multiple simultaneous ropes
- [x] 6.2 Implement multi-rope shooting — allow new rope creation when ropes exist (up to max_ropes limit)
- [x] 6.3 ~~Implement piercing rope behavior~~ (removed in task 12.1)
- [x] 6.4 Implement anchor rope behavior — on ceiling contact, rope persists as static barrier until ball collision destroys it
- [x] 6.5 Add visual distinction for special rope types — different color for anchored ropes

## 7. Ball System Enhancement

- [x] 7.1 Add speed_multiplier attribute to ball entity in `src/entities/ball.py` — scale horizontal velocity and gravity effect by multiplier
- [x] 7.2 Add freeze state to ball entity — frozen flag, stored pre-freeze velocities, zero velocity while frozen
- [x] 7.3 Add visual effects for ball states — ice crystal overlay when frozen, slow-motion visual tint when slowed

## 8. UI Rendering

- [x] 8.1 Create `src/rendering/ui_renderer.py` — UIRenderer class for power-up HUD overlay
- [x] 8.2 Implement active power-up icon display — render current power-up's color and shape in top-right corner
- [x] 8.3 Implement duration timer bar — horizontal bar below icon showing remaining time as proportion of total
- [x] 8.4 Implement expiration flicker warning — 3× flicker during last 1.5 seconds of time-based effects
- [x] 8.5 Implement collection particle burst — trigger particle effect at power-up position on collection using power-up's color

## 9. Game Loop Integration

- [x] 9.1 Instantiate PowerUpManager in `src/game.py` and wire into game loop — call update() each frame
- [x] 9.2 Wire power-up spawning to ball destruction — call spawn_from_ball() when rope-ball collision destroys a ball
- [x] 9.3 Add power-up entity rendering — render falling power-ups during game render phase
- [x] 9.4 Add UI rendering — render power-up HUD overlay after game entities
- [x] 9.5 Handle power-up state on level transitions — clear active effects and power-up entities on level change

## 10. Testing & Documentation

- [x] 10.1 Add unit tests for PowerUp entity — creation, gravity movement, despawn timer, collision bounds
- [x] 10.2 Add unit tests for PowerUpManager — spawn chance calculation, level unlocks, weighted type selection, collection, expiration
- [x] 10.3 Add unit tests for PowerUpEffects — each of the 6 effects applies and removes correctly, state restoration
- [x] 10.4 Add unit tests for player integration — speed multiplier, invincibility, multi-rope limit
- [x] 10.5 Add unit tests for rope enhancements — multi-rope tracking, anchor persistence
- [x] 10.6 Add unit tests for ball enhancements — speed multiplier, freeze/restore velocity
- [x] 10.7 Manual playtest for balance and feel — verify spawn rates, effect durations, visual clarity, strategic depth
- [x] 10.8 Update GLOSSARY.md and TECHNICAL_GLOSSARY.md with power-up terminology

## 11. Post-Implementation Gameplay Adjustments

- [x] 11.1 Fix power-up floating — disable bobbing animation once power-up lands on ground (`on_ground` flag stops oscillation; bob only while falling)
- [x] 11.2 Add despawn flicker — power-up blinks 5 times during the `POWER_UP_EXPIRY_WARNING` window before disappearing (alternating visible/invisible phases)
- [x] 11.3 Hide mouse cursor — call `pygame.mouse.set_visible(False)` during game init to hide cursor over the game window
- [x] 11.4 Any-key countdown skip — add `is_any_key_pressed()` edge-triggered method to InputHandler; replace `is_shoot_pressed()` in all three countdown states (`update_initial_welcome`, `update_countdown`, `update_level_complete_pause`)
- [x] 11.5 One power-up at a time — guard `spawn_from_ball()` to skip spawning when any power-up entity exists on the field OR an effect is currently active on the player

## 12. Power-Up Rebalance

- [x] 12.1 Remove Piercing Rope power-up entirely — delete from PowerUpType enum, config, PowerUpEffects, player flag, rope flag, game.py branches, and all tests
- [x] 12.2 Make Multi-Rope permanent — change config duration from 5.0 to None (no time-based expiry, persists until replaced)
- [x] 12.3 Make Anchor Rope permanent — stop consuming anchor_rope flag per shot in game.py; all ropes fired while effect active are anchor ropes
- [x] 12.4 Shift unlock levels — Anchor Rope 11→9, Slow Time 13→11, Freeze 15→13 (fill gap from Piercing removal)
- [x] 12.5 Update documentation — GLOSSARY.md, GAME_DESIGN.md, DECISIONS.md, TECHNICAL_GLOSSARY.md, tasks.md

## 13. Game Restart System

- [x] 13.1 Add game restart from game over — `update_game_over()` tracks 3 key presses within 2-second timeout window, calls `restart_game()` on trigger
- [x] 13.2 Implement full state reset — `restart_game()` resets level manager, balls, power-ups, player position/state, ropes, camera, particles, and returns to initial welcome
- [x] 13.3 Wire game over update into main loop — `update()` dispatches to `update_game_over()` when state is "game_over"
