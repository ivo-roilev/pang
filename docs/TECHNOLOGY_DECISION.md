# Technology Decision: Phase 1 Platform & Language

## Decision Point

Choose the rendering platform and programming language for Phase 1 implementation.

**Impact:** This affects all subsequent code, build process, testing strategy, and learning outcomes.

---

## Options Evaluated

### Option A: Browser Canvas (JavaScript/TypeScript)

**Platform:** Canvas API in web browser  
**Language:** JavaScript or TypeScript  
**Setup:** Node.js + npm

**Description:**
Use the HTML5 Canvas API to render 2D graphics. Game runs in browser, controlled via keyboard input from DOM events.

**Pros:**
- ✅ Cross-platform (any OS with browser)
- ✅ No compilation needed (run immediately)
- ✅ Easy sharing (just HTML + JS files)
- ✅ Rich graphics APIs (pixel manipulation, transforms)
- ✅ Mature ecosystem (Phaser, Babylon.js available)
- ✅ Good for learning game loops and rendering

**Cons:**
- ❌ Requires Node.js + npm setup
- ❌ WebBrowser dependency
- ❌ Event-driven input (vs polling)
- ❌ JavaScript quirks (type safety issues)
- TypeScript adds build complexity

**Best For:**
- Learning web-based game development
- Cross-platform deployment
- Visual polish and graphics

**Learning Value:**
- Modern web stack (npm, modules)
- DOM events and async patterns
- Graphics transformations

---

### Option B: Console/Terminal Graphics

**Platform:** Terminal/Console output  
**Language:** JavaScript (Node.js), Python, or C#  
**Setup:** Just language runtime

**Description:**
Render game using ASCII/Unicode characters. Update screen by clearing and reprinting. Input via stdin/terminal events.

**Pros:**
- ✅ No build setup (just runtime + text editor)
- ✅ Truly cross-platform (Linux, macOS, Windows all have terminals)
- ✅ Easy to understand rendering (character grid)
- ✅ No dependencies beyond language runtime
- ✅ Good for teaching fundamentals (no graphics library magic)

**Cons:**
- ❌ Limited visual fidelity (ASCII only)
- ❌ Smooth animation harder (screen flicker)
- ❌ Performance-dependent on terminal refresh rate
- ❌ No color control (platform-dependent)
- ❌ Harder to scale to later phases (graphics phase 6 would be painful)

**Best For:**
- Rapid prototyping
- Learning algorithm/logic without graphics distraction
- Minimal dependencies

**Learning Value:**
- Pure game logic (no graphics library abstraction)
- Performance optimization (terminal is slow!)
- Debugging in minimal environment

---

### Option C: Native Framework (Raylib / SDL2 / Monogame)

**Platform:** Native compiled application  
**Language:** C++ (Raylib/SDL) or C# (Monogame)  
**Setup:** Compiler + framework

**Description:**
Use a native game framework to render and handle input. Compiled executable runs on target OS.

**Pros:**
- ✅ Best performance (native code)
- ✅ Professional game development approach
- ✅ Full control (graphics, timing, input)
- ✅ Scales well to later phases
- ✅ Raylib is beginner-friendly

**Cons:**
- ❌ Requires compilation (C++, C#)
- ❌ Setup complexity (install compiler, SDK)
- ❌ Platform-specific builds needed
- ❌ More boilerplate code
- ❌ Steeper learning curve

**Best For:**
- Performance-critical games
- Professional development practices
- Long-term game projects

**Learning Value:**
- Compiled languages (C++/C#)
- Lower-level graphics concepts
- Build processes and deployment

---

### Option D: Python + Pygame

**Platform:** Python with Pygame library  
**Language:** Python  
**Setup:** Python + pip

**Description:**
Use Pygame for rendering and input handling. Pure Python implementation, good learning resource.

**Pros:**
- ✅ Simple syntax (Python is beginner-friendly)
- ✅ Large community (lots of tutorials)
- ✅ Quick to prototype
- ✅ Decent performance

**Cons:**
- ❌ Slower than native code
- ❌ Less suitable for web deployment
- ❌ Smaller game dev community than JavaScript/C++
- ❌ Third-party dependency (pip install)

**Best For:**
- Absolute beginners (Python syntax)
- Rapid experimentation
- Teaching game concepts

**Learning Value:**
- Python language
- Game library ecosystem
- Cross-platform considerations

---

## Decision Criteria

How we evaluate options:

1. **Learning Value** (junior developer responsibility) - Does it teach useful concepts?
2. **Platform Agnosticism** (Rule 8) - Can we easily switch platforms later?
3. **Setup Complexity** - Time to first working game
4. **Scalability** - How does it handle Phases 2-7?
5. **Deployment** - Can we easily share/run the game?

---

## Recommendation Framework

**If chosen:** <mark>DECISION PENDING - AWAITING USER INPUT</mark>

Each option has different tradeoffs:

- **Canvas:** Best for "get something on screen fast" + web deployment
- **Console:** Best for pure logic learning + minimal setup
- **Native:** Best for professional practices + performance
- **Pygame:** Best for Python learners + community resources

---

## What We Still Need to Know

1. **Do you prefer a specific language?** (JavaScript, Python, C++, C#, other)
2. **Do you want the game runnable in a browser?** Or desktop is fine?
3. **Is performance important?** Or learning important?
4. **How much time do you want to spend on setup vs. implementation?**

---

## Final Decision

**CHOSEN:** Python + Pygame (with platform-agnostic architecture)

**Why Python:**
- Beginner-friendly syntax (ideal for junior developer learning)
- Rapid prototyping (quick feedback loop)
- Pygame mature and well-documented
- Easy to understand rendering logic

**Why Keep It Platform-Agnostic:**
Python + Pygame satisfies Phase 1, but architecture allows:
- **Web port (Phase X):** Rewrite Renderer for JavaScript + Canvas (same game logic)
- **Rust port (Phase X):** Rewrite Renderer for Rust + game engine (same game logic)
- **Native port (Phase X):** Rewrite Renderer for C++/SDL (same game logic)

Game logic (Player, Ball, Physics, Collision) remains **implementation-independent**.

**Key Architecture Pattern:**
```python
class Renderer:  # Abstract interface
    def clear()
    def drawRect(x, y, w, h, color)
    def present()

class PygameRenderer(Renderer):  # Phase 1 implementation
    # Pygame-specific code

# To port to web: create JavaScriptRenderer
# To port to Rust: create RustRenderer
# Game logic never changes
```

**Rationale:**
1. **Junior developer learning:** Python is accessible, lets you focus on game loops not syntax
2. **Platform agnosticism:** Abstract renderer pattern lets us swap implementations later
3. **Fast iteration:** Pygame runs immediately (no compilation)
4. **Scalability:** Works for Phases 1-7 on desktop
5. **Future flexibility:** Clean separation means web/Rust ports are just renderer rewrites

**Alternatives Rejected:**

| Option | Why Rejected | What We Kept |
|--------|-------------|---------------|
| Canvas/JavaScript | Would be faster to web deploy, but Python is better for learning fundamentals | Abstract Renderer pattern lets us target JS later |
| Console/ASCII | More portable, but limited for Phases 5-7 (graphics, sound) | Architecture stays abstract |
| C++/Raylib | Professional, but too complex for junior dev learning | Design patterns suitable for C++ |
| Rust | Great language, but steep learning curve + slower to implement | Architecture designed to port to Rust later |

**Implementation Details:**
- Language: **Python 3.9+**
- Framework: **Pygame 2.x**
- Build tool: **pip** (standard Python)
- Entry point: `src/main.py`
- Rendering: Abstract `Renderer` interface + `PygameRenderer` implementation
- No platform-specific code in core logic

**How Porting Works (Example: Phase X → Web)**
```
Phase 1 — Python + Pygame (current):
  game/
    ├─ game.py          # Game loop (language-independent logic)
    ├─ entities/        # Player, Ball, etc. (pure logic)
    ├─ physics/         # Collision, etc. (math, no rendering)
    └─ rendering/
       ├─ Renderer.py   # Abstract interface
       └─ PygameRenderer.py  # Pygame implementation

Phase X — JavaScript + Canvas (target, example):
  game/
    ├─ game.js          # Same game loop (ported)
    ├─ entities/        # Same entities (ported)
    ├─ physics/         # Same physics (ported)
    └─ rendering/
       ├─ Renderer.js   # Same abstract interface
       └─ CanvasRenderer.js  # Canvas implementation (NEW)
```

Game files copy/adapt. Renderer → Renderer swap.

**Migration Path:**
- Phase 1-7: Desktop (Python + Pygame)
- Phase 7+: If web release desired, create CanvasRenderer, port logic to JS
- Phase 7+: If Rust release desired, rewrite in Rust with same architecture

**Setup Required:**
1. Install Python 3.9+
2. `pip install pygame`
3. Done — no compilation, no Node build tools

**Decision Made:** 2026-03-05
