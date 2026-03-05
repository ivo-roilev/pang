# Specification: Phase 1 - Core Canvas & Player

## Overview

Phase 1 implements the foundational game rendering and player control system. When complete, the user can control a player character that moves horizontally within a bounded field.

---

## ADDED Requirements

### FR-1: Field Rendering

**Requirement:** Display a static game field with visible boundaries

**Components:**
- Left wall
- Right wall  
- Ceiling
- Ground

**Acceptance Criteria:**
- All four boundaries are visible on screen
- Boundaries form a complete rectangle
- Field dimensions are sensible for gameplay (e.g., 800x600)
- Visual distinction between walls, ceiling, and ground (different colors acceptable)

**Non-functional:**
- Field renders once at initialization
- Field never moves or changes during Phase 1

#### Scenario: Field displays all boundaries
When the game starts, the field must render with all four boundaries (left wall, right wall, ceiling, ground) clearly visible to the player. Each boundary should be visually distinct with appropriate colors (e.g., gray for walls/ceiling, green for ground).

#### Scenario: Field dimensions are appropriate
The field should have sensible dimensions for gameplay (e.g., 800x600 pixels) that allow the player character to move around without excessive clipping or wasted space.

---

### FR-2: Player Representation

**Requirement:** Display a player character positioned on the ground

**Details:**
- Player has visible representation (rectangle, sprite, or character)
- Player positioned at ground level (not floating)
- Player size is proportional to field size
- Player starts in center of field (horizontally)

**Acceptance Criteria:**
- Player is visible and distinct from field
- Player touches ground (no gap)
- Player does not overlap walls at start position

#### Scenario: Player appears centered on ground
When the game starts, the player character appears as a blue rectangle, positioned on the ground and centered horizontally within the field boundaries. The player should be visible and distinct from the field boundaries.

#### Scenario: Player positioning is correct
The player character must be positioned exactly on the ground (no floating gaps) and must not overlap with the left or right walls at the starting position.

---

### FR-3: Player Movement - Left

**Requirement:** Player moves left when left input is active

**Input triggers:**
- Left arrow key pressed
- 'A' key pressed

**Behavior:**
- Player moves continuously left while key held
- Movement speed is consistent and smooth
- Movement stops immediately when key released
- Player cannot move if already at left boundary

**Acceptance Criteria:**
- Player velocity changes when key pressed
- Player position updates each frame
- No visual stuttering or lag
- Movement speed feels reasonable (not too fast/slow)

#### Scenario: Left arrow key triggers leftward movement
When the user presses and holds the Left Arrow key, the player character moves leftward at a consistent speed. Movement continues as long as the key is held, and stops immediately upon release.

#### Scenario: 'A' key triggers leftward movement
When the user presses and holds the 'A' key, the player character moves leftward at a consistent speed, matching the behavior of the Left Arrow key.

---

### FR-4: Player Movement - Right

**Requirement:** Player moves right when right input is active

**Input triggers:**
- Right arrow key pressed
- 'D' key pressed

**Behavior:**
- Player moves continuously right while key held
- Movement speed is consistent and smooth (same as left)
- Movement stops immediately when key released
- Player cannot move if already at right boundary

**Acceptance Criteria:**
- Player velocity changes when key pressed
- Player position updates each frame
- No visual stuttering or lag
- Movement feels symmetrical to left movement

#### Scenario: Right arrow key triggers rightward movement
When the user presses and holds the Right Arrow key, the player character moves rightward at a consistent speed matching the leftward movement speed. Movement continues as long as the key is held, and stops immediately upon release.

#### Scenario: 'D' key triggers rightward movement
When the user presses and holds the 'D' key, the player character moves rightward at a consistent speed, matching the behavior of the Right Arrow key.

---

### FR-5: Boundary Collision - Left Wall

**Requirement:** Player cannot move past the left wall

**Behavior:**
- When player position reaches left boundary, stop movement
- Player aligns exactly with boundary (no overlap, no gap)
- Continued left input has no effect while at boundary
- Player velocity resets to zero at boundary

**Acceptance Criteria:**
- Player stops exactly at wall edge
- No visual overlap between player and wall
- No gap between player and wall
- Player can move away from wall normally

#### Scenario: Player stops at left wall
When the player moves left and reaches the left wall, the character stops precisely at the boundary without overlapping or creating a gap. Further leftward input has no effect while at the wall.

#### Scenario: Player leaves left wall boundary
While stopped at the left wall, if the player presses the right direction key, the character moves away from the wall normally, demonstrating that the boundary collision is not "sticky."

---

### FR-6: Boundary Collision - Right Wall

**Requirement:** Player cannot move past the right wall

**Behavior:**
- When player position reaches right boundary, stop movement
- Player aligns exactly with boundary (no overlap, no gap)
- Continued right input has no effect while at boundary
- Player velocity resets to zero at boundary

**Acceptance Criteria:**
- Player stops exactly at wall edge
- No visual overlap between player and wall
- No gap between player and wall
- Player can move away from wall normally

#### Scenario: Player stops at right wall
When the player moves right and reaches the right wall, the character stops precisely at the boundary without overlapping or creating a gap. Further rightward input has no effect while at the wall.

#### Scenario: Player leaves right wall boundary
While stopped at the right wall, if the player presses the left direction key, the character moves away from the wall normally, demonstrating that the boundary collision is not "sticky."

---

### FR-7: Game Loop

**Requirement:** Game runs continuously with consistent frame timing

**Behavior:**
- Game initializes and starts automatically
- Update and render cycle runs continuously
- Frame rate targets 60 FPS (or platform-specific standard)
- Delta time used for frame-independent movement

**Acceptance Criteria:**
- No manual restart required
- Smooth animation (no visible frame drops)
- Movement speed independent of frame rate
- Game loop continues until user closes application

#### Scenario: Game starts and runs continuously
When the user launches the game, the game loop starts automatically. The field and player render, and the game continues running until the user closes the window.

#### Scenario: Frame rate is consistent
The game maintains approximately 60 FPS with no visible stuttering or frame drops, providing smooth movement and responsive controls.

---

## Non-Functional Requirements

### NFR-1: Performance

**Requirement:** Maintain playable frame rate

**Target:** 60 FPS or platform-appropriate standard

**Acceptable:** Minimum 30 FPS on low-end hardware

**Constraints:**
- Render time < 16ms per frame (for 60 FPS)
- No memory leaks during extended play

---

### NFR-2: Code Organization

**Requirement:** Code organized by concern in separate folders

**Structure:**
`
src/
+- entities/     (Field, Player)
+- input/        (InputHandler)
+- physics/      (Collision)
+- rendering/    (Renderer implementations)
+- Game.js       (orchestration)
`

**Acceptance Criteria:**
- No monolithic files (> 300 lines)
- Each class in its own file
- Clear separation of responsibilities
- Easy to locate specific functionality

---

### NFR-3: Platform Agnosticism

**Requirement:** Design supports multiple platforms

**Approach:**
- Abstract renderer interface
- Input handling abstracted from platform
- Game logic independent of rendering

**Phase 1 implementation:**
- Single platform implementation
- But architecture allows adding more platforms later

---

## Data Model

### Field

Field {
    width: number
    height: number
    wallThickness: number
    
    getLeftBoundary(): number
    getRightBoundary(): number
    getGroundY(): number
}

### Player

Player {
    position: { x: number, y: number }
    dimensions: { width: number, height: number }
    velocity: { x: number, y: number }
    
    update(deltaTime: number, input: InputHandler): void
    render(renderer: Renderer): void
}

### InputHandler

InputHandler {
    isKeyPressed(key: string): boolean
    isLeftPressed(): boolean
    isRightPressed(): boolean
}

---

## Validation Criteria

Phase 1 is complete when:

- [x] Field renders with all boundaries visible
- [x] Player renders on ground, centered horizontally
- [x] Left arrow/A moves player left smoothly
- [x] Right arrow/D moves player right smoothly
- [x] Player stops exactly at left wall
- [x] Player stops exactly at right wall
- [x] Game runs at target frame rate (60 FPS)
- [x] No visual glitches or stuttering
- [x] Code organized in proper folder structure
- [x] At least one unit test passes (e.g., collision check)

---

## Out of Scope

Phase 1 explicitly does NOT include:

- Ball entities
- Rope shooting
- Physics (gravity, bouncing)
- Game win/lose states
- Sound effects
- Score display
- Multiple levels
- Player death
- Vertical movement
- Jump mechanics
- Animation frames (static representation OK)

---

## Dependencies

**External:**
- Rendering platform (Pygame)
- Input library (Pygame)
