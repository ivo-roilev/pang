# Specification: Phase 1 - Core Canvas & Player

## Overview

Phase 1 implements the foundational game rendering and player control system. When complete, the user can control a player character that moves horizontally within a bounded field.

---

## Functional Requirements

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
```
src/
├─ entities/     (Field, Player)
├─ input/        (InputHandler)
├─ physics/      (Collision)
├─ rendering/    (Renderer implementations)
└─ Game.js       (orchestration)
```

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

## User Interactions

### Interaction 1: Start Game
**Trigger:** User launches application  
**System Response:** 
1. Field renders
2. Player appears on ground, centered
3. Game loop starts
4. Ready for input

---

### Interaction 2: Move Left
**Trigger:** User presses/holds Left Arrow or 'A'  
**System Response:**
1. Player velocity changes to negative X
2. Player position updates leftward
3. Player stops at left wall if reached
4. Movement continues while key held

---

### Interaction 3: Move Right
**Trigger:** User presses/holds Right Arrow or 'D'  
**System Response:**
1. Player velocity changes to positive X
2. Player position updates rightward
3. Player stops at right wall if reached
4. Movement continues while key held

---

### Interaction 4: Stop Moving
**Trigger:** User releases movement keys  
**System Response:**
1. Player velocity changes to zero
2. Player position remains at current location
3. Player remains visible and ready for input

---

## Edge Cases

### EC-1: Both Keys Pressed
**Scenario:** User presses both left and right simultaneously

**Expected Behavior:** Right takes precedence (or last pressed wins)

**Alternative:** Player doesn't move (velocities cancel)

**Decision:** Defer to implementation testing

---

### EC-2: Rapid Key Tapping
**Scenario:** User rapidly taps movement keys

**Expected Behavior:** Player responds to each input without lag

**Constraint:** Input polling/handling must be responsive

---

### EC-3: Window Resize (if applicable)
**Scenario:** User resizes game window

**Phase 1 Behavior:** Fixed size, no resize support

**Future:** May add responsive sizing in later phases

---

## Data Model

### Field
```
Field {
    width: number
    height: number
    wallThickness: number
    
    getLeftBoundary(): number
    getRightBoundary(): number
    getGroundY(): number
}
```

### Player
```
Player {
    position: { x: number, y: number }
    dimensions: { width: number, height: number }
    velocity: { x: number, y: number }
    
    update(deltaTime: number, input: InputHandler): void
    render(renderer: Renderer): void
}
```

### InputHandler
```
InputHandler {
    isKeyPressed(key: string): boolean
    isLeftPressed(): boolean
    isRightPressed(): boolean
}
```

---

## Validation Criteria

Phase 1 is complete when:

- [ ] Field renders with all boundaries visible
- [ ] Player renders on ground, centered horizontally
- [ ] Left arrow/A moves player left smoothly
- [ ] Right arrow/D moves player right smoothly
- [ ] Player stops exactly at left wall
- [ ] Player stops exactly at right wall
- [ ] Game runs at target frame rate (60 FPS)
- [ ] No visual glitches or stuttering
- [ ] Code organized in proper folder structure
- [ ] At least one unit test passes (e.g., collision check)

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
- Rendering platform (to be decided: Canvas, Console, SDL, etc.)
- Input library (if platform requires)

**Internal:**
- Game loop implementation
- Renderer abstraction

---

## Risks

1. **Technology choice impacts timeline** - Selecting platform affects implementation complexity
2. **Input responsiveness** - May need input buffering for smooth feel
3. **Coordinate system confusion** - Top-left vs bottom-left origin can cause bugs

---

## Success Metrics

- Player can move from one wall to the other in < 3 seconds
- Zero visible frame drops during normal play
- Input lag < 100ms (imperceptible)
- Code review shows clear separation of concerns
