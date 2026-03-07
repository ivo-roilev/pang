# Archive — Completed Phase Changes

This folder contains **point-in-time snapshots** of each completed phase. Each subfolder is the full OpenSpec change artifact as it existed when that phase was archived.

## Contents

| Folder | Phase |
|--------|-------|
| `2026-03-05-phase-1-canvas-player/` | Phase 1: Core Canvas & Player |
| `2026-03-05-phase-2-physics-hazards/` | Phase 2: Physics & Hazards |
| `2026-03-05-phase-3-rope-mechanics/` | Phase 3: Rope & Ball-Rope Interaction |
| `2026-03-05-phase-4-ball-splitting/` | Phase 4: Ball Splitting & Win Condition |
| `2026-03-05-phase-5-multi-level/` | Phase 5: Multi-level & Variants |
| `2026-03-05-phase-6-polish-juice/` | Phase 6: Polish & Juice |
| `2026-03-06-phase-7-powerups/` | Phase 7: Power-Ups |

## Rules

- **Immutable history** — archived files are never edited after archiving. They reflect the state of the change at completion time.
- **Not canonical** — `openspec/specs/` is the canonical source for current feature specifications. Archived specs may be older or delta-only versions.
- **specs/ subfolders differ** — each archive's `specs/` subfolder contains only the delta specs produced during that phase. The canonical `openspec/specs/` versions may have been updated in later phases.
- **For current specs**, always refer to `openspec/specs/<feature>/spec.md`, not the archive copies.
