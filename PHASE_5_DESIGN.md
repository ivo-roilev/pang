# Phase 5: Multi-level & Variants

## Overview

Phase 5 introduces a progressive level system with automatic difficulty scaling through ball count and size variations. The system uses a countdown timer for smooth level transitions and provides clear feedback for level progression.

## Level Progression Algorithm

### Core Logic
The game follows a simple but elegant progression algorithm:

1. **Start with 1 ball** (largest size - Level 2)
2. **When shot, splits into 2 smaller balls** (Level 1 - smallest)
3. **When those are eliminated, advance to next level**
4. **Next level adds 1 more ball** at the larger size
5. **Continue pattern until maximum level reached**

### Ball Size Hierarchy
```
Level 2 (Large) ──┐
                  ├──► Split into 2 × Level 1 (Small)
Level 1 (Small) ──┘   ──► Disappear when shot (no split)
```

### Level Progression Pattern
```
Level 1: 1 × Level 2 ball     ──► 2 × Level 1 balls ──► Level Complete
Level 2: 2 × Level 2 balls    ──► 4 × Level 1 balls ──► Level Complete  
Level 3: 3 × Level 2 balls    ──► 6 × Level 1 balls ──► Level Complete
Level 4: 4 × Level 2 balls    ──► 8 × Level 1 balls ──► Level Complete
...and so on
```

### Ball Movement Pattern
- **Consecutive-sized balls move in opposite directions**
- This creates dynamic, spread-out gameplay
- Prevents all balls from clustering together

## Countdown System

### Initial Game Start
```
"Ready! 5.4.3.2.1" → "Start" → (1 second) → Game begins
```

### Level Transitions  
```
"You won level X! 5.4.3.2.1" → "Start" → (1 second) → Next level begins
```

### Countdown Behavior
- **5-second countdown** with dots between numbers
- **"Start" message** appears for 1 second after countdown
- **"Start" disappears** and game becomes playable
- **Clear visual feedback** for level completion and transition

## Technical Requirements

### Level Management
- Track current level number
- Generate appropriate ball count for each level
- Reset game state between levels
- Handle level completion detection

### Ball Configuration
- Level 2 balls: Larger radius (current `BALL_RADIUS`)
- Level 1 balls: Smaller radius (current `MIN_BALL_RADIUS` or slightly larger)
- Opposite horizontal velocities for consecutive balls

### State Machine Extensions
New states needed:
- `level_countdown`: Countdown before level starts
- `level_complete_pause`: Brief pause after level win
- `game_complete`: All levels completed

### UI/UX Requirements
- Countdown display with proper timing
- Level completion messages
- Clear level number indicators
- Smooth transitions between states

## Implementation Notes

### Ball Size Configuration
- Need to define clear size categories for Level 1 and Level 2
- Ensure Level 1 balls are small enough to be challenging but large enough to be hitable
- Maintain visual distinction between ball sizes

### Level Progression Logic
- Simple counter-based approach (level 1, 2, 3, 4...)
- Maximum level limit to prevent infinite progression
- Difficulty scaling through ball count rather than physics changes

### Timing Considerations
- Countdown: 5 seconds total
- "Start" display: 1 second
- Level complete message: Brief pause before countdown
- All timing should feel natural, not rushed

## Out of Scope for Phase 5
- Visual polish and effects (Phase 6)
- Scoring system (Phase 7)
- Sound effects
- Level selection menu
- Saved progression/persistence
