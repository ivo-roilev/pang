# Phase 5: Multi-level & Variants - Design

## Overview

Phase 5 transforms the single-level game into a progressive multi-level experience with automatic difficulty scaling through an elegant ball-based algorithm. The focus is on smooth level transitions and clear player feedback.

## Core Design Philosophy

**Simple but Deep**: Use a straightforward progression algorithm that creates emergent complexity through ball count and positioning.

**Rhythmic Gameplay**: Countdown system creates natural pacing and gives players mental preparation between levels.

**Visual Clarity**: Clear feedback for level progression, countdown, and game state changes.

## Level Progression Algorithm

### The Ball Size System
```
Level 2 (Large Ball) ──┐
                      ├──► Splits into 2 × Level 1 (Small Balls)
Level 1 (Small Ball) ──┘   ──► Disappears when shot (no further split)
```

### Progressive Difficulty Pattern
```
Level 1: 1 × Large Ball     → 2 × Small Balls → Level Complete
Level 2: 2 × Large Balls    → 4 × Small Balls → Level Complete
Level 3: 3 × Large Balls    → 6 × Small Balls → Level Complete
Level 4: 4 × Large Balls    → 8 × Small Balls → Level Complete
Level 5: 5 × Large Balls    → 10 × Small Balls → Level Complete
```

### Ball Movement Strategy
- **Consecutive balls move in opposite horizontal directions**
- **Vertical movement remains consistent (upward initial, gravity-affected)**
- **Creates natural spreading and dynamic gameplay**
- **Prevents ball clustering**

## Countdown & Transition System

### Initial Game Start Sequence
```
Phase 1: "Ready! 5.4.3.2.1" (5 seconds)
Phase 2: "Start" (1 second)  
Phase 3: Game becomes playable
```

### Level Transition Sequence
```
Phase 1: "You won level X! 5.4.3.2.1" (5 seconds)
Phase 2: "Start" (1 second)
Phase 3: Next level becomes playable
```

### Visual Design Considerations
- **Countdown numbers** should be prominent and centered
- **Dot notation** (5.4.3.2.1) creates rhythm and urgency
- **"Start" message** provides clear "go" signal
- **1-second pause** after "Start" allows player preparation

## Technical Architecture

### Level Manager Component
```python
class LevelManager:
    def __init__(self):
        self.current_level = 1
        self.max_level = 10  # Configurable upper limit
        
    def get_ball_config_for_level(self, level):
        """Generate ball configuration for given level"""
        return {
            'large_balls': level,  # Number of Level 2 balls
            'ball_positions': self._generate_positions(level)
        }
    
    def advance_to_next_level(self):
        """Progress to next level"""
        if self.current_level < self.max_level:
            self.current_level += 1
            return True
        return False
```

### State Machine Extensions
```
Current States:
├── playing
├── game_over  
└── level_win

New States (Phase 5):
├── level_countdown     ← Countdown before level starts
├── level_complete_pause ← Brief pause after winning
└── game_complete       ← All levels finished
```

### Ball Size Configuration
```python
BALL_SIZES = {
    'level_2': {  # Large balls
        'radius': 20,
        'split_count': 2,
        'child_size': 'level_1'
    },
    'level_1': {  # Small balls  
        'radius': 10,
        'split_count': 0,  # No further splitting
        'child_size': None
    }
}
```

## Implementation Strategy

### Phase 5.1: Level Management Foundation
- Create LevelManager class
- Implement basic level progression
- Add level state tracking

### Phase 5.2: Ball Configuration System
- Implement ball size hierarchy
- Add ball position generation
- Handle opposite-direction movement

### Phase 5.3: Countdown & Transitions
- Implement countdown timer system
- Add transition messages
- Integrate with state machine

### Phase 5.4: Polish & Integration
- Refine timing and pacing
- Add level completion feedback
- Test progression difficulty curve

## User Experience Flow

```
Start Game → Ready Countdown → Level 1 → Win → Level Complete → 
Level 2 Countdown → Level 2 → Win → Level Complete → ... → 
Final Level → Game Complete → Return to Start
```

### Key UX Principles
- **Predictable progression**: Players always know what's coming
- **Rhythmic pacing**: Countdown creates natural game rhythm
- **Clear feedback**: Every state change has visual confirmation
- **Smooth transitions**: No jarring state switches

## Risk Mitigation

### Potential Issues
- **Difficulty spike**: Too many balls at higher levels
- **Visual clutter**: Many balls on screen simultaneously
- **Timing confusion**: Countdown vs. game state

### Mitigation Strategies
- **Level cap**: Maximum of 10 levels to prevent overwhelming complexity
- **Ball size balance**: Ensure small balls remain hittable
- **Clear visual hierarchy**: Different colors/sizes for ball levels
- **Testing**: Playtest progression curve extensively

## Success Metrics

### Gameplay Metrics
- **Level completion rate**: Target 80% for first 5 levels
- **Time per level**: 2-5 minutes average
- **Player retention**: Continue to next level after completion

### Technical Metrics  
- **Performance**: Maintain 60 FPS with maximum ball count
- **State transitions**: Smooth, no lag during countdown
- **Memory usage**: Stable across level progression

## Future Extensibility

### Phase 6+ Integration Points
- **Visual effects**: Ball split animations, countdown effects
- **Sound effects**: Countdown beeps, level completion sounds
- **Scoring system**: Points based on level completion time
- **Level selection**: Allow players to choose starting level

### Configuration Flexibility
- **JSON level configs**: Enable custom level patterns
- **Difficulty settings**: Adjust ball count per level
- **Timing customization**: Modify countdown duration
