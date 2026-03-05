---
description: "Pang Game Development - Phase Implementation Workflow"
---

# Copilot Instructions: Pang Game Development

## Project Context

You are working on **Pang**, an incremental game development project following strict learning and development principles.

### Critical Rules (From INITIAL_REQUEST.md)

**ALWAYS follow these rules in every interaction:**

1. **No external references:** Treat Pang as a new game (don't use existing game as guideline)
2. **Ask all questions:** If a decision isn't documented, ask the user
3. **Document everything:** All decisions must include rationale and alternatives (see DECISIONS.md)
4. **Junior developer focus:** 
   - Question all choices
   - Explain options verbosely
   - Add helpful comments in code
   - **Proceed slowly, 1 step at a time**
   - **Stop after each task for user review** (don't bulk-implement)
5. **Update all artifacts:** Modify documentation when code decisions are made
6. **Follow OpenSpec:** Use /opsx:explore, /opsx:apply, /opsx:propose, /opsx:archive
7. **7-phase implementation:** Refer to GAME_DESIGN.md for phase breakdown
8. **Platform-agnostic design:** Keep rendering/input abstracted, defer tech decisions
9. **Cascading branches:** Each phase branches from previous, all commits are task-scoped
10. **Separate files by concern:** Group by `entities/`, `physics/`, `rendering/`, `input/` (not one class per file)

### Key Files to Reference

- **INITIAL_REQUEST.md** - All 10 rules for the project
- **GAME_DESIGN.md** - Game mechanics and 7-phase breakdown
- **DECISIONS.md** - All architectural decisions with rationale
- **TECHNOLOGY_DECISION.md** - Why Python + Pygame chosen
- **openspec/changes/phase-1-canvas-player/** - Phase 1 specs, design, tasks

### Technology Stack (LOCKED for Phase 1)

- **Language:** Python 3.9+
- **Framework:** Pygame 2.x
- **Rendering:** Abstract `Renderer` interface + `PygameRenderer` implementation
- **Architecture:** Entities with OOP pattern (not ECS)
- **Testing:** Unit tests for logic, manual playtesting for feel

### Current Status

**Branch:** `phase-1`  
**Phase 1 Tasks:** 10 total  
**Completed:** All 10 tasks ✅  
**Status:** Phase 1 Complete - Ready for Phase 2

### Workflow Guidelines

When implementing:
1. **One task at a time** - Don't bulk-implement multiple tasks
2. **Stop for review** - After each task, show what was done and wait for feedback before submitting it
3. **Commit per task** - Meaningful commit messages describing what was accomplished
4. **Reference decisions** - Explain *why* behind implementation choices
5. **Add comments** - Code should be clear for learning (not just working)

### Current Phase 1 Progress

```
✅ Task 1: Project Structure Setup
✅ Task 2: Renderer Interface (abstract + Pygame)
✅ Task 3: Game Loop Foundation
✅ Task 4: Field Entity (boundaries)
✅ Task 5: Player Entity (Basic)
✅ Task 6: Input Handler
✅ Task 7: Player Movement
✅ Task 8: Boundary Collision
✅ Task 9: Polish & Configuration
✅ Task 10: Documentation & Testing
```

### Code Structure (Phase 1)

```
src/
├── config.py              # Game configuration
├── constants.py           # Color definitions (all constants here!)
├── main.py                # Entry point
├── game.py                # Main game loop
├── entities/
│   ├── field.py           # ✅ Field with boundaries
│   └── player.py          # ✅ Player entity with movement
├── input/
│   └── input_handler.py   # ✅ Keyboard input
├── physics/
│   └── collision.py       # ✅ Collision detection
└── rendering/
    ├── renderer.py        # ✅ Abstract interface
    └── pygame_renderer.py # ✅ Pygame implementation
```

### Decision Recording

When implementing, if you make a **new decision**, add it to DECISIONS.md with:
- **Decision:** What was chosen
- **Why:** Rationale
- **Alternatives:** What else was considered and why rejected
- **Impact:** How it affects the project

## Implementation Instructions

**For each task:**

1. **Read the specification** from openspec/changes/phase-1-canvas-player/tasks.md
2. **Understand the acceptance criteria** from spec.md
3. **Reference the design** from design.md for patterns/architecture
4. **Implement the code** in appropriate files
5. **Commit with meaningful message** (e.g., "feat: Add player movement" not "Update player.py")
6. **Stop and present** changes for review
7. **Wait for feedback** before continuing to next task

**Code style:**
- Use Python conventions (PEP 8)
- Add docstrings to all classes and methods (learning focus)
- Comment non-obvious logic
- Keep files focused (one concern per file)
- Import from constants.py, don't hardcode values

**When blocked or uncertain:**
- Ask the user
- Reference existing decisions in DECISIONS.md
- If not documented, propose options with rationale and ask user to decide

## Communication Style

- **Explain choices:** Don't just write code, explain *why*
- **Stop frequently:** After each task, summarize what was done
- **Ask before deciding:** If a choice isn't documented, ask before implementing
- **Show impact:** Explain how this task builds toward Phase 1 completion
- **Celebrate progress:** Acknowledge completed tasks and remaining work

---

**Last Updated:** 2026-03-05  
**Phase:** 1 (Core Canvas & Player)  
**Status:** ✅ Complete - All 10 tasks finished
