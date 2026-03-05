## Why

The current game is limited to a single level with fixed ball configuration. Players experience the core mechanics but have no progression path or long-term engagement. Adding multi-level progression transforms the game from a single experience into an endless challenge that scales naturally with player skill.

## What Changes

- **Level Management System**: Add progressive level system with size-based ball configurations
- **Multi-tier Ball Sizes**: Expand from 2-tier to multi-tier ball hierarchy (XL → L → M → S → XS)
- **Countdown Transitions**: Implement timed countdown system between levels for smooth pacing
- **Unlimited Progression**: Remove artificial level caps - players continue until they can't handle complexity
- **Enhanced State Machine**: Add countdown and level transition states

## Capabilities

### New Capabilities
- `level-management`: Progressive level system with automatic difficulty scaling through ball size combinations
- `multi-tier-balls`: Cascading ball splitting system where each ball splits into 2 smaller balls
- `countdown-transitions`: Timed transitions with initial "Welcome to Pang!, Copyright (C) 2026 Ivo Roylev, 3, 2" and per-level "Ready?, Start!" sequence
- `ball-size-hierarchy`: Multi-tier ball size categories (XL, L, M, S, XS) with defined splitting behavior

### Modified Capabilities
- `ball-splitting`: Extend from 2-tier to multi-tier splitting logic
- `win-condition`: Update to trigger level progression instead of just game completion

## Impact

- **Game Class**: Add LevelManager integration and enhanced state machine
- **Ball Class**: Extend size categorization and multi-tier splitting logic  
- **BallManager**: Support for multiple ball sizes and level-specific configurations
- **State Machine**: New states for countdown and level transitions
- **Configuration**: Multi-tier ball size definitions and level progression parameters
