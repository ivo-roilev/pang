# Phase 1: Core Canvas & Player

## What

Implement the foundational rendering system and player controls for the Pang game. This phase establishes the game loop, static field rendering, and responsive player movement within boundaries.

## Why

**Learning objectives:**
- Understand game loop architecture (update/render cycles)
- Practice handling user input and state management
- Build a working foundation for subsequent phases

**Project objectives:**
- Create a playable (but minimal) experience to validate core mechanics
- Establish patterns and structure that scales to later phases
- Prove the platform-agnostic approach works

## Success Criteria

- [ ] Static field rendered (walls, ceiling, ground)
- [ ] Player sprite/representation visible
- [ ] Player responds to left/right input (keyboard)
- [ ] Player cannot move beyond walls (collision boundaries)
- [ ] Smooth frame rate (60 FPS or platform-appropriate)
- [ ] Code organized by concern (entities/, rendering/, etc.)

## Scope

**In scope:**
- Basic game loop (init, update, render)
- Field rendering (static boundaries)
- Player entity with position/velocity
- Input handling (left/right movement)
- Boundary collision detection
- Minimal visual representation (shapes acceptable)

**Out of scope:**
- Physics beyond basic movement
- Balls, ropes, or game mechanics
- Sound, score, or HUD
- Multiple levels or win/lose states
- Advanced graphics or animations

## Context

This is Phase 1 of a 7-phase incremental development plan:

1. **Phase 1** (this): Core Canvas & Player
2. Phase 2: Physics & Hazards
3. Phase 3: Rope & Ball-Rope Interaction  
4. Phase 4: Ball Splitting & Win Condition
5. Phase 5: Sound, Scores & Lives
6. Phase 6: Difficulty Scaling
7. Phase 7: Power-ups (optional)

Each phase builds on the previous, with separate branches and OpenSpec changes per phase.

## Key Architectural Decisions

### Branch Strategy
- Each phase has its own branch (e.g., `phase-1`)
- Phase N+1 branches from Phase N (cascading)
- Changes to earlier phases trigger rebases of dependent branches
- Merge to `main` after Phase 7 completion (or earlier if justified)

### Code Organization
- **Group by concern** (not one file per class)
- Structure: `entities/`, `physics/`, `rendering/`, `input/`, etc.
- May simplify/flatten later if folders have single files

### Commit Strategy
- Commit per **logical task completion** (not per file save)
- Commit messages describe what was accomplished
- Example: "Add player movement boundaries" not "Update player.js"

### Testing Approach
- **Unit tests** for pure logic (collision math, state transitions)
- **Manual playtesting** for feel and responsiveness
- Focus testing on what's testable; accept manual validation for UX

### Platform Agnosticism
- Defer technology decisions as late as possible (Rule 8)
- Keep rendering/input abstractions separable
- Allow for multiple platform implementations later

## Non-goals

- Optimizing performance beyond playable
- Pixel-perfect graphics or art
- Supporting mobile/touch input (keyboard only for Phase 1)
- Configuration or settings UI

## Risks & Unknowns

- **Technology choice still open** - Will need to pick rendering approach before implementation
- **"Basic rendering" undefined** - Canvas? Console? Terminal? (Resolve in design phase)
- **Input responsiveness** - May need input buffering or smoothing (defer if not an issue)

## Open Questions

1. What rendering system should Phase 1 use? (Canvas, console, terminal, other?)
2. Should player be represented as rectangle, sprite, or ASCII character?
3. What's acceptable frame rate for our chosen platform?
4. Do we need a config file for field dimensions, or hardcode for Phase 1?
