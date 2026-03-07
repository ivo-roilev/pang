# ball-visuals Specification

## Purpose
Defines ball color rendering rules — each ball renders in a size-based red gradient (light pink for the smallest, dark crimson for the largest). This spec ensures visual distinction between ball sizes and is independent of physics or splitting logic. Extracted from Phase 6 for independent reuse.
## Requirements
### Requirement: Balls render in size-based red gradient
Each ball SHALL render in a color determined by its size level, using a gradient of red shades. The color mapping SHALL be: size 1 = (255, 180, 180) light pink, size 2 = (255, 100, 100) salmon, size 3 = (255, 50, 50) bright red, size 4 = (200, 0, 0) deep red, size 5+ = (140, 0, 0) dark crimson. Size levels beyond the defined list SHALL use the last (darkest) color.

#### Scenario: Smallest ball renders light pink
- **WHEN** a size-1 ball (5px radius) is rendered
- **THEN** it SHALL be drawn as a circle with color (255, 180, 180)

#### Scenario: Medium ball renders bright red
- **WHEN** a size-3 ball (20px radius) is rendered
- **THEN** it SHALL be drawn as a circle with color (255, 50, 50)

#### Scenario: Large ball renders deep red
- **WHEN** a size-4 ball (40px radius) is rendered
- **THEN** it SHALL be drawn as a circle with color (200, 0, 0)

#### Scenario: Very large ball caps at darkest color
- **WHEN** a size-6 ball (160px radius) is rendered
- **THEN** it SHALL be drawn as a circle with color (140, 0, 0) — same as size 5

### Requirement: Ball color configuration is centralized
The size-to-color mapping SHALL be stored in `CONFIG["BALL_COLORS"]` as a list of RGB tuples indexed by size level (index 0 = size 1). The `Ball` class SHALL look up its render color from this configuration.

#### Scenario: Color lookup by size level
- **WHEN** a ball with size_level 2 calls its render method
- **THEN** it SHALL use `CONFIG["BALL_COLORS"][1]` (index 1, the second entry) as its color

#### Scenario: Size level exceeds color list
- **WHEN** a ball with size_level 7 calls its render method and `BALL_COLORS` has 5 entries
- **THEN** it SHALL use `CONFIG["BALL_COLORS"][4]` (the last entry) as its color

