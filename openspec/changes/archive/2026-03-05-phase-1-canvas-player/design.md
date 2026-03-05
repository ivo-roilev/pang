# Design: Phase 1 - Core Canvas & Player

## Architecture Overview

```
┌──────────────────────────────────────────────────┐
│              Game Loop Manager                   │
│  ┌─────────┐   ┌────────┐   ┌────────┐        │
│  │  Init   │──▶│ Update │──▶│ Render │────┐   │
│  └─────────┘   └────────┘   └────────┘    │   │
│                      ▲                      │   │
│                      └──────────────────────┘   │
└──────────────────────────────────────────────────┘
        △                   △              △
        │                   │              │
   ┌────┴────┐         ┌────┴────┐   ┌───┴─────┐
   │ Entities│         │ Physics │   │Rendering│
   │         │         │         │   │         │
   │-Field   │         │-Collision  │-Renderer │
   │-Player  │         │         │   │(abstract)│
   └─────────┘         └─────────┘   └─────────┘
        △
        │
   ┌────┴────┐
   │  Input  │
   │         │
   │-Handler │
   └─────────┘
```

## Layered Architecture

### Game Logic Layer (Platform-Independent)
- **Game** - Loop orchestration, state management
- **Entities** - Field, Player (data + behavior)
- **Physics** - Collision detection and response
- Contains NO rendering code, NO platform-specific imports

### Rendering Layer (Platform-Specific)
- **Renderer** - Abstract interface (language-independent)
- **Implementations** - PygameRenderer (Phase 1), CanvasRenderer (future), etc.
- Only this layer imports platform libraries

### Input Layer (Partially Abstracted)
- **InputHandler** - Abstract key checking interface
- Platform-specific implementation (Pygame in Phase 1)

---

## Core Systems

### Game Loop
**Responsibility:** Coordinate init → update → render cycle

**Pattern:**
- Fixed frame rate (60 FPS target)
- Variable delta time for frame-independent movement
- Update before render (standard order)

---

### Entity System
**Phase 1 Entities:**
- **Field** - Static boundaries (walls, ceiling, ground)
- **Player** - Movable character with position/velocity

**Pattern:** Each entity has `update(deltaTime)` and `render(renderer)` methods

---

### Input System
**Responsibility:** Abstract platform input to game actions

**Interface:**
- `isKeyPressed(key)` - Check if key currently pressed
- `update()` - Poll keys each frame

**Mappings:**
- Left arrow / A → Move left
- Right arrow / D → Move right

---

### Rendering System
**Responsibility:** Draw all entities to screen

**Interface:**
- `clear()` - Clear screen
- `drawRect(x, y, w, h, color)` - Draw rectangle
- `present()` - Display rendered frame

**Phase 1:** Pygame implementation
**Future:** Canvas, Rust, etc. (same interface, different implementation)

---

### Collision System
**Responsibility:** Detect and respond to player hitting walls

**Scope:** Boundary checking only (Phase 1)

**Logic:**
- Check if player position outside boundaries
- Clamp position to valid range
- Reset velocity to zero when clamped

---

## File Organization

```
src/
├─ entities/
│   ├─ field.py           
│   └─ player.py          
├─ input/
│   └─ input_handler.py   
├─ physics/
│   └─ collision.py       
├─ rendering/
│   ├─ renderer.py             # Abstract interface
│   └─ pygame_renderer.py      # Phase 1 implementation
├─ config.py                    # Settings
├─ constants.py                 # Colors
├─ game.py                      # Main loop
└─ main.py                      # Entry point
```

---

## Data Flow

User Input → InputHandler.update() → Player.velocity → Player.update() → Collision.check() → Render()

---

## Platform Agnosticism Strategy

**Goal:** Enable porting to web/Rust/etc. without rewriting game logic

### Separation Pattern

**Game logic files** remain unchanged for all platforms:
- game.py, entities/player.py, physics/collision.py
- Just translate to target language (Python → JavaScript/Rust)

**Rendering layer** changes per platform:
- Python: PygameRenderer
- JavaScript: CanvasRenderer  
- Rust: RaylibRenderer
- All implement same Renderer interface

**Result:** Same game logic, different rendering → Works on any platform

### Example

```python
# Phase 1 (Python + Pygame)
renderer = PygameRenderer(width, height)

# Phase X (JavaScript + Canvas)
renderer = CanvasRenderer(canvas)

# Same game loop works with both!
game_loop(renderer)
```

---

## Code Organization Principles

**By Concern, Not by Type:**
- ❌ Don't organize: class/, function/, constant/ folders
- ✅ Do organize: entities/, physics/, rendering/, input/ folders

**Clear Abstraction Layers:**
- Game logic doesn't import Pygame (or any rendering lib)
- Rendering layer handles all platform-specific code
- Input abstracted behind InputHandler interface

---

## Testing Approach

**Unit Tested:**
- Collision.check_player_boundaries() - math verification
- Player position updates - given velocity/deltaTime
- Input mappings - key press detection

**Manual Validated:**
- Smooth movement feel
- No visual stuttering
- Player stops exactly at walls

---

## Detailed Requirements

Full specification of functional requirements, data models, edge cases, and acceptance criteria: See **spec.md**

## Implementation Tasks

Work breakdown and task sequence: See **tasks.md**
