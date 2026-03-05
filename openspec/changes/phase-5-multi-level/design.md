## Context

The game currently implements a single-level experience with basic ball splitting mechanics. Phase 4 established the foundation with BallManager, win conditions, and two-tier ball splitting. The current state machine handles "playing", "game_over", and "level_win" states, but level_win simply displays a message without progression.

The existing ball system uses a simple two-tier approach (large → small) with fixed configuration. Players can complete the level but there's no path forward for continued engagement or skill development.

## Goals / Non-Goals

**Goals:**
- Transform single-level game into progressive multi-level experience
- Implement multi-tier ball size hierarchy (XL → L → M → S → XS) for cascading complexity
- Add smooth countdown transitions between levels for rhythmic pacing
- Create unlimited progression path capped only by player skill
- Maintain existing game mechanics while extending them

**Non-Goals:**
- Visual effects or polish (Phase 6)
- Scoring system or persistence (Phase 7)
- Level selection menu or saved progression
- Sound effects or audio feedback

## Decisions

### Level Management Architecture
**Decision:** Create dedicated LevelManager class instead of adding level logic to Game class.

**Rationale:** Separates concerns, makes level progression logic testable, and keeps Game class focused on orchestration. LevelManager can handle ball configuration generation, progression tracking, and transition timing independently.

**Alternative Considered:** Add level progression directly to Game class. Rejected because would increase Game class complexity and make level logic harder to test.

### Multi-tier Ball Size System
**Decision:** Implement 5-tier ball hierarchy (XL, L, M, S, XS) with each tier splitting into 2 of the next smaller tier.

**Rationale:** Creates natural difficulty scaling where larger balls require more hits to eliminate (XL = 4 hits, L = 3 hits, M = 2 hits, S/XS = 1 hit). This provides clear visual feedback and predictable complexity progression.

**Alternative Considered:** 3-tier system (L, M, S). Rejected because limited progression depth and less interesting cascading behavior.

### Countdown System Implementation
**Decision:** Implement countdown as dedicated game state with timed transitions rather than overlay UI.

**Rationale:** Integrates with existing state machine, ensures proper game flow control, and prevents input during countdown. State-based approach maintains consistency with existing game state patterns.

**Alternative Considered:** UI overlay during playing state. Rejected because would allow player movement during countdown and complicate input handling.

### Level Progression Algorithm
**Decision:** Use size-based progression pattern (Level 1: 1M, Level 2: 1M+1S, Level 3: 1L, Level 4: 1L+1S, etc.) rather than simple count increase.

**Rationale:** Creates varied gameplay experiences - some levels have many small targets (easier hits, more shots), others have fewer large targets (harder hits, fewer shots). This provides strategic variety beyond pure difficulty scaling.

**Alternative Considered:** Linear increase (Level N has N balls). Rejected because creates repetitive gameplay and doesn't leverage multi-tier system effectively.

### Ball Size Configuration
**Decision:** Define ball sizes as radius multiples of base size with clear visual distinction.

**Rationale:** Maintains visual clarity while providing mathematical progression. Size differences will be immediately apparent to players, supporting quick decision-making during gameplay.

**Alternative Considered:** Arbitrary size values. Rejected because would create inconsistent visual feedback and make size-based strategy less intuitive.

## Risks / Trade-offs

### Performance with Many Balls
**Risk:** Higher levels with XL balls could create 16+ balls on screen simultaneously, potentially impacting 60 FPS target.

**Mitigation:** Implement performance monitoring and optimize ball rendering/collision detection. Consider object pooling for frequent ball creation/destruction.

### Complexity Curve Management
**Risk:** Unlimited progression might create difficulty spikes that frustrate players.

**Mitigation:** Size-based progression naturally creates gradual complexity. Monitor playtesting to ensure smooth difficulty curve.

### State Management Complexity
**Risk:** Adding countdown states increases state machine complexity and potential for state transition bugs.

**Mitigation:** Clearly document state transitions and add comprehensive tests for all state flows, especially edge cases.

### Ball Size Visual Clarity
**Risk:** 5 ball sizes might be difficult to distinguish visually, especially during fast gameplay.

**Mitigation:** Use clear size ratios (each tier ~70% of previous) and consider color differentiation if needed.

## Migration Plan

### Phase 5.1: Foundation
1. Create LevelManager class with basic level tracking
2. Extend Ball class with multi-tier size support
3. Update BallManager for multiple size categories

### Phase 5.2: Level Logic
1. Implement size-based progression algorithm
2. Add countdown system and new game states
3. Integrate LevelManager into Game class

### Phase 5.3: Ball Mechanics
1. Implement multi-tier splitting logic
2. Update collision detection for all size tiers
3. Add opposite-direction movement patterns

### Phase 5.4: Polish & Integration
1. Refine timing and pacing
2. Add comprehensive testing
3. Performance optimization for high ball counts

## Open Questions

- What are the exact radius values for each ball size tier?
- Should there be visual indicators (colors, patterns) for different ball sizes?
- How should the countdown display be positioned and styled?
- What happens if player loses during countdown - should it restart current level or go back?
