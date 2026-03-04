# Tasks: Phase 1 - Core Canvas & Player

## Prerequisites

Before starting implementation:
- [x] **DECISION MADE:** Python 3.9+ with Pygame 2.x
- [x] Set up development environment: `pip install pygame`
- [x] Initialize git repository (done)
- [x] Create `phase-1` branch from `main` (done)

---

## Implementation Tasks

### Task 1: Project Structure Setup
**Goal:** Create the folder structure and entry point

**Status:** ✅ COMPLETED

**Implementation (Python):**
```
src/
├─ entities/
│  └─ field.py           # ✅ Done
├─ input/
├─ physics/
├─ rendering/
│  ├─ renderer.py        # ✅ Done
│  └─ pygame_renderer.py # ✅ Done
├─ main.py               # ✅ Entry point
├─ game.py               # ✅ Game orchestration
├─ config.py             # ✅ Configuration
└─ constants.py          # ✅ Color constants
```

**Entry Point:**
```python
# src/main.py
from game import Game

def main():
    game = Game()
    game.init()
    game.start()

if __name__ == "__main__":
    main()
```

**Commit:** "feat: Set up Phase 1 project structure with Game class skeleton"

---

### Task 2: Renderer Interface
**Goal:** Create abstract renderer with basic drawing methods

**Status:** ✅ COMPLETED

**Implementation (Python):**
```python
# src/rendering/renderer.py
from abc import ABC, abstractmethod

class Renderer(ABC):
    """Abstract base class for rendering implementations."""
    
    @abstractmethod
    def clear(self):
        """Clear the screen/canvas."""
        pass
    
    @abstractmethod
    def draw_rect(self, x, y, width, height, color):
        """Draw a filled rectangle."""
        pass
    
    @abstractmethod
    def present(self):
        """Present/display the rendered frame."""
        pass
```

```python
# src/rendering/pygame_renderer.py
import pygame
from rendering.renderer import Renderer
from constants import COLORS

class PygameRenderer(Renderer):
    """Pygame-based renderer implementation."""
    
    def __init__(self, width, height, title):
        self.width = width
        self.height = height
        self.display = pygame.display.set_mode((width, height))
        pygame.display.set_caption(title)
    
    def clear(self):
        self.display.fill(COLORS["black"])
    
    def draw_rect(self, x, y, width, height, color):
        if isinstance(color, str):
            color = COLORS.get(color, COLORS["white"])
        pygame.draw.rect(self.display, color, (x, y, width, height))
    
    def present(self):
        pygame.display.flip()
```

**Key Design:**
- Abstract `Renderer` interface (platform-agnostic)
- `PygameRenderer` implements for Phase 1
- Can swap to `CanvasRenderer`, `RustRenderer` later without changing game logic

**Commit:** "feat: Add abstract Renderer interface and Pygame implementation"

---

### Task 3: Game Loop Foundation
**Goal:** Implement basic game loop (init, update, render cycle)

**Status:** ✅ COMPLETED

**Implementation (Python):**
```python
# src/game.py (excerpt)
import pygame
from rendering.pygame_renderer import PygameRenderer
from entities.field import Field
from entities.player import Player
from input.input_handler import InputHandler
from physics.collision import Collision
from config import CONFIG

class Game:
    def __init__(self):
        self.renderer = None
        self.field = None
        self.player = None
        self.input_handler = None
        self.running = True
        self.last_time = 0
    
    def init(self):
        """Initialize all game systems."""
        pygame.init()
        self.renderer = PygameRenderer(
            CONFIG["FIELD_WIDTH"],
            CONFIG["FIELD_HEIGHT"],
            "Pang - Phase 1"
        )
        self.field = Field(
            CONFIG["FIELD_WIDTH"],
            CONFIG["FIELD_HEIGHT"],
            CONFIG["WALL_THICKNESS"]
        )
        self.player = Player(
            x=CONFIG["FIELD_WIDTH"] // 2 - CONFIG["PLAYER_WIDTH"] // 2,
            y=CONFIG["FIELD_HEIGHT"] - CONFIG["WALL_THICKNESS"] - CONFIG["PLAYER_HEIGHT"],
            width=CONFIG["PLAYER_WIDTH"],
            height=CONFIG["PLAYER_HEIGHT"]
        )
        self.input_handler = InputHandler()
    
    def start(self):
        """Start the game loop."""
        clock = pygame.time.Clock()
        self.last_time = pygame.time.get_ticks()
        
        while self.running:
            current_time = pygame.time.get_ticks()
            delta_time = (current_time - self.last_time) / 1000.0
            self.last_time = current_time
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            
            self.update(delta_time)
            self.render()
            clock.tick(60)  # 60 FPS
        
        pygame.quit()
    
    def update(self, delta_time):
        """Update game state."""
        self.input_handler.update()
        self.player.update(delta_time, self.input_handler)
        Collision.check_player_boundaries(self.player, self.field)
    
    def render(self):
        """Render all entities."""
        self.renderer.clear()
        self.field.render(self.renderer)
        self.player.render(self.renderer)
        self.renderer.present()
```

**Key Pattern:**
- Fixed 60 FPS via `clock.tick(60)`
- Frame-independent movement via deltaTime
- Update before render (standard pattern)

**Commit:** Already included in Task 1 commit

---

### Task 4: Field Entity
**Goal:** Create static field with walls, ceiling, ground

**Status:** ✅ COMPLETED

**Implementation (Python):**
```python
# src/entities/field.py
class Field:
    """Represents the static game field with boundaries."""
    
    def __init__(self, width, height, wall_thickness):
        """Initialize the field.
        
        Args:
            width: Field width in pixels
            height: Field height in pixels
            wall_thickness: Thickness of walls/ceiling/ground in pixels
        """
        self.width = width
        self.height = height
        self.wall_thickness = wall_thickness
    
    def get_left_boundary(self):
        """Get X coordinate of left wall."""
        return self.wall_thickness
    
    def get_right_boundary(self):
        """Get X coordinate for right wall collision."""
        return self.width - self.wall_thickness
    
    def get_ground_y(self):
        """Get Y coordinate of ground (top edge)."""
        return self.height - self.wall_thickness
    
    def render(self, renderer):
        """Render all field boundaries.
        
        Args:
            renderer: Renderer instance to draw with
        """
        # Left wall
        renderer.draw_rect(0, 0, self.wall_thickness, self.height, "gray")
        
        # Right wall
        renderer.draw_rect(
            self.width - self.wall_thickness, 0,
            self.wall_thickness, self.height, "gray"
        )
        
        # Ceiling
        renderer.draw_rect(0, 0, self.width, self.wall_thickness, "gray")
        
        # Ground (visually distinct)
        renderer.draw_rect(
            0, self.height - self.wall_thickness,
            self.width, self.wall_thickness, "green"
        )
```

**Integration:**
- Created in `Game.init()`
- Called in `Game.render()`: `self.field.render(self.renderer)`
- Provides boundary getters for collision detection

**Commit:** "feat: Add Field entity with boundaries (walls, ceiling, ground)"

---

### Task 5: Player Entity (Basic)
**Goal:** Create player entity with position (no movement yet)

**Status:** ⏳ IN PROGRESS

**File:** `src/entities/player.py`

**Implementation:**
```python
# src/entities/player.py
class Player:
    """Represents the player character."""
    
    def __init__(self, x, y, width, height):
        """Initialize the player.
        
        Args:
            x: X position (pixels)
            y: Y position (pixels)
            width: Player width (pixels)
            height: Player height (pixels)
        """
        self.position = {"x": x, "y": y}
        self.dimensions = {"width": width, "height": height}
        self.velocity = {"x": 0, "y": 0}  # For Phase 1: no movement yet
    
    def update(self, delta_time, input_handler=None):
        """Update player state.
        
        Args:
            delta_time: Time since last frame (seconds)
            input_handler: InputHandler for future movement (Phase 7)
        """
        # Movement logic will be added in Task 7
        pass
    
    def render(self, renderer):
        """Render the player.
        
        Args:
            renderer: Renderer instance to draw with
        """
        renderer.draw_rect(
            self.position["x"],
            self.position["y"],
            self.dimensions["width"],
            self.dimensions["height"],
            "blue"  # Visual: blue rectangle
        )
```

**Integration:**
- Create in `Game.init()` at ground level, center of field
- Call in `Game.update()`: `self.player.update(delta_time, self.input_handler)`
- Call in `Game.render()`: `self.player.render(self.renderer)`

**Validation Checklist:**
- [ ] Player appears on screen as blue rectangle
- [ ] Player positioned on ground (not floating)
- [ ] Player centered horizontally in field
- [ ] Player contained between walls (no clipping)

**Commit:** "feat: Add Player entity (static position)"

---

### Task 6: Input Handler
**Goal:** Detect left/right keyboard input

**Status:** ⏳ NOT STARTED

**File:** `src/input/input_handler.py`

**Implementation:**
```python
# src/input/input_handler.py
import pygame

class InputHandler:
    """Handles keyboard input for the game."""
    
    def __init__(self):
        """Initialize input handler."""
        self.keys = {}  # Track current key states
    
    def update(self):
        """Update key states by polling Pygame.
        
        Call this once per frame to refresh key states.
        """
        self.keys = pygame.key.get_pressed()
    
    def is_key_pressed(self, key_code):
        """Check if a specific key is pressed.
        
        Args:
            key_code: Pygame key constant (e.g., pygame.K_LEFT)
        
        Returns:
            bool: True if key is currently pressed
        """
        return self.keys[key_code] if key_code < len(self.keys) else False
    
    def is_left_pressed(self):
        """Check if left movement key is pressed.
        
        Accepts: Left arrow OR 'A' key
        """
        return self.is_key_pressed(pygame.K_LEFT) or self.is_key_pressed(pygame.K_a)
    
    def is_right_pressed(self):
        """Check if right movement key is pressed.
        
        Accepts: Right arrow OR 'D' key
        """
        return self.is_key_pressed(pygame.K_RIGHT) or self.is_key_pressed(pygame.K_d)
```

**Integration:**
- Create in `Game.init()`: `self.input_handler = InputHandler()`
- Call in `Game.update()`: `self.input_handler.update()` (before player update)
- Pass to player: `self.player.update(delta_time, self.input_handler)`

**Why `update()` method?**
- Pygame key polling snapshots state each frame
- Must call once per frame to refresh key states
- Without this, keys appear "stuck"

**Validation Checklist:**
- [ ] No errors when keys pressed/released
- [ ] Left arrow and 'a' both work for left
- [ ] Right arrow and 'd' both work for right

**Commit:** "feat: Add input handler for keyboard controls"

---

### Task 7: Player Movement
**Goal:** Move player left/right based on input

**Status:** ⏳ NOT STARTED

**File:** `src/entities/player.py` (modify)

**Implementation:**
```python
# In Player.update() method:
def update(self, delta_time, input_handler):
    """Update player state based on input.
    
    Args:
        delta_time: Time since last frame (seconds)
        input_handler: InputHandler to check for key presses
    """
    MOVE_SPEED = 300  # Units per second (from CONFIG)
    
    # Update velocity based on input
    if input_handler.is_left_pressed():
        self.velocity["x"] = -MOVE_SPEED
    elif input_handler.is_right_pressed():
        self.velocity["x"] = MOVE_SPEED
    else:
        self.velocity["x"] = 0
    
    # Update position using deltaTime for frame-independent movement
    self.position["x"] += self.velocity["x"] * delta_time
```

**Why multiply by deltaTime?**
- Without it: movement is *frame-dependent* (faster if 120 FPS vs 60 FPS)
- With it: movement is *consistent* regardless of frame rate
- Example: MOVE_SPEED=300 pixels/sec → moves 300*(1/60)=5 pixels per frame at 60 FPS

**Integration:**
- Already passing `input_handler` to `player.update()` in `Game.update()`
- Just implement the logic

**Validation Checklist:**
- [ ] Player moves left when pressing left arrow or 'a'
- [ ] Player moves right when pressing right arrow or 'd'
- [ ] Player stops immediately when no key pressed
- [ ] Movement feels smooth (no stuttering)
- [ ] Speed feels reasonable (can cross screen in ~2-3 seconds)

**Commit:** "feat: Implement player left/right movement"

---

### Task 8: Boundary Collision
**Goal:** Prevent player from moving through walls

**Status:** ⏳ NOT STARTED

**File:** `src/physics/collision.py`

**Implementation:**
```python
# src/physics/collision.py
class Collision:
    """Handles collision detection and resolution."""
    
    @staticmethod
    def check_player_boundaries(player, field):
        """Keep player within field boundaries.
        
        Args:
            player: Player instance
            field: Field instance (for boundaries)
        """
        left_bound = field.get_left_boundary()
        right_bound = field.get_right_boundary() - player.dimensions["width"]
        
        # Left wall collision
        if player.position["x"] < left_bound:
            player.position["x"] = left_bound
            player.velocity["x"] = 0
        
        # Right wall collision
        if player.position["x"] > right_bound:
            player.position["x"] = right_bound
            player.velocity["x"] = 0
```

**Why this math?**
- `left_bound = wall_thickness` → left wall position
- `right_bound = width - wall_thickness - player_width` → rightmost valid x position
- If player moves past → clamp and zero velocity

**Integration:**
- Import in `Game`: `from physics.collision import Collision`
- Call in `Game.update()` *after* player movement:
  ```python
  self.player.update(delta_time, self.input_handler)
  Collision.check_player_boundaries(self.player, self.field)
  ```
- **Order matters!** Update first, clamp after

**Validation Checklist:**
- [ ] Player stops exactly at left wall edge (no overlap)
- [ ] Player stops exactly at right wall edge (no overlap)
- [ ] No gap between player and wall
- [ ] Player can move away from wall normally
- [ ] Collision feels "tight" (no sliding)

**Commit:** "feat: Add boundary collision detection for player"

---

### Task 9: Polish & Configuration
**Goal:** Tune values and add basic polish

**Status:** ✅ COMPLETED (with refinements)

**Files:**
```python
# src/config.py
CONFIG = {
    "FIELD_WIDTH": 800,
    "FIELD_HEIGHT": 600,
    "WALL_THICKNESS": 10,
    "PLAYER_WIDTH": 40,
    "PLAYER_HEIGHT": 60,
    "PLAYER_SPEED": 300,  # units per second
}

# src/constants.py
COLORS = {
    "white": (255, 255, 255),
    "black": (0, 0, 0),
    "gray": (128, 128, 128),
    "blue": (0, 0, 255),
    "green": (0, 255, 0),
    "red": (255, 0, 0),
}
```

**Refinements Made:**
- Constants extracted to separate files (per Rule 10)
- All hardcoded values centralized
- Easy to tune without editing multiple files

**Tuning Guidance:**
- **Too fast?** Lower `PLAYER_SPEED` (e.g., 200)
- **Too slow?** Raise `PLAYER_SPEED` (e.g., 400)
- **Player too big/small?** Adjust `PLAYER_WIDTH` and `PLAYER_HEIGHT`
- **Field too cramped?** Increase `FIELD_WIDTH` (but affects difficulty)

**Commit:** Already completed in Tasks 1-4

---

### Task 10: Documentation & Testing
**Goal:** Document code and add basic tests

**Status:** ⏳ NOT STARTED

**Actions:**

1. **Add docstrings to public methods** (already done, but review):
   - All classes have docstrings
   - All public methods documented
   - Parameter types and return values explained

2. **Create `tests/` directory and unit tests:**
   ```python
   # tests/test_collision.py
   import unittest
   from entities.player import Player
   from entities.field import Field
   from physics.collision import Collision
   
   class TestCollision(unittest.TestCase):
       def setUp(self):
           self.field = Field(800, 600, 10)
           self.player = Player(100, 100, 40, 60)
       
       def test_left_boundary(self):
           """Player stops at left wall."""
           self.player.position["x"] = -10  # Past left wall
           Collision.check_player_boundaries(self.player, self.field)
           self.assertEqual(self.player.position["x"], 10)  # wall_thickness
       
       def test_right_boundary(self):
           """Player stops at right wall."""
           self.player.position["x"] = 800  # Past right wall
           Collision.check_player_boundaries(self.player, self.field)
           # right_boundary = 800 - 10 - 40 = 750
           self.assertEqual(self.player.position["x"], 750)
   ```

3. **Create README.md:**
   ```markdown
   # Pang - Phase 1: Core Canvas & Player
   
   ## How to Run
   
   ```bash
   pip install pygame
   python src/main.py
   ```
   
   ## Controls
   - **Left Arrow** or **A**: Move player left
   - **Right Arrow** or **D**: Move player right
   - **Close Window**: Quit game
   
   ## Current Status
   - Phase 1 (Core Canvas & Player)
   - Tasks 1-10 complete
   - Player can move left/right within boundaries
   - Field renders with 4 boundaries
   ```

4. **Run tests:**
   ```bash
   python -m unittest discover tests/
   ```

**Validation Checklist:**
- [ ] All methods have docstrings
- [ ] Test file creates and passes
- [ ] README accurate and complete
- [ ] Another developer can run game from README instructions

**Commit:** "docs: Add unit tests and README documentation"

---

## Acceptance Criteria Validation

Before marking Phase 1 complete, verify **all** of these:

**Visual & Gameplay:**
- [ ] Static field renders with 4 boundaries (gray walls, green ground)
- [ ] Player visible as blue rectangle
- [ ] Player positioned on ground, centered horizontally
- [ ] Left arrow/A key moves player left smoothly
- [ ] Right arrow/D key moves player right smoothly
- [ ] Player stops exactly at walls (no overlap, no gap)
- [ ] Pressing both keys simultaneously: right takes precedence (or no motion)
- [ ] Game maintains ~60 FPS (smooth, no stuttering)

**Code Quality:**
- [ ] Code organized in folders by concern (entities/, physics/, rendering/, input/)
- [ ] All classes and public methods have docstrings
- [ ] No hardcoded values (all in config.py or constants.py)
- [ ] Clear separation: game logic ≠ rendering ≠ input

**Testing & Documentation:**
- [ ] At least one unit test exists (Collision.check_player_boundaries)
- [ ] Unit tests pass: `python -m unittest discover tests/`
- [ ] README.md documents how to run the game
- [ ] README.md explains controls
- [ ] README.md shows current phase status

**Platform Agnosticism (Architecture):**
- [ ] Renderer is abstract (game logic doesn't import PygameRenderer directly)
- [ ] InputHandler abstracted from Pygame internals
- [ ] Game logic works with any Renderer implementation

---

## Post-Implementation

1. **Final commit:** "feat: Complete Phase 1 - Core Canvas & Player"
2. **Update all artifacts:**
   - copilot-instructions.md (mark Phase 1 complete)
   - DECISIONS.md (any new decisions made during implementation)
   - GAME_DESIGN.md (record any gameplay decisions)
3. **Create `phase-2` branch** from `phase-1`:
   ```bash
   git checkout phase-1
   git branch phase-2 phase-1
   git checkout phase-2
   ```
4. **Manual playtesting:**
   - Can you move smoothly across the field?
   - Does it feel responsive?
   - Any visual glitches?
5. **Archive Phase 1 OpenSpec change** (when ready to move to Phase 2)

---

## Implementation Notes

**Process Reminders (Rule 4):**
- One task at a time (don't bulk-implement)
- Test after each change
- Commit when task *works*, not just when code runs
- Stop after each task for review (per Rule 4d)
- Add helpful comments in code (Rule 4c)

**Common Python/Pygame Pitfalls:**
- ❌ Forgetting to multiply velocity by `deltaTime` → speed varies with frame rate
- ❌ Wrong coordinate origin → y increases downward in Pygame (top-left)
- ❌ Not calling `renderer.clear()` → previous frames don't erase (visual artifacts)
- ❌ Collision checks *before* player render → player can appear in walls for 1 frame
- ❌ Not calling `input_handler.update()` each frame → keys appear "stuck"
- ❌ Mounting colors in code instead of constants.py → violates Rule 10

**Learning Points:**
- **deltaTime**: Frame-independent movement (key concept for all games)
- **Renderer abstraction**: Enables platform switching (Canvas, Rust, etc.)
- **Input polling vs events**: Pygame uses polling; different from JS DOM events
- **Collision response**: Always clamp position AND reset velocity
- **Separation of concerns**: Game logic ≠ rendering ≠ input (each in own module)

**Code Review Focuses:**
- Is game logic isolated from Pygame-specific code?
- Are all magic numbers in config.py or constants.py?
- Do method names use snake_case (Python convention)?
- Are docstrings present and helpful (learning focus)?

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
