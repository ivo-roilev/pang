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
**Decision:** Implement unlimited ball size hierarchy (Small → Medium → Large, etc.) with each tier splitting into 2 of the next smaller tier.

**Rationale:** Removes arbitrary shirt-size terminology and allows unlimited scaling. Each ball size is clearly descriptive and the system can accommodate any size needed for level progression.

**Alternative Considered:** Fixed 5-tier system. Rejected because would limit level design flexibility and create arbitrary constraints.

### Countdown System Implementation
**Decision:** Implement countdown as dedicated game state with timed transitions rather than overlay UI.

**Rationale:** Integrates with existing state machine, ensures proper game flow control, and prevents input during countdown. State-based approach maintains consistency with existing game state patterns.

**Alternative Considered:** UI overlay during playing state. Rejected because would allow player movement during countdown and complicate input handling.

### Level Progression Algorithm
**Decision:** Use size-based progression pattern starting with Medium ball (Level 1: 1 Medium, Level 2: 1 Medium + 1 Small, Level 3: 1 Large, etc.).

**Implementation:** Level generation uses recursive binary decomposition:
1. Convert level number to a value (level + 1) to offset Small/Medium skipping
2. Find the largest power of 2 that fits within this value
3. Create a ball with size_level = power + 1
4. Recursively generate remaining balls with leftover size value

Example: Level 5 → value 6 → largest power of 2 is 4 → creates size_level 3 (Large) + recursively generates remaining size 2 (Medium)

**Rationale:** Starting with Medium ball provides immediate splitting action - players can hit the Medium ball and see it split into 2 Small balls that disappear. This creates immediate engagement with the multi-tier system. Binary decomposition ensures efficient progression without arbitrary configurations.

**Alternative Considered:** Starting with Large ball. Rejected because would require 2+ hits to see any splitting action, making initial gameplay less engaging.

### Recursive Direction Alternation
**Decision:** Generated balls at level start alternate their initial horizontal directions recursively during binary decomposition.

**Implementation:** Each recursively-generated ball receives the opposite x_direction of its parent:
- First ball (largest) uses direction based on its size_level parity
- Each subsequent smaller ball uses negated direction of previous generation
- Applied during `_generate_mathematical_level()` via recursive parameter passing

Example: Level 5 generates [Large(+1), Medium(-1)] with opposite directions

**Rationale:** Supports the game design requirement "Consecutive balls move in opposite horizontal directions" established in Phase 4. During gameplay, when larger balls split into 2 smaller balls via rope hit, they receive opposite directions. This pattern begins at level spawn, creating visual variety and gameplay complexity early.

**Alternative Considered:** Static direction assignment based solely on size_level parity. Rejected because wouldn't guarantee opposite directions for consecutive generated balls, only for split results.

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
4. Add todo item for Phase 6 to consider visual indicators for ball sizes

## Open Questions

- **What are the exact radius values for each ball size tier?** Smallest balls are 5px radius, each size is double the smaller one (5px, 10px, 20px, 40px, 80px, ...).
- **How does direction alternation work for level-generated balls?** Each recursively-generated ball during level composition receives the opposite x_direction of its predecessor, ensuring consecutive balls move in opposite directions.
- **Should there be visual indicators (colors, patterns) for different ball sizes?** Not now. Added todo item for Phase 6 polishing phase to consider that
- **How should the countdown display be positioned and styled?** Similarly to the `GAME OVER` message (centered, prominent text)
- **What happens if player loses during countdown - should it restart current level or go back?** During the countdown the game doesn't move. It starts movement after all the text disappears
