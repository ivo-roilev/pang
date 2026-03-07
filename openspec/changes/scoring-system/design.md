## Context

The game currently has complete core mechanics with power-ups, ball physics, and level progression. All gameplay systems are functional and tested. The scoring system will be built on top of this stable foundation without modifying existing mechanics.

Current state:
- Game loop handles all gameplay events (ball destruction, power-up collection, level completion)
- UI system exists for rendering HUD elements (power-up overlay)
- Level management system tracks progression
- Entity systems are well-structured and event-driven
- Power-up system supports 6 duration-based effects but has no instant-reward options
- UIRenderer displays power-up overlay and can render text

## Goals / Non-Goals

**Goals:**
- Implement a comprehensive scoring system that awards points for gameplay actions
- Create combo multiplier system for skillful play
- Provide high score persistence and display
- Add real-time score HUD integration
- Track gameplay statistics for player improvement
- Add satisfying visual feedback for all scoring events
- Create instant-reward power-ups that don't interfere with existing power-up strategy
- Implement smooth popup animations with proper timing and visual hierarchy

**Non-Goals:**
- Modify core gameplay mechanics (ball physics, rope behavior, power-up effects)
- Implement online leaderboards or multiplayer features
- Create achievement system (future consideration)
- Add sound effects or audio integration
- Add complex particle systems for score feedback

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

### Popup Animation Architecture
**Decision**: Use entity-based popup objects with position, velocity, and lifetime tracking
**Rationale**: 
- Existing particle system provides proven animation patterns
- Entity approach allows easy management of multiple simultaneous popups
- Simple physics (gravity, velocity) creates natural floating effect
- Easy to extend with different colors, sizes, and behaviors
- **Dynamic duration scaling:** Larger scores display longer (1.2s max), smaller scores disappear quickly (0.5s min)
- **Clean text display:** No plus symbols, just the score value for minimal visual clutter

**Alternatives considered:**
- UI overlay with fixed positions → Less dynamic, doesn't follow game objects
- Tweening library → Overkill for simple animations
- Pre-rendered sprites → Less flexible for variable scores

### Bonus Score Power-up Design
**Decision**: Add BONUS_SCORE power-up type with instant effect and no duration
**Rationale**:
- Instant gratification without disrupting power-up strategy timing
- Gold color and star shape clearly communicate "bonus" nature
- 500 points provide meaningful reward without breaking balance
- Integrates cleanly with existing power-up spawning system

**Alternatives considered:**
- Multiplier power-up → Too complex, could disrupt existing balance
- Score-over-time power-up → Confusing with existing duration-based effects
- Special ball types → Would require ball system changes

### Color Coding Strategy
**Decision**: Use distinct colors for different score event types
**Rationale**:
- White (255,255,255) for ball destruction - neutral, clean
- Gold (255,215,0) for power-up collection - premium feel
- Bright gold for bonus scores - special distinction
- Colors map to existing game palette and are visually distinct

**Alternatives considered:**
- All same color → Less informative, harder to distinguish events
- Rainbow colors → Too chaotic, hard to read
- Gradient effects → Over-complex for quick feedback

### Popup Integration Points
**Decision**: Hook into existing scoring events rather than creating new triggers
**Rationale**:
- ScoreManager already handles all scoring events
- Existing event system is well-tested and reliable
- No need to modify game loop or collision detection
- Clean separation of concerns

### Power-Up Duplicate Prevention System
**Decision**: Implement smart re-rolling for different power-up types when duplicates would spawn
**Rationale**:
- **Prevents player frustration:** No more blocked power-up spawns when same type is active
- **Maintains game flow:** Always drops a power-up when possible types exist
- **Strategic depth:** Players can plan around existing power-ups instead of being blocked
- **Fair distribution:** Weighted random selection maintains balance across different types

**Implementation:**
```python
# If duplicate would be spawned:
for attempt in range(3):
    new_type = self._select_power_up_type()
    if new_type not in self._get_active_types():
        return new_type  # Use this different type
return None  # No alternatives available
```

**Alternatives considered:**
- Hard blocking of duplicates → Player frustration, unfair gameplay
- Always allow duplicates → Power-up stacking breaks game balance
- Complex priority systems → Over-engineering for current needs

## Risks / Trade-offs

**[Risk] Score Balance** → Finding right point values for engaging progression
**Mitigation**: Start with conservative values, adjust based on playtesting feedback

**[Risk] Performance Impact** → Additional HUD rendering and file I/O
**Mitigation**: Minimal JSON operations, efficient rendering integration

**[Risk] Scope Creep** → Adding too many features to "scoring system"
**Mitigation**: Strict adherence to proposal, defer statistics/expert features to future phases

**[Risk] Visual clutter** → Too many popups could overwhelm the screen
**Mitigation**: Limit popup lifetime to 2 seconds, implement maximum popup count, use fade-out effects

**[Risk] Popup performance impact** → Multiple animated popups could affect frame rate
**Mitigation**: Use simple physics calculations, limit active popups, efficient rendering with batch operations

**[Risk] Balance disruption** → Bonus score power-ups could make scoring too easy
**Mitigation**: Conservative point values (500), moderate spawn rate (5%), no combo multipliers on bonus scores

**[Risk] UI overlap** → Popups could interfere with existing HUD elements
**Mitigation**: Render popups in game world space, avoid HUD areas, use z-ordering

## Open Questions

- Should high scores be tracked per level or globally?
- What point values feel right for each action type?
- How aggressive should combo multiplier decay be?
- Should bonus score power-ups trigger combo multipliers?
- What's the optimal popup velocity and gravity for readability?
- Should popups show base points or total with combo multiplier?
- How many simultaneous popups is too many for readability?
