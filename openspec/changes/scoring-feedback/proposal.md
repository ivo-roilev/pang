## Why

The current scoring system lacks visual feedback, making score gains feel invisible and unrewarding. Players see their score increase in the HUD but don't get satisfying visual confirmation when they destroy balls or collect power-ups. Additionally, the power-up system could benefit from instant-reward power-ups that provide immediate gratification without disrupting the strategic timing of existing power-ups.

## What Changes

- **Visual Score Popups**: Display floating text showing points earned when balls are destroyed or power-ups are collected
- **Bonus Score Power-ups**: Add new instant-effect power-ups that award bonus points immediately upon collection
- **Popup Animation System**: Create animated score text that floats upward and fades out over 2 seconds
- **Color-coded Feedback**: Different colors for different score events (white for balls, gold for power-ups, special colors for bonus scores)
- **Combo Multiplier Display**: Show combo multiplier in score popups when active

## Capabilities

### New Capabilities
- `score-popups`: Visual feedback system displaying floating score text with animations
- `bonus-score-powerups`: Instant-effect power-ups that award bonus points without duration

### Modified Capabilities
- `scoring`: Extend existing scoring system to trigger visual feedback events

## Impact

**Affected Code:**
- `src/entities/score_manager.py` - Add popup creation and management
- `src/entities/power_up_manager.py` - Add bonus score power-up type
- `src/entities/power_up_effects.py` - Add instant bonus score effect
- `src/rendering/ui_renderer.py` - Add popup rendering to UI overlay
- `src/config.py` - Add popup and bonus score configuration

**New Dependencies:**
- Popup animation system with position, velocity, and lifetime tracking
- Color configuration for different score event types

**Systems Integration:**
- Score popups integrate with existing scoring events (ball destruction, power-up collection)
- Bonus score power-ups integrate with existing power-up spawning and collection systems
- Popup rendering integrates with existing UI rendering pipeline
