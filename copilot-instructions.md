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
9. **Cascading branches:** Each phase branches from previous, all commits are task-scoped. Create a new branch when starting a new phase (e.g., `phase-2` branches from `phase-1`).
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

**Branch:** `phase-3`  
**Phase 1 Status:** ✅ Complete (all 10 tasks)
**Phase 2 Status:** ✅ Complete (all 9 tasks)
**Phase 3 Status:** 📋 Proposal Complete - Ready for Implementation
**Current Phase:** Phase 3 (Rope & Ball-Rope Interaction)

### Completed Phases

**Phase 1: Core Canvas & Player** ✅ COMPLETE
- All 10 tasks implemented and tested
- Player moves with keyboard input
- Boundaries enforced
- 60 FPS game loop running smoothly

**Phase 2: Physics & Hazards** ✅ COMPLETE
- All 9 tasks implemented and tested
- Ball physics with gravity (400 px/s²)
- Wall collisions with bouncing and damping
- Ceiling boundary (gravity-bound, no penetration)
- Ground collision with upward bounce
- Player-ball collision detection (circle-rectangle)
- Game over state machine
- Visual game over feedback
- 17 unit tests for physics system
- All tests passing (22/22 total with Phase 1 tests)

### Phase 2 Progress

```
✅ Task 1: Ball Entity & Initialization
✅ Task 2: Gravity Physics
✅ Task 3: Wall Collision - Left & Right
✅ Task 4: Ceiling Boundary Limit
✅ Task 5: Ground Collision & Bouncing
✅ Task 6: Player-Ball Collision Detection
✅ Task 7: Game Over State & Mechanics
✅ Task 8: Game Over Visual Feedback
✅ Task 9: Testing & Documentation
```

### Phase 3 Progress

```
📋 OpenSpec Proposal: Rope & Ball-Rope Interaction (SUBMITTED)
   ✅ proposal.md - Motivation and architectural overview
   ✅ design.md - 8 design decisions (rope movement, collision algorithm, rendering layer, etc.)
   ✅ specs/phase-3/spec.md - 5 requirements with 13 test scenarios
   ✅ tasks.md - 8 implementation tasks with acceptance criteria

⏳ Implementation (Ready to begin)
   - [ ] Task 1: Rope Entity & Initialization
   - [ ] Task 2: Rope Movement & Updating
   - [ ] Task 3: Rope-Ceiling Collision Detection
   - [ ] Task 4: Game State - Rope Active/Inactive Tracking
   - [ ] Task 5: Rope Shooting Mechanics & Input Handling
   - [ ] Task 6: Rope-Ball Collision Detection (head + side)
   - [ ] Task 7: Game Loop Integration
   - [ ] Task 8: Testing & Documentation
```

### Code Structure (Phase 1 + 2)

```
src/
├── config.py                  # ✅ Game configuration (Phase 1 + Phase 2 physics constants)
├── constants.py               # ✅ Color definitions
├── main.py                    # ✅ Entry point
├── game.py                    # ✅ Game loop + state machine (Phase 1 + Phase 2)
├── entities/
│   ├── field.py               # ✅ Field with boundaries (added get_ceiling_y())
│   ├── player.py              # ✅ Player entity
│   └── ball.py                # ✅ Ball entity with physics (Phase 2)
├── input/
│   └── input_handler.py       # ✅ Keyboard input
├── physics/
│   └── collision.py           # ✅ Collision detection (Phase 1 player boundaries + Phase 2 ball physics)
└── rendering/
    ├── renderer.py            # ✅ Abstract interface
    └── pygame_renderer.py     # ✅ Pygame implementation (added draw_text for game over)

tests/
├── test_collision.py          # ✅ Phase 1 collision tests (5 tests)
└── test_physics.py            # ✅ Phase 2 physics tests (17 tests)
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

## Glossary Maintenance (AUTOMATIC REQUIREMENT)

**Why:** Prevents terminology drift across phases and documentation.

**Glossaries:**
- [GLOSSARY.md](GLOSSARY.md) - Player-focused game terms (Ball, Rope, Hazard, etc.)
- [TECHNICAL_GLOSSARY.md](TECHNICAL_GLOSSARY.md) - Developer-focused technical terms (Entity, Collision, Physics, etc.)

**When to Update:**
- Introducing any new game concept or entity (e.g., "rope," "power-up") → Update GLOSSARY.md
- Introducing new technical concepts (e.g., new architecture pattern) → Update TECHNICAL_GLOSSARY.md
- Finding synonyms being used inconsistently → Document in both glossaries

**How to Update:**
1. Add new term to appropriate glossary (game term vs. technical term)
2. Write simple, clear explanation (2-3 sentences)
3. List common synonyms or related terms
4. Note any phase-specific terminology

**Quality Check Before Committing:**
- [ ] All new game terms documented in GLOSSARY.md?
- [ ] All new technical terms documented in TECHNICAL_GLOSSARY.md?
- [ ] Explanations are clear and match actual usage?
- [ ] Added to correct section of correct glossary?

**Reference in Every Phase Task Checklist:**
Each phase's tasks.md validation section should include:
> - [ ] All new game terms added to GLOSSARY.md
> - [ ] All new technical terms added to TECHNICAL_GLOSSARY.md

## Communication Style

- **Explain choices:** Don't just write code, explain *why*
- **Stop frequently:** After each task, summarize what was done
- **Ask before deciding:** If a choice isn't documented, ask before implementing
- **Show impact:** Explain how this task builds toward Phase 1 completion
- **Celebrate progress:** Acknowledge completed tasks and remaining work

---

**Last Updated:** 2026-03-05  
**Phase:** 3 (Rope & Ball-Rope Interaction)  
**Status:** 📋 OpenSpec artifacts submitted - Ready for implementation
