---
description: "Pang Game Development - Phase Implementation Workflow"
---

# Copilot Instructions: Pang Game Development

## Project Context

You are working on **Pang**, an incremental game development project following strict learning and development principles.

### Critical Rules

See [INITIAL_REQUEST.md](../docs/INITIAL_REQUEST.md) for the full list of 10 project rules. Key reminders:

- **One task at a time** — stop for user review after each task (Rule 4)
- **Document all decisions** — rationale + alternatives in DECISIONS.md (Rule 3)
- **Platform-agnostic design** — keep rendering/input abstracted (Rule 8)
- **Separate files by concern** — `entities/`, `physics/`, `rendering/`, `input/` (Rule 10)
- **Ask before deciding** — if a choice isn't documented, ask (Rule 2)

### Key Files to Reference

- **[INITIAL_REQUEST.md](../docs/INITIAL_REQUEST.md)** - All 10 project rules (source of truth)
- **[GAME_DESIGN.md](../docs/GAME_DESIGN.md)** - Game mechanics and 7-phase breakdown
- **[DECISIONS.md](../docs/DECISIONS.md)** - All architectural decisions with rationale
- **[TECHNOLOGY_DECISION.md](../docs/TECHNOLOGY_DECISION.md)** - Why Python + Pygame chosen
- **openspec/changes/archive/** - Completed phase specs (Phases 1–7)
- **openspec/changes/scoring-system/** - Active change (scoring system, in-progress)

### Technology Stack

- **Language:** Python 3.9+
- **Framework:** Pygame 2.x
- **Rendering:** Abstract `Renderer` interface + `PygameRenderer` implementation
- **Architecture:** Entities with OOP pattern (not ECS)
- **Testing:** Unit tests for logic, manual playtesting for feel
- See [TECHNOLOGY_DECISION.md](../docs/TECHNOLOGY_DECISION.md) for full rationale and porting strategy

### Current Status

**All 7 phases complete. Active change: `scoring-system` (in-progress).**

| Phase | Name | Status |
|-------|------|--------|
| 1 | Core Canvas & Player | ✅ Complete |
| 2 | Physics & Hazards | ✅ Complete |
| 3 | Rope & Ball-Rope Interaction | ✅ Complete |
| 4 | Ball Splitting & Win Condition | ✅ Complete |
| 5 | Multi-level & Variants | ✅ Complete |
| 6 | Polish & Juice | ✅ Complete |
| 7 | Power-ups | ✅ Complete |

**Active change:** `scoring-system` — see `openspec/changes/scoring-system/`  
See [GAME_DESIGN.md](../docs/GAME_DESIGN.md) for full phase descriptions and rationale.

### Code Structure

```
src/
├── config.py                  # Game configuration and all constants
├── main.py                    # Entry point
├── game.py                    # Game loop + state machine
├── entities/
│   ├── field.py               # Field boundaries
│   ├── player.py              # Player entity and movement
│   ├── ball.py                # Ball entity with physics
│   ├── ball_manager.py        # Ball collection, splitting, win condition
│   ├── rope.py                # Rope entity and shooting mechanics
│   ├── level_manager.py       # Level progression and generation
│   ├── power_up.py            # Power-up entity and types
│   ├── power_up_manager.py    # Power-up spawning and collection
│   ├── power_up_effects.py    # Active effect timers and stacking
│   └── score_manager.py       # Score tracking and persistence
├── input/
│   └── input_handler.py       # Keyboard input
├── physics/
│   └── collision.py           # Collision detection (boundaries, ball, rope)
└── rendering/
    ├── renderer.py            # Abstract renderer interface
    ├── pygame_renderer.py     # Pygame implementation
    ├── camera.py              # Camera shake and viewport effects
    ├── particle_system.py     # Particle effects (explosions, collection)
    └── ui_renderer.py         # HUD, score display, power-up overlay

tests/
    test_*.py                  # Unit and integration tests (one file per entity/system)
```

### Decision Recording

When implementing, if you make a **new decision**, add it to DECISIONS.md with:
- **Decision:** What was chosen
- **Why:** Rationale
- **Alternatives:** What else was considered and why rejected
- **Impact:** How it affects the project

## Implementation Instructions

**For each task:**

1. **Read the specification** from the active change's `tasks.md` (e.g., `openspec/changes/scoring-system/tasks.md`)
2. **Understand the acceptance criteria** from the change's `specs/` folder
3. **Reference the design** from the change's `design.md` for patterns/architecture
4. **Implement the code** in appropriate files
5. **Commit with meaningful message** (e.g., "feat: Add player movement" not "Update player.py")
6. **Stop and present** changes for review
7. **Wait for feedback** before continuing to next task

**Code style:**
- Use Python conventions (PEP 8)
- Add docstrings to all classes and methods (learning focus)
- Comment non-obvious logic
- Keep files focused (one concern per file)
- Import from `config.py`, don't hardcode values

**When blocked or uncertain:**
- Ask the user
- Reference existing decisions in DECISIONS.md
- If not documented, propose options with rationale and ask user to decide

## Glossary Maintenance (AUTOMATIC REQUIREMENT)

**Why:** Prevents terminology drift across phases and documentation.

**Glossaries:**
- [GLOSSARY.md](../docs/GLOSSARY.md) - Player-focused game terms (Ball, Rope, Hazard, etc.)
- [TECHNICAL_GLOSSARY.md](../docs/TECHNICAL_GLOSSARY.md) - Developer-focused technical terms (Entity, Collision, Physics, etc.)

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
- **Show impact:** Explain how this task builds toward the current change's completion
- **Celebrate progress:** Acknowledge completed tasks and remaining work

---

**Last Updated:** 2026-03-07  
**Phase:** All 7 phases complete  
**Status:** ✅ Phases 1–7 complete — Scoring System change in-progress
