# multi-tier-balls Specification

## Purpose
TBD - created by archiving change phase-5-multi-level. Update Purpose after archive.
## Requirements
### Requirement: Multi-tier Ball Size Hierarchy
The system SHALL implement a multi-tier ball size hierarchy where each ball splits into 2 balls of the next smaller size.

#### Scenario: Large ball splitting
- **WHEN** Large ball is hit by rope
- **THEN** it splits into 2 Medium balls with appropriate velocities

#### Scenario: Medium ball splitting
- **WHEN** Medium ball is hit by rope
- **THEN** it splits into 2 Small balls with appropriate velocities

#### Scenario: Small ball elimination
- **WHEN** Small ball is hit by rope
- **THEN** it disappears without splitting

#### Scenario: Larger ball splitting
- **WHEN** ball larger than Large is hit by rope
- **THEN** it splits into 2 Large balls with appropriate velocities

### Requirement: Ball Size Tier Properties
Each ball size tier SHALL have defined radius values and visual characteristics.

#### Scenario: Size tier identification
- **WHEN** system creates a ball
- **THEN** ball is assigned a specific size level (1, 2, 3, etc.)

#### Scenario: Visual size distinction
- **WHEN** rendering balls of different tiers
- **THEN** each tier has visually distinct radius that is immediately apparent

#### Scenario: Size-based behavior
- **WHEN** balls of different tiers interact
- **THEN** their behavior is consistent with their size tier properties

### Requirement: Cascading Splitting Logic
The system SHALL support cascading splitting where balls can split multiple times across different size tiers.

#### Scenario: Multi-level splitting chain
- **WHEN** Large ball splits
- **THEN** resulting Medium balls can split into Small balls

#### Scenario: Splitting depth tracking
- **WHEN** balls split multiple times
- **THEN** system correctly tracks each ball's current size tier

#### Scenario: Complex ball scenarios
- **WHEN** multiple balls of different sizes are present
- **THEN** each ball splits according to its specific size tier rules

### Requirement: Size-based Scoring Complexity
Different ball sizes SHALL require different numbers of hits to eliminate completely.

#### Scenario: Hit count calculation
- **WHEN** player aims to eliminate balls
- **THEN** Level 4+ balls require 4+ hits, Level 3 requires 3 hits, Level 2 requires 2 hits, Level 1 requires 1 hit

#### Scenario: Strategic decision making
- **WHEN** multiple ball sizes are present
- **THEN** players can prioritize targets based on hit count requirements

#### Scenario: Progressive difficulty
- **WHEN** levels progress
- **THEN** ball size combinations create varying strategic challenges

