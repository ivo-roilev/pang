# Design: Phase 1 - Core Canvas & Player

## Architecture Overview

```
┌─────────────────────────────────────────────────────┐
│                    Game Loop                        │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐     │
│  │  Init    │───▶│  Update  │───▶│  Render  │──┐  │
│  └──────────┘    └──────────┘    └──────────┘  │  │
│                        ▲                          │  │
│                        └──────────────────────────┘  │
└─────────────────────────────────────────────────────┘
         │                    │                 │
    ┌────▼─────┐        ┌────▼─────┐     ┌────▼─────┐
    │  Input   │        │ Entities │     │ Renderer │
    │ Handler  │        │          │     │          │
    └──────────┘        └──────────┘     └──────────┘
```

## Core Systems

### 1. Game Loop

**Responsibility:** Orchestrate initialization, update, and render cycles

**Pattern:** Fixed timestep or variable delta time (decide based on platform)

```
function gameLoop(currentTime):
    deltaTime = currentTime - lastTime
    
    handleInput()
    update(deltaTime)
    render()
    
    lastTime = currentTime
    requestNextFrame(gameLoop)
```

**Key decisions:**
- Frame rate target: 60 FPS (or platform default)
- Update before render (standard game loop order)
- Single loop manages entire game state

---

### 2. Entity System

**Entities in Phase 1:**
- **Field** (static boundaries)
- **Player** (movable entity)

**Entity structure:**
```
Entity {
    position: {x, y}
    dimensions: {width, height}
    velocity: {x, y}  // Player only for now
    
    update(deltaTime)
    render(renderer)
}
```

**File organization:**
```
entities/
├─ Entity.js         (base class or interface)
├─ Field.js
└─ Player.js
```

---

### 3. Input System

**Responsibility:** Translate platform input to game actions

**Interface:**
```
InputHandler {
    isKeyPressed(key)
    update()  // Poll or event-driven
}
```

**Mappings (Phase 1):**
- Left arrow / A → Move left
- Right arrow / D → Move right

**File:** `input/InputHandler.js`

**Pattern:** Abstract from platform (keyboard, touch, gamepad) - Phase 1 implements keyboard only

---

### 4. Rendering System

**Responsibility:** Draw all entities to screen

**Interface:**
```
Renderer {
    clear()
    drawRect(x, y, width, height, color)
    present()  // Swap buffers if needed
}
```

**Phase 1 implementation:** TBD based on platform choice
- Option: Canvas (browser)
- Option: Console graphics (terminal)
- Option: SDL/similar (native)

**File:** `rendering/Renderer.js` (abstract) + implementation

---

### 5. Collision System (Basic)

**Responsibility:** Detect player hitting walls

**Logic:**
```
checkBoundaryCollision(player, field):
    if player.x < field.leftWall:
        player.x = field.leftWall
        player.velocity.x = 0
    
    if player.x + player.width > field.rightWall:
        player.x = field.rightWall - player.width
        player.velocity.x = 0
```

**File:** `physics/Collision.js`

---

## Data Flow

```
User Input
    ↓
InputHandler.update()
    ↓
Player.velocity updated
    ↓
Game.update(deltaTime)
    ↓
Player.position += velocity * deltaTime
    ↓
Collision.checkBoundaries(player, field)
    ↓
Player.position clamped to valid range
    ↓
Renderer.clear()
    ↓
Field.render(renderer)
    ↓
Player.render(renderer)
    ↓
Renderer.present()
```

---

## File Structure (Phase 1)

```
src/
├─ entities/
│   ├─ Field.js          (walls, ceiling, ground)
│   └─ Player.js         (movable character)
├─ input/
│   └─ InputHandler.js   (keyboard controls)
├─ physics/
│   └─ Collision.js      (boundary checks)
├─ rendering/
│   ├─ Renderer.js       (abstract interface)
│   └─ [Platform]Renderer.js  (implementation)
└─ Game.js               (main loop, orchestration)
```

Optional root files:
- `main.js` or `index.js` (entry point)
- `config.js` (field dimensions, player speed)

---

## Platform Agnosticism Strategy

**Goal:** Enable porting to web (JavaScript), Rust, or other platforms later without rewriting game logic.

### Separation of Concerns

**Game Logic Layer** (platform-independent):
- `Game.js` - Game loop orchestration
- `entities/` - Player, Ball, Rope (pure data + behavior)
- `physics/` - Collision, gravity, math

**These layers contain NO rendering code, NO Pygame imports, NO platform specifics.**

**Rendering Layer** (platform-specific):
- `rendering/Renderer.js` - Abstract interface (language-independent)
- `rendering/PygameRenderer.js` - Pygame implementation (specific to Phase 1)

**Input Layer** (partially abstracted):
- `input/InputHandler.js` - Abstracted from platform
- Implementation depends on Pygame for Phase 1

### Porting to Web (Phase X)

To release on web:

1. Port game logic files (1:1 translation Python → JavaScript)
2. Keep `Renderer` abstract interface (same method signatures)
3. Create new `CanvasRenderer.js` (replaces `PygameRenderer`)
4. No changes to game logic needed

```javascript
// Phase 1 (Python)
renderer = PygameRenderer()

// Phase X (JavaScript)
renderer = new CanvasRenderer()  // Different implementation, same interface
```

### Porting to Rust (Phase X)

Similar approach:

1. Port game logic to Rust (reuse algorithm design)
2. Keep `Renderer` trait (Rust concept of interface)
3. Create `RustEngineRenderer` (Raylib, Bevy, Macroquad, etc.)

```rust
// Phase 1 (Python)
let renderer = Box::new(PygameRenderer::new());

// Phase X (Rust)
let renderer = Box::new(RustEngineRenderer::new());  // Different impl, same trait
```

### What This Means for Implementation

**During Phase 1:**
- Organize code by abstraction layers
- If tempted to put Pygame directly in game logic → DON'T
- If rendering Pygame-specific → PUT IT IN `PygameRenderer`
- Keep game logic "dumb" (doesn't know about graphics)

**Example (DON'T do this):**
```python
# ❌ BAD - Pygame in game logic
class Player:
    def render(self):
        pygame.draw.rect(surface, color, rect)  # NO! Pygame here
```

**Example (DO this):**
```python
# ✅ GOOD - Abstracted rendering
class Player:
    def render(self, renderer):
        renderer.drawRect(self.x, self.y, self.w, self.h, self.color)
        # Renderer handles how to actually draw (doesn't matter)
```

**Benefits of this approach:**
- Phase 1 works great in Python
- Phase X → Web just means rewriting Game/Player/Physics to JavaScript
- Phase X → Rust just means rewriting Game/Player/Physics to Rust
- No "Oh no, we're locked into Pygame"

---

## Key Algorithms

### Player Movement

```
update(deltaTime):
    if InputHandler.isKeyPressed(LEFT):
        velocity.x = -MOVE_SPEED
    else if InputHandler.isKeyPressed(RIGHT):
        velocity.x = MOVE_SPEED
    else:
        velocity.x = 0
    
    position.x += velocity.x * deltaTime
    
    // Clamp to boundaries
    Collision.checkBoundaries(this, field)
```

**Constants:**
- `MOVE_SPEED`: TBD based on field size (e.g., 300 units/sec)

---

## Design Patterns

### Separation of Concerns
- **Entities** know their own state and behavior
- **Renderer** knows how to draw, not what to draw
- **Game** orchestrates, doesn't implement details

### Dependency Injection
- `Player.render(renderer)` receives renderer, doesn't create it
- Makes testing and platform switching easier

### Entity-Component (lightweight)
- Not full ECS, but entities have clear responsibilities
- Position/velocity are data, update/render are behaviors

---

## Configuration (Phase 1)

Hardcode for simplicity, extract to config in Phase 2+ if needed:

```
Field dimensions: 800x600 (or platform-appropriate)
Player size: 40x60
Player speed: 300 units/sec
Wall thickness: 10
```

---

## Testing Strategy

### Unit Testable:
- `Collision.checkBoundaries()` - verify clamping math
- Player position updates given velocity and deltaTime
- Input key mappings

### Manual Validation:
- Smooth movement feel
- No visual stuttering
- Player stops exactly at walls (no overlap or gap)

---

## Open Technical Decisions

These need resolution before implementation:

1. **Platform/technology:** Canvas? Console? SDL? Other?
   - Impacts: Renderer implementation, input handling, build setup
   
2. **Language:** JavaScript? TypeScript? Python? C#? Other?
   - Follow rule 8: decide as late as possible
   - Canvas → JS/TS natural; Console → Python/JS/C# all viable
   
3. **Coordinate system:** Origin top-left or bottom-left?
   - Affects rendering and collision math
   
4. **Units:** Pixels? Abstract units? Grid cells?
   - Affects scaling and resolution independence

---

## Alternatives Considered

### Entity System Alternatives

**Option A: Full ECS (Entity-Component-System)**
- ❌ Too complex for Phase 1
- ❌ Overkill for 2 entity types
- ✅ Could adopt later if needed

**Option B: Object-Oriented Entities** ← **CHOSEN**
- ✅ Simple and clear for learning
- ✅ Scales to Phase 4 complexity
- ✅ Easy to refactor if ECS needed later

**Option C: Procedural (no classes)**
- ❌ Doesn't meet Rule 10 (separate files)
- ❌ Harder to scale to multiple balls/ropes
- ✅ Could work for tiny prototype

---

### Rendering Alternatives

**Option A: Browser Canvas**
- ✅ Cross-platform (any OS with browser)
- ✅ Rich graphics APIs
- ✅ Easy to deploy (just HTML file)
- ❌ Requires web stack

**Option B: Terminal/Console Graphics**
- ✅ Platform-agnostic (ASCII/Unicode)
- ✅ No dependencies
- ❌ Limited visual fidelity
- ❌ Harder to do smooth animation

**Option C: Native Framework (SDL, Raylib, etc.)**
- ✅ Best performance
- ✅ Professional game approach
- ❌ Requires compilation/setup
- ❌ Platform-specific builds

**Decision deferred** per Rule 8 - will choose in tasks phase based on goals

---

## Migration Path to Phase 2

Phase 2 adds physics (gravity, bouncing ball). Design enables this by:

1. **Velocity already exists** in Entity structure
2. **Update loop** already separates logic from rendering
3. **Collision system** can extend to ball-wall and ball-player
4. **Entity system** scales to add Ball entity

No major refactoring expected between Phase 1 and 2.

---

## Performance Considerations

Phase 1 has minimal performance concerns:
- Only 2 entities (field + player)
- Simple rendering (rectangles)
- No complex physics

If performance issues arise, profile before optimizing. Likely culprits:
- Rendering inefficiency (redrawing static field every frame)
- Input polling too frequently
- Coordinate calculations in render loop

**Defer optimization** unless unplayable.
