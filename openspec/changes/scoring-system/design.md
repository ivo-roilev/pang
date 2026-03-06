## Context

The game currently has complete core mechanics with power-ups, ball physics, and level progression. All gameplay systems are functional and tested. The scoring system will be built on top of this stable foundation without modifying existing mechanics.

Current state:
- Game loop handles all gameplay events (ball destruction, power-up collection, level completion)
- UI system exists for rendering HUD elements (power-up overlay)
- Level management system tracks progression
- Entity systems are well-structured and event-driven

## Goals / Non-Goals

**Goals:**
- Implement a comprehensive scoring system that awards points for gameplay actions
- Create combo multiplier system for skillful play
- Provide high score persistence and display
- Add real-time score HUD integration
- Track gameplay statistics for player improvement

**Non-Goals:**
- Modify core gameplay mechanics (ball physics, rope behavior, power-up effects)
- Implement online leaderboards or multiplayer features
- Create achievement system (future consideration)
- Add sound effects or audio integration

## Decisions

### Score Calculation Architecture
**Decision**: Use event-driven scoring with centralized ScoreManager
**Rationale**: 
- Existing game systems are already event-driven (ball destruction, power-up collection)
- Centralized ScoreManager avoids scattered score logic across entities
- Easy to extend with new scoring events later
- Clean separation of concerns (gameplay vs scoring)

**Alternatives considered**:
- Scattered scoring in each entity class → Would duplicate logic, hard to maintain
- Component-based scoring on entities → Over-engineering for current needs
- Global score variables → No persistence, hard to test, poor separation

### Persistence Strategy
**Decision**: JSON file storage in user's home directory
**Rationale**:
- Simple, human-readable, no external dependencies
- Cross-platform compatible
- Easy to implement with Python's json module
- Can be extended later for cloud sync

**Alternatives considered**:
- SQLite database → Overkill for just high scores
- Binary format → Not human-readable, platform-specific
- Registry storage → Windows-only, complex

### Combo System Design
**Decision**: Time-based combo window with exponential multiplier decay
**Rationale**:
- Rewards rapid successive actions without punishing players unfairly
- Exponential decay (2x, 3x, 4x) provides exciting feedback
- 2-second window balances accessibility with skill requirement
- Reset on non-scoring action prevents indefinite combos

**Alternatives considered**:
- Fixed multiplier thresholds → Less dynamic, punishing
- Linear multiplier growth → Less exciting feedback
- Action-specific combos → Over-complex for current scope

## Risks / Trade-offs

**[Risk] Score Balance** → Finding right point values for engaging progression
**Mitigation**: Start with conservative values, adjust based on playtesting feedback

**[Risk] Performance Impact** → Additional HUD rendering and file I/O
**Mitigation**: Minimal JSON operations, efficient rendering integration

**[Risk] Scope Creep** → Adding too many features to "scoring system"
**Mitigation**: Strict adherence to proposal, defer statistics/expert features to future phases

## Open Questions

- Should high scores be tracked per level or globally?
- What point values feel right for each action type?
- How aggressive should combo multiplier decay be?
