## Context

The game currently has a basic scoring system but lacks visual feedback for score events. Players earn points for destroying balls and collecting power-ups, but these events feel unsatisfying without visual confirmation. The existing power-up system supports duration-based effects but has no instant-reward options. The UI rendering system is already capable of overlay elements (power-up HUD) and can be extended to support animated text overlays.

Current state:
- ScoreManager handles point calculation and persistence
- Power-up system supports 6 duration-based effects
- UIRenderer displays power-up overlay and can render text
- Game loop provides event hooks for ball destruction and power-up collection

## Goals / Non-Goals

**Goals:**
- Add satisfying visual feedback for all scoring events
- Create instant-reward power-ups that don't interfere with existing power-up strategy
- Implement smooth popup animations with proper timing and visual hierarchy
- Maintain performance with minimal impact on game loop

**Non-Goals:**
- Modify core scoring calculations or balance
- Change existing power-up mechanics
- Add sound effects or audio feedback
- Implement complex particle systems for score feedback

## Decisions

### Popup Animation Architecture
**Decision**: Use entity-based popup objects with position, velocity, and lifetime tracking
**Rationale**: 
- Existing particle system provides proven animation patterns
- Entity approach allows easy management of multiple simultaneous popups
- Simple physics (gravity, velocity) creates natural floating effect
- Easy to extend with different colors, sizes, and behaviors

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

### Integration Points
**Decision**: Hook into existing scoring events rather than creating new triggers
**Rationale**:
- ScoreManager already handles all scoring events
- Existing event system is well-tested and reliable
- No need to modify game loop or collision detection
- Clean separation of concerns

**Alternatives considered:**
- New event system → Duplicate functionality, more complexity
- Direct integration in game entities → Scattered logic, hard to maintain

## Risks / Trade-offs

**[Risk] Visual clutter** → Too many popups could overwhelm the screen
**Mitigation**: Limit popup lifetime to 2 seconds, implement maximum popup count, use fade-out effects

**[Risk] Performance impact** → Multiple animated popups could affect frame rate
**Mitigation**: Use simple physics calculations, limit active popups, efficient rendering with batch operations

**[Risk] Balance disruption** → Bonus score power-ups could make scoring too easy
**Mitigation**: Conservative point values (500), moderate spawn rate (5%), no combo multipliers on bonus scores

**[Risk] UI overlap** → Popups could interfere with existing HUD elements
**Mitigation**: Render popups in game world space, avoid HUD areas, use z-ordering

## Open Questions

- Should bonus score power-ups trigger combo multipliers?
- What's the optimal popup velocity and gravity for readability?
- Should popups show base points or total with combo multiplier?
- How many simultaneous popups is too many for readability?

## Migration Plan

1. Add popup configuration to config.py
2. Create ScorePopup class in score_manager.py
3. Add BONUS_SCORE power-up type to power-up system
4. Integrate popup creation into existing scoring events
5. Extend UIRenderer to handle popup rendering
6. Test with various score scenarios and adjust timing/colors
