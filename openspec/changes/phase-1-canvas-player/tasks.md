# Tasks: Phase 1 - Core Canvas & Player

## Prerequisites

Before starting implementation:
- [ ] **DECISION REQUIRED:** Choose platform/technology (Canvas/Console/Native)
- [ ] **DECISION REQUIRED:** Choose programming language
- [ ] Set up development environment for chosen platform
- [ ] Initialize git repository (if not done)
- [ ] Create `phase-1` branch from `main`

---

## Implementation Tasks

### Task 1: Project Structure Setup
**Goal:** Create the folder structure and entry point

**Steps:**
1. Create directory structure:
   ```
   src/
   ├─ entities/
   ├─ input/
   ├─ physics/
   └─ rendering/
   ```
2. Create entry point file (e.g., `src/main.js` or `src/index.html`)
3. Create `src/Game.js` skeleton

**Validation:**
- Directories exist
- Entry point runs without errors (even if empty)

**Commit:** "Set up Phase 1 project structure"

---

### Task 2: Renderer Interface
**Goal:** Create abstract renderer with basic drawing methods

**Files to create:**
- `src/rendering/Renderer.js` (interface/abstract class)
- `src/rendering/[Platform]Renderer.js` (concrete implementation)

**Implementation:**
```javascript
// Renderer.js (example structure)
class Renderer {
    clear() { /* abstract */ }
    drawRect(x, y, width, height, color) { /* abstract */ }
    present() { /* abstract */ }
}

// CanvasRenderer.js (if using canvas)
class CanvasRenderer extends Renderer {
    constructor(canvasElement) { ... }
    clear() { /* clear canvas */ }
    drawRect(x, y, w, h, color) { /* canvas.fillRect */ }
    present() { /* no-op for canvas */ }
}
```

**Validation:**
- Can instantiate renderer
- Can call `clear()` and `drawRect()` without errors
- Renders a test rectangle

**Commit:** "Add renderer interface and implementation"

---

### Task 3: Game Loop Foundation
**Goal:** Implement basic game loop (init, update, render cycle)

**File:** `src/Game.js`

**Implementation:**
```javascript
class Game {
    constructor(renderer) {
        this.renderer = renderer;
        this.lastTime = 0;
    }
    
    init() {
        // Initialize game state
        this.start();
    }
    
    start() {
        requestAnimationFrame((time) => this.loop(time));
    }
    
    loop(currentTime) {
        const deltaTime = (currentTime - this.lastTime) / 1000;
        this.lastTime = currentTime;
        
        this.update(deltaTime);
        this.render();
        
        requestAnimationFrame((time) => this.loop(time));
    }
    
    update(deltaTime) {
        // Update game state (empty for now)
    }
    
    render() {
        this.renderer.clear();
        // Render entities (none yet)
        this.renderer.present();
    }
}
```

**Validation:**
- Game loop runs continuously
- Log deltaTime to verify timing
- Screen clears each frame

**Commit:** "Implement basic game loop"

---

### Task 4: Field Entity
**Goal:** Create static field with walls, ceiling, ground

**File:** `src/entities/Field.js`

**Implementation:**
```javascript
class Field {
    constructor(width, height, wallThickness) {
        this.width = width;
        this.height = height;
        this.wallThickness = wallThickness;
    }
    
    render(renderer) {
        // Draw left wall
        renderer.drawRect(0, 0, this.wallThickness, this.height, 'gray');
        
        // Draw right wall
        renderer.drawRect(this.width - this.wallThickness, 0, 
                         this.wallThickness, this.height, 'gray');
        
        // Draw ceiling
        renderer.drawRect(0, 0, this.width, this.wallThickness, 'gray');
        
        // Draw ground
        renderer.drawRect(0, this.height - this.wallThickness,
                         this.width, this.wallThickness, 'green');
    }
    
    getLeftBoundary() { return this.wallThickness; }
    getRightBoundary() { return this.width - this.wallThickness; }
    getGroundY() { return this.height - this.wallThickness; }
}
```

**Integration:**
- Add `field` property to `Game`
- Create field in `init()`
- Call `field.render(renderer)` in `Game.render()`

**Validation:**
- Field draws correctly on screen
- Boundaries are visible
- Field dimensions are sensible

**Commit:** "Add Field entity with boundaries"

---

### Task 5: Player Entity (Basic)
**Goal:** Create player entity with position (no movement yet)

**File:** `src/entities/Player.js`

**Implementation:**
```javascript
class Player {
    constructor(x, y, width, height) {
        this.position = { x, y };
        this.dimensions = { width, height };
        this.velocity = { x: 0, y: 0 };
    }
    
    update(deltaTime) {
        // Movement logic will go here
    }
    
    render(renderer) {
        renderer.drawRect(
            this.position.x,
            this.position.y,
            this.dimensions.width,
            this.dimensions.height,
            'blue'
        );
    }
}
```

**Integration:**
- Add `player` property to `Game`
- Create player in `init()` at ground level, center of field
- Call `player.update(deltaTime)` in `Game.update()`
- Call `player.render(renderer)` in `Game.render()`

**Validation:**
- Player appears on screen
- Player is positioned on the ground
- Player is between walls

**Commit:** "Add Player entity (static)"

---

### Task 6: Input Handler
**Goal:** Detect left/right keyboard input

**File:** `src/input/InputHandler.js`

**Implementation:**
```javascript
class InputHandler {
    constructor() {
        this.keys = {};
        window.addEventListener('keydown', (e) => this.keys[e.key] = true);
        window.addEventListener('keyup', (e) => this.keys[e.key] = false);
    }
    
    isKeyPressed(key) {
        return this.keys[key] || false;
    }
    
    isLeftPressed() {
        return this.isKeyPressed('ArrowLeft') || this.isKeyPressed('a');
    }
    
    isRightPressed() {
        return this.isKeyPressed('ArrowRight') || this.isKeyPressed('d');
    }
}
```

**Integration:**
- Add `inputHandler` property to `Game`
- Create in `init()`
- Pass to player or access in update

**Validation:**
- Log key presses to console
- Verify both arrow keys and A/D work

**Commit:** "Add input handler for keyboard controls"

---

### Task 7: Player Movement
**Goal:** Move player left/right based on input

**File:** `src/entities/Player.js` (modify)

**Implementation:**
```javascript
update(deltaTime, inputHandler) {
    const MOVE_SPEED = 300; // units per second
    
    if (inputHandler.isLeftPressed()) {
        this.velocity.x = -MOVE_SPEED;
    } else if (inputHandler.isRightPressed()) {
        this.velocity.x = MOVE_SPEED;
    } else {
        this.velocity.x = 0;
    }
    
    this.position.x += this.velocity.x * deltaTime;
}
```

**Integration:**
- Update `Game.update()` to pass `inputHandler` to `player.update()`

**Validation:**
- Player moves left when pressing left/A
- Player moves right when pressing right/D
- Player stops when no key pressed
- Movement feels smooth

**Commit:** "Implement player left/right movement"

---

### Task 8: Boundary Collision
**Goal:** Prevent player from moving through walls

**File:** `src/physics/Collision.js`

**Implementation:**
```javascript
class Collision {
    static checkPlayerBoundaries(player, field) {
        const leftBound = field.getLeftBoundary();
        const rightBound = field.getRightBoundary() - player.dimensions.width;
        
        if (player.position.x < leftBound) {
            player.position.x = leftBound;
            player.velocity.x = 0;
        }
        
        if (player.position.x > rightBound) {
            player.position.x = rightBound;
            player.velocity.x = 0;
        }
    }
}
```

**Integration:**
- Import `Collision` in `Game.js`
- Call `Collision.checkPlayerBoundaries(player, field)` after player update

**Validation:**
- Player stops exactly at left wall
- Player stops exactly at right wall
- No visual overlap or gap

**Commit:** "Add boundary collision for player"

---

### Task 9: Polish & Configuration
**Goal:** Tune values and add basic polish

**Actions:**
1. Create `src/config.js` with constants:
   ```javascript
   export const CONFIG = {
       FIELD_WIDTH: 800,
       FIELD_HEIGHT: 600,
       WALL_THICKNESS: 10,
       PLAYER_WIDTH: 40,
       PLAYER_HEIGHT: 60,
       PLAYER_SPEED: 300
   };
   ```

2. Update entities to use config values

3. Test different speeds and sizes

**Validation:**
- Movement feels responsive
- Player size is reasonable
- Field size works on target platform

**Commit:** "Extract configuration constants and tune values"

---

### Task 10: Documentation & Testing
**Goal:** Document code and add basic tests

**Actions:**
1. Add JSDoc comments to public methods
2. Create `tests/` directory
3. Write unit tests for:
   - `Collision.checkPlayerBoundaries()`
   - Player position updates
4. Add README with:
   - How to run the game
   - Controls explanation
   - Current phase status

**Validation:**
- Tests pass
- Another developer can run the game from README

**Commit:** "Add documentation and unit tests"

---

## Acceptance Criteria Validation

Before marking Phase 1 complete, verify:

- [ ] Static field renders correctly
- [ ] Player visible and positioned correctly
- [ ] Left/Right or A/D keys move player
- [ ] Player cannot pass through walls
- [ ] Maintains 60 FPS (or target frame rate)
- [ ] Code organized in folders by concern
- [ ] At least one unit test exists and passes
- [ ] README documents how to run

---

## Post-Implementation

1. **Final commit:** "Complete Phase 1: Core Canvas & Player"
2. **Update GAME_DESIGN.md** with any decisions made
3. **Create `phase-2` branch** from `phase-1`
4. **Demo the phase** to validate it works
5. **Archive Phase 1 OpenSpec change** (if using archive workflow)

---

## Notes for Implementation

**For junior developer:**
- Take your time on each task
- Test frequently (after every change)
- Commit when a task *works*, not just when it compiles
- If stuck, ask questions about:
  - Platform-specific syntax
  - Coordinate system confusion
  - Timing/deltaTime calculations
  - Why certain patterns were chosen

**Pitfalls to watch for:**
- Forgetting to multiply velocity by `deltaTime` (causes speed variance)
- Wrong coordinate origin (top-left vs bottom-left)
- Not calling `renderer.clear()` (previous frames don't erase)
- Collision checks *after* rendering (causes 1-frame lag)
