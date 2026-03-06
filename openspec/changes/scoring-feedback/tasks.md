## 1. Configuration Setup

- [ ] 1.1 Add score popup configuration to src/config.py — popup lifetime, velocity, colors, and limits
- [ ] 1.2 Add BONUS_SCORE power-up type to power-up configuration — unlock level, rarity, color, and shape
- [ ] 1.3 Add bonus score values and spawn weights to scoring configuration

## 2. Score Popup System

- [ ] 2.1 Create ScorePopup class in src/entities/score_manager.py — position, velocity, lifetime, and animation methods
- [ ] 2.2 Implement popup update logic — position updates, gravity effects, and lifetime management
- [ ] 2.3 Add popup list management to ScoreManager — creation, cleanup, and active popup tracking
- [ ] 2.4 Implement popup fade-out calculation — alpha transparency based on age

## 3. Bonus Score Power-up Integration

- [ ] 3.1 Add BONUS_SCORE to PowerUpType enum in src/entities/power_up.py
- [ ] 3.2 Implement instant bonus score effect in src/entities/power_up_effects.py — apply_bonus_score method
- [ ] 3.3 Update PowerUpManager to handle bonus score spawning and collection
- [ ] 3.4 Ensure bonus score power-ups don't replace active effects or interfere with power-up timing

## 4. Scoring Event Integration

- [ ] 4.1 Modify ScoreManager.add_ball_score to create popups with ball position and points
- [ ] 4.2 Modify ScoreManager.add_power_up_score to create popups with power-up position and points
- [ ] 4.3 Add special handling for bonus score power-ups with distinct popup styling
- [ ] 4.4 Integrate combo multiplier display in popup text when active

## 5. UI Rendering Integration

- [ ] 5.1 Add popup rendering method to UIRenderer class — render_score_popups method
- [ ] 5.2 Implement popup text rendering with proper font sizing and centering
- [ ] 5.3 Add popup rendering to main game loop — call after entities but before HUD
- [ ] 5.4 Handle popup cleanup during level transitions and game state changes

## 6. Testing and Validation

- [ ] 6.1 Create unit tests for ScorePopup class — animation, lifetime, and position updates
- [ ] 6.2 Add tests for bonus score power-up spawning and collection
- [ ] 6.3 Test popup creation and cleanup with multiple simultaneous popups
- [ ] 6.4 Verify bonus score integration with existing scoring and combo systems
- [ ] 6.5 Manual playtest for visual feedback quality and performance impact

## 7. Documentation Updates

- [ ] 7.1 Update GLOSSARY.md with score popup and bonus score terminology
- [ ] 7.2 Update GAME_DESIGN.md with visual feedback mechanics
- [ ] 7.3 Update TECHNICAL_GLOSSARY.md with ScorePopup and bonus score entries
- [ ] 7.4 Document new configuration options in config.py comments
