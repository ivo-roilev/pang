## Why

The game currently lacks a scoring system, which limits player motivation and long-term engagement. While the core gameplay loop is complete with power-ups, levels, and win conditions, players have no way to track their performance, compete for high scores, or measure improvement over time. This is a fundamental gap in making Pang feel like a complete arcade experience.

Adding scoring now provides several benefits:
- **Player Motivation**: Gives players concrete goals beyond just completing levels
- **Replay Value**: Encourages players to master levels for higher scores
- **Arcade Authenticity**: Scoring is essential for the classic arcade feel
- **Foundation for Features**: Enables future features like achievements, leaderboards, and unlockables

Beyond the core scoring mechanics, the system also lacks visual feedback — players see their score increase in the HUD but don't get satisfying visual confirmation when they destroy balls or collect power-ups. Additionally, the power-up system could benefit from instant-reward power-ups that provide immediate gratification without disrupting the strategic timing of existing power-ups.

The timing is ideal because all core gameplay mechanics are implemented and stable, allowing scoring to be layered on top without disrupting existing systems.

## What Changes

- **Add Score Manager**: New component to track points, multipliers, and statistics
- **Scoring Events**: Points awarded for ball splits, power-up collection, speed bonuses, and level completion
- **Combo System**: Chain bonus for rapid successive actions (multiple ball splits, quick power-up collection)
- **High Score Storage**: Local persistence of best scores per level and overall
- **Score Display**: Real-time HUD overlay showing current score, combo multiplier, and high score
- **Statistics Tracking**: Games played, balls destroyed, power-ups collected, accuracy metrics
- **Visual Score Popups**: Display floating text showing points earned when balls are destroyed or power-ups are collected
- **Bonus Score Power-ups**: Add new instant-effect power-ups that award bonus points immediately upon collection
- **Popup Animation System**: Create animated score text that floats upward and fades out over 2 seconds
- **Color-coded Feedback**: Different colors for different score events (white for balls, gold for power-ups, special colors for bonus scores)

## Capabilities

### New Capabilities

- **scoring**: Core scoring system with points, multipliers, combos, and persistence
- **high-scores**: Local storage and display of best performance records
- **statistics**: Gameplay metrics tracking for player improvement
- **score-popups**: Visual feedback system displaying floating score text with animations
- **bonus-score-powerups**: Instant-effect power-ups that award bonus points without duration

### Modified Capabilities

None - this is purely additive functionality

## Impact

**Affected Code:**
- `src/game.py` - integrate ScoreManager into game loop
- `src/entities/` - add scoring events to ball destruction, power-up collection
- `src/entities/score_manager.py` - add popup creation and management
- `src/entities/power_up_manager.py` - add bonus score power-up type
- `src/entities/power_up_effects.py` - add instant bonus score effect
- `src/rendering/` - add score HUD rendering
- `src/rendering/ui_renderer.py` - add popup rendering to UI overlay
- `src/config.py` - add popup and bonus score configuration
- `src/` - new ScoreManager class

**New Dependencies:**
- JSON file I/O for high score persistence
- Additional HUD rendering for score display
- Popup animation system with position, velocity, and lifetime tracking
- Color configuration for different score event types

**Systems Integration:**
- Scoring events hook into existing gameplay (ball splits, power-up collection, level completion)
- Score display integrates with existing UI rendering system
- High score system integrates with existing level management
- Score popups integrate with existing scoring events (ball destruction, power-up collection)
- Bonus score power-ups integrate with existing power-up spawning and collection systems
- Popup rendering integrates with existing UI rendering pipeline
