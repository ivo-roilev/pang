## 1. Foundation

- [x] 1.1 Create ScoreManager class in src/entities/score_manager.py
- [x] 1.2 Add scoring configuration to src/config.py
- [x] 1.3 Create high score storage file handling

## 2. Core Scoring Implementation

- [x] 2.1 Implement base scoring events (ball destruction, power-up collection)
- [x] 2.2 Add combo system with time-based multipliers
- [x] 2.3 Implement level completion bonuses
- [x] 2.4 Add score calculation and validation

## 3. Persistence Layer

- [x] 3.1 Implement JSON high score storage
- [x] 3.2 Add high score loading and validation
- [x] 3.3 Create fallback for corrupted/missing data

## 4. Statistics Tracking

- [ ] 4.1 Add gameplay statistics collection
- [ ] 4.2 Implement accuracy tracking (rope hits/misses)
- [ ] 4.3 Add session-based metrics aggregation

## 5. UI Integration

- [ ] 5.1 Create score HUD rendering in UIRenderer
- [ ] 5.2 Add combo multiplier visual feedback
- [ ] 5.3 Implement high score indicators
- [ ] 5.4 Add statistics display screen

## 6. Game Integration

- [x] 6.1 Wire ScoreManager into game loop
- [x] 6.2 Add scoring events to ball destruction
- [x] 6.3 Add scoring to power-up collection
- [ ] 6.4 Integrate level completion scoring
- [ ] 6.5 Connect combo system to gameplay actions

## 7. Testing

- [ ] 7.1 Create unit tests for ScoreManager
- [ ] 7.2 Add tests for high score persistence
- [ ] 7.3 Test combo system behavior
- [ ] 7.4 Verify UI rendering accuracy
- [ ] 7.5 Manual playtest for scoring balance

## 8. Documentation

- [ ] 8.1 Update GLOSSARY.md with scoring terminology
- [ ] 8.2 Update GAME_DESIGN.md with scoring mechanics
- [ ] 8.3 Update TECHNICAL_GLOSSARY.md with ScoreManager
- [ ] 8.4 Document scoring configuration options

## 9. Visual Feedback System

- [x] 9.1 Add score popup configuration to src/config.py — popup lifetime, velocity, colors, and limits
- [x] 9.2 Add BONUS_SCORE power-up type to power-up configuration — unlock level, rarity, color, and shape
- [x] 9.3 Add bonus score values and spawn weights to scoring configuration
- [x] 10.1 Implement score popup system with dynamic text size and duration based on score value
- [x] 10.2 Implement popup fade-out calculation — alpha transparency based on age
- [x] 10.3 Add popup list management to ScoreManager — creation, cleanup, and active popup tracking
- [x] 10.4 Implement popup update logic — position updates, gravity effects, and lifetime management
- [x] 10.5 Implement clean text display without plus symbols
- [x] 10.6 Add popup clearing on level completion and game restart

## 10. Score Popup Implementation

- [x] 10.1 Create ScorePopup class in src/entities/score_manager.py — position, velocity, lifetime, and animation methods
- [x] 10.2 Implement popup update logic — position updates, gravity effects, and lifetime management
- [x] 10.3 Add popup list management to ScoreManager — creation, cleanup, and active popup tracking
- [x] 10.4 Implement popup fade-out calculation — alpha transparency based on age

## 11. Bonus Score Power-up Implementation

- [x] 11.1 Add BONUS_SCORE to PowerUpType enum in src/entities/power_up.py
- [x] 11.2 Implement instant bonus score effect in src/entities/power_up_effects.py — apply_bonus_score method
- [x] 11.3 Update PowerUpManager to handle bonus score spawning and collection
- [x] 11.4 Ensure bonus score power-ups don't replace active effects or interfere with power-up timing
- [x] 11.5 Implement power-up duplicate prevention with smart re-rolling system

## 12. Scoring Event Integration

- [x] 12.1 Modify ScoreManager.add_ball_score to create popups with ball position and points
- [x] 12.2 Modify ScoreManager.add_power_up_score to create popups with power-up position and points
- [ ] 12.3 Add special handling for bonus score power-ups with distinct popup styling
- [ ] 12.4 Integrate combo multiplier display in popup text when active

## 13. UI Rendering Integration

- [x] 13.1 Add popup rendering method to UIRenderer class — render_score_popups method
- [ ] 13.2 Implement popup text rendering with proper font sizing and centering
- [x] 13.3 Add popup rendering to main game loop — call after entities but before HUD
- [ ] 13.4 Handle popup cleanup during level transitions and game state changes

## 9. Score Popup Configuration

- [ ] 9.1 Add score popup configuration to src/config.py — popup lifetime, velocity, colors, and limits
- [ ] 9.2 Add BONUS_SCORE power-up type to power-up configuration — unlock level, rarity, color, and shape
- [ ] 9.3 Add bonus score values and spawn weights to scoring configuration

## 10. Score Popup System

- [ ] 10.1 Create ScorePopup class in src/entities/score_manager.py — position, velocity, lifetime, and animation methods
- [ ] 10.2 Implement popup update logic — position updates, gravity effects, and lifetime management
- [ ] 10.3 Add popup list management to ScoreManager — creation, cleanup, and active popup tracking
- [ ] 10.4 Implement popup fade-out calculation — alpha transparency based on age

## 11. Bonus Score Power-up Integration

- [ ] 11.1 Add BONUS_SCORE to PowerUpType enum in src/entities/power_up.py
- [ ] 11.2 Implement instant bonus score effect in src/entities/power_up_effects.py — apply_bonus_score method
- [ ] 11.3 Update PowerUpManager to handle bonus score spawning and collection
- [ ] 11.4 Ensure bonus score power-ups don't replace active effects or interfere with power-up timing

## 12. Scoring Event Popup Integration

- [ ] 12.1 Modify ScoreManager.add_ball_score to create popups with ball position and points
- [ ] 12.2 Modify ScoreManager.add_power_up_score to create popups with power-up position and points
- [ ] 12.3 Add special handling for bonus score power-ups with distinct popup styling
- [ ] 12.4 Integrate combo multiplier display in popup text when active

## 13. Popup UI Rendering Integration

- [ ] 13.1 Add popup rendering method to UIRenderer class — render_score_popups method
- [ ] 13.2 Implement popup text rendering with proper font sizing and centering
- [ ] 13.3 Add popup rendering to main game loop — call after entities but before HUD
- [ ] 13.4 Handle popup cleanup during level transitions and game state changes

## 14. Feedback Testing and Validation

- [ ] 14.1 Create unit tests for ScorePopup class — animation, lifetime, and position updates
- [ ] 14.2 Add tests for bonus score power-up spawning and collection
- [ ] 14.3 Test popup creation and cleanup with multiple simultaneous popups
- [ ] 14.4 Verify bonus score integration with existing scoring and combo systems
- [ ] 14.5 Manual playtest for visual feedback quality and performance impact

## 15. Feedback Documentation Updates

- [ ] 15.1 Update GLOSSARY.md with score popup and bonus score terminology
- [ ] 15.2 Update GAME_DESIGN.md with visual feedback mechanics
- [ ] 15.3 Update TECHNICAL_GLOSSARY.md with ScorePopup and bonus score entries
- [ ] 15.4 Document new configuration options in config.py comments
