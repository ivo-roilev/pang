# Specification: Phase 4 - Ball Splitting & Win Condition

## Overview

Phase 4 implements ball splitting mechanics and win conditions, transforming the game from endless survival to goal-oriented progression. When complete, players can eliminate all balls to complete levels and progress through increasingly challenging configurations.

---

## ADDED Requirements

### FR-1: Ball Splitting Mechanics

**Requirement:** Balls split into smaller balls when hit by rope

**Details:**
- When rope collides with ball, original ball disappears
- Two new balls created with half the diameter of original ball
- New balls move in opposite horizontal directions
- Both new balls inherit upward velocity component
- Splitting only occurs for balls above minimum size threshold

**Acceptance Criteria:**
- Ball splits exactly in half when size > minimum threshold
- New balls appear at collision point with opposite X velocities
- Original ball is removed from playfield
- Splitting animation is immediate (no delay)

#### Scenario: Ball splits into two smaller balls
When a rope hits a large ball, the original ball disappears and two new balls appear at the collision point. The new balls have half the diameter and move in opposite horizontal directions while maintaining upward momentum.

#### Scenario: Minimum size ball disappears
When a rope hits a ball at minimum size, the ball disappears without splitting. No new balls are created.

---

### FR-2: Size-Based Splitting Logic

**Requirement:** Implement minimum ball size to prevent infinite splitting

**Details:**
- Define MIN_BALL_RADIUS constant (e.g., 5 pixels)
- Balls with radius <= MIN_BALL_RADIUS disappear when hit
- Prevents creation of infinitely small balls
- Maintains performance and playability

**Acceptance Criteria:**
- Minimum size balls disappear without splitting
- Larger balls split normally
- No balls smaller than minimum size can be created
- Performance remains stable with multiple splits

#### Scenario: Large ball splits normally
When a rope hits a ball with radius 15 pixels (greater than minimum 5), the ball splits into two balls with radius 7.5 pixels each.

#### Scenario: Small ball disappears
When a rope hits a ball with radius 5 pixels (at minimum), the ball disappears without creating new balls.

---

### FR-3: Win Condition Detection

**Requirement:** Game detects when all balls are eliminated and advances to next level

**Details:**
- Track active ball count in playfield
- When ball count reaches zero, trigger level complete state
- Show "LEVEL COMPLETE!" message
- Automatically advance to next level after brief delay
- Level progression increases difficulty

**Acceptance Criteria:**
- Level completes immediately when last ball is eliminated
- Visual feedback shows level completion
- Next level loads with appropriate configuration
- Player cannot interact during brief transition period

#### Scenario: Level completion detection
When the last ball in playfield is eliminated by rope, the game immediately displays "LEVEL COMPLETE!" and advances to the next level configuration.

#### Scenario: Multiple balls elimination
When multiple balls are eliminated in quick succession, the game waits until all balls are gone before triggering level completion.

---

### FR-4: Multiple Ball Management

**Requirement:** System handles multiple balls simultaneously in playfield

**Details:**
- BallManager tracks all active balls
- Update and render all balls each frame
- Handle collision detection for all balls
- Maintain performance with 10+ simultaneous balls
- Proper cleanup when balls are eliminated

**Acceptance Criteria:**
- All balls move and render correctly
- Rope collision works with any ball
- Performance maintains 60 FPS with maximum ball count
- Memory usage remains stable during extended play

#### Scenario: Multiple active balls
When several balls are in playfield, all continue normal physics movement. Rope can hit any ball, causing that specific ball to split while others continue unaffected.

#### Scenario: Performance under load
Game maintains smooth 60 FPS even with 10+ balls of various sizes bouncing and splitting simultaneously.

---

### FR-5: Level Progression System

**Requirement:** Implement configuration-based level progression

**Details:**
- Predefined level configurations (ball count, sizes, speeds)
- Level 1: 1 medium ball, slow speed
- Higher levels: More balls, varied sizes, increased speeds
- Automatic advancement when level is won
- Difficulty scaling through level design

**Acceptance Criteria:**
- Each level has distinct challenge characteristics
- Progress from level N to N+1 when completed
- Level configurations are loaded correctly
- Difficulty increases appropriately through progression

#### Scenario: Level 1 completion
Player completes Level 1 (1 medium ball) and advances to Level 2 with 2 medium balls at higher speed.

#### Scenario: Higher level challenge
Level 5 features 4 balls of varying sizes with increased speeds, providing significantly greater challenge than Level 1.

---

## Non-Functional Requirements

### NFR-1: Performance with Multiple Balls

**Requirement:** Maintain 60 FPS with maximum ball count

**Target:** 60 FPS with up to 15 simultaneous balls

**Acceptable:** Minimum 30 FPS under maximum load

**Constraints:**
- Efficient collision detection for multiple balls
- Optimized rendering for many entities
- Memory usage scales linearly with ball count

---

### NFR-2: State Management Consistency

**Requirement:** Clean state transitions between game phases

**States:** PLAYING → LEVEL_WIN → LEVEL_TRANSITION → PLAYING

**Acceptance Criteria:**
- No state transitions skip or revert unexpectedly
- Proper cleanup between levels
- Input handling respects state transitions
- Visual feedback matches current state

---

## Data Model

### Ball

Ball {
    position: { x, y }
    velocity: { x, y }
    radius: number
    size_category: "large" | "medium" | "small" | "minimum"
    
    split(): Ball[] | null
    update(deltaTime): void
    render(renderer): void
}

### BallManager

BallManager {
    balls: Ball[]
    ball_count: number
    
    add_ball(ball): void
    remove_ball(ball): void
    split_ball(ball): Ball[]
    update_all(deltaTime): void
    check_win_condition(): boolean
}

### Level Configuration

LevelConfig {
    level_number: number
    ball_configs: { radius, velocity_x, velocity_y, count }[]
    background_color: color
    difficulty_multiplier: number
}

---

## Validation Criteria

Phase 4 is complete when:

**Visual & Gameplay:**
- [x] Balls split correctly when hit by rope
- [x] Small balls disappear without splitting
- [x] Win condition triggers when all balls eliminated
- [x] Level progression works correctly
- [x] Multiple balls render and move smoothly

**Code Quality:**
- [x] BallManager encapsulates multi-ball logic
- [x] Ball splitting logic is size-based and correct
- [x] Game state machine handles new states properly
- [x] Level configurations are data-driven

**Performance:**
- [x] 60 FPS maintained with maximum ball count
- [x] Memory usage stable during extended play
- [x] No performance degradation during splitting

**Testing:**
- [x] Unit tests for splitting logic
- [x] Integration tests for multi-ball scenarios
- [x] Win condition detection tests
- [x] Performance tests with 10+ balls

---

## Out of Scope

Phase 4 explicitly does NOT include:

- Sound effects or audio feedback
- Scoring system or points tracking
- Lives system or game over beyond level failure
- Power-ups or special abilities
- Complex level generation algorithms
- Save/load game functionality
- Visual effects beyond basic feedback
