## Why

The game currently lacks a scoring system, which limits player motivation and long-term engagement. While the core gameplay loop is complete with power-ups, levels, and win conditions, players have no way to track their performance, compete for high scores, or measure improvement over time. This is a fundamental gap in making Pang feel like a complete arcade experience.

Adding scoring now provides several benefits:
- **Player Motivation**: Gives players concrete goals beyond just completing levels
- **Replay Value**: Encourages players to master levels for higher scores
- **Arcade Authenticity**: Scoring is essential for the classic arcade feel
- **Foundation for Features**: Enables future features like achievements, leaderboards, and unlockables

The timing is ideal because all core gameplay mechanics are implemented and stable, allowing scoring to be layered on top without disrupting existing systems.

## What Changes

- **Add Score Manager**: New component to track points, multipliers, and statistics
- **Scoring Events**: Points awarded for ball splits, power-up collection, speed bonuses, and level completion
- **Combo System**: Chain bonus for rapid successive actions (multiple ball splits, quick power-up collection)
- **High Score Storage**: Local persistence of best scores per level and overall
- **Score Display**: Real-time HUD overlay showing current score, combo multiplier, and high score
- **Statistics Tracking**: Games played, balls destroyed, power-ups collected, accuracy metrics

## Capabilities

### New Capabilities

- **scoring**: Core scoring system with points, multipliers, combos, and persistence
- **high-scores**: Local storage and display of best performance records
- **statistics**: Gameplay metrics tracking for player improvement

### Modified Capabilities

None - this is purely additive functionality

## Impact

**Affected Code:**
- `src/game.py` - integrate ScoreManager into game loop
- `src/entities/` - add scoring events to ball destruction, power-up collection
- `src/rendering/` - add score HUD rendering
- `src/` - new ScoreManager class

**New Dependencies:**
- JSON file I/O for high score persistence
- Additional HUD rendering for score display

**Systems Integration:**
- Scoring events hook into existing gameplay (ball splits, power-up collection, level completion)
- Score display integrates with existing UI rendering system
- High score system integrates with existing level management
