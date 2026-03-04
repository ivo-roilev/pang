# Phase 1: Core Canvas & Player

## Overview

Establish the foundational game loop, field rendering, and player movement system. When complete, players can control a character that moves horizontally within a bounded field.

## Why

**Learning:**
- Understand game loop architecture (update/render cycles)
- Practice input handling and state management
- Establish patterns for later phases

**Objectives:**
- Create a minimal playable experience
- Prove the platform-agnostic architecture approach
- Build foundation for Phases 2-7

## Scope

**In:** Core game loop, field boundaries, player movement, keyboard input, boundary collision
**Out:** Physics, balls, ropes, sound, scoring, levels

## Context

Phase 1 of 7-phase plan:
1. Core Canvas & Player (this phase)
2. Physics & Hazards
3. Rope & Ball-Rope Interaction
4. Ball Splitting & Win Condition
5. Sound, Scores & Lives
6. Difficulty Scaling
7. Power-ups (optional)

Each phase has its own branch and incremental commits.

---

## Requirements

See **spec.md** for complete specification including:
- Functional requirements (FR-1 through FR-7)
- Non-functional requirements (NFR-1 through NFR-3)
- User interactions and edge cases
- Data model and validation criteria

## Architecture

See **design.md** for:
- System architecture and data flow
- Component responsibilities
- Platform-agnostic design approach
- File and folder structure

## Work

See **tasks.md** for:
- 10 concrete implementation tasks
- Task breakdown and dependencies
- Acceptance criteria per task
- Expected outputs and commits
