# ball-size-hierarchy Specification

## Purpose
Defines the ball size tier system with specific radius values and splitting behavior. Each tier has a fixed radius, a color from the red gradient, and splitting rules — all tiers except the smallest split into two balls of the next tier down when destroyed. Extracted from Phase 5 for independent reuse.
## Requirements
### Requirement: Ball Size Tier Definition
The system SHALL define ball size tiers with specific radius values and splitting behavior, allowing unlimited larger sizes.

#### Scenario: Small tier properties
- **WHEN** system creates Small ball
- **THEN** ball has radius 5 pixels and disappears when hit

#### Scenario: Medium tier properties
- **WHEN** system creates Medium ball
- **THEN** ball has radius 10 pixels and splits into 2 Small balls

#### Scenario: Large tier properties
- **WHEN** system creates Large ball
- **THEN** ball has radius 20 pixels and splits into 2 Medium balls

#### Scenario: Unlimited larger sizes
- **WHEN** system needs even larger balls
- **THEN** additional size tiers can be created with radius doubling pattern

### Requirement: Size Tier Identification
The system SHALL provide methods to identify and categorize balls by size tier.

#### Scenario: Tier classification
- **WHEN** system processes a ball
- **THEN** ball can be identified as Small, Medium, Large, etc.

#### Scenario: Split capability determination
- **WHEN** system checks ball properties
- **THEN** it can determine if ball can split based on size tier

#### Scenario: Visual tier distinction
- **WHEN** rendering different ball sizes
- **THEN** each tier is visually distinct through size difference

### Requirement: Size-based Velocity Assignment
The system SHALL assign appropriate velocities to balls based on their size tier when created.

#### Scenario: Initial velocity consistency
- **WHEN** any ball is created through splitting
- **THEN** new balls receive same upward velocity and opposite horizontal directions

#### Scenario: Size-independent movement
- **WHEN** balls of different sizes move
- **THEN** all sizes follow same velocity rules regardless of tier

#### Scenario: Opposite direction enforcement
- **WHEN** consecutive balls are created
- **THEN** their horizontal velocities are set in opposite directions

### Requirement: Hierarchy Navigation
The system SHALL support navigation through the ball size hierarchy for splitting logic.

#### Scenario: Next tier determination
- **WHEN** ball needs to split
- **THEN** system determines next smaller size tier for child balls

#### Scenario: Minimum size detection
- **WHEN** checking if ball can split
- **THEN** system identifies Extra Small as minimum tier that cannot split

#### Scenario: Hierarchy validation
- **WHEN** processing ball operations
- **THEN** system validates tier transitions follow hierarchy rules

### Requirement: Size Configuration Management
The system SHALL manage ball size configuration parameters for easy tuning and adjustment.

#### Scenario: Radius value configuration
- **WHEN** system initializes
- **THEN** ball size radius values are loaded from configuration

#### Scenario: Size ratio consistency
- **WHEN** defining size tiers
- **THEN** each tier maintains consistent size ratio (each tier is double the previous tier)

#### Scenario: Configuration updates
- **WHEN** ball size parameters need adjustment
- **THEN** system can be reconfigured without code changes

