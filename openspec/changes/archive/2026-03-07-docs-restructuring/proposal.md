## Why

The project is ready for higher management review and potential developer handoff. An audit of all documentation and OpenSpec artifacts found **15 discrepancies** (stale references, conflicting phase lists, wrong file extensions), **7 duplication areas** (same content repeated across 3-4 files), and **2 audience gaps** (no player-facing game pitch, no structured player manual). The documentation needs to be cleaned up, deduplicated, and tiered by audience before it can be presented externally.

## What Changes

### Group A: File Removals & Relocations (Cleanup)
- **Remove** `CONTRADICTION_ANALYSIS.md` — fold its 3 findings into `DECISIONS.md` change log
- **Remove** `openspec/specs/multi-tier-balls/` — fully duplicates content from `ball-splitting` and `ball-size-hierarchy` specs; move unique scoring content to `scoring-system/specs/scoring/spec.md`
- **Remove** `openspec/changes/archive/2026-03-05-phase-1-canvas-player/spec.md` — byte-for-byte duplicate of `specs/phase-1/spec.md` in same archive
- **Relocate** `PLAYTESTING_GUIDE_PHASE_6.md` into `openspec/changes/archive/2026-03-05-phase-6-polish-juice/PLAYTESTING_GUIDE.md`

### Group B: Discrepancy Fixes & Deduplication (Audit)
- **Fix** `DECISIONS.md` — remove stale original phase list, update "Optional Phase 7" and "Open Questions", fix `.js` → `.py` in code examples, fold contradiction findings into change log
- **Fix** `TECHNOLOGY_DECISION.md` — clarify mixed file extensions in porting example
- **Fix** `copilot-instructions.md` — update status from "Phase 1 Complete" to "Phase 7 Complete + Scoring In-Progress", update code structure and task progress
- **Fix** `GLOSSARY.md` — correct future terms section (wrong phase references)
- **Fix** `README.md` — expand documentation section to reference all phases and specs
- **Fix** `openspec/specs/*.md` — fill all 6 "TBD" purpose fields with proper descriptions
- **Fix** `GAME_DESIGN.md` — reconcile spawn chance inconsistency (Core Gameplay vs Phase 7 section)
- **Deduplicate** cross-references between GLOSSARY and TECHNICAL_GLOSSARY (add "see also" links, ensure no conflicting definitions)
- **Deduplicate** phase descriptions (GAME_DESIGN.md is source of truth; README and copilot-instructions reference, not repeat)
- **Deduplicate** project rules in copilot-instructions (reference INITIAL_REQUEST.md instead of repeating)
- **Add** `openspec/changes/archive/README.md` explaining archive structure and that `openspec/specs/` is canonical

### Group C: Audience Tiering (New Files & Restructuring)
- **Create** `ABOUT.md` — 10-15 line player-facing game pitch (T1.a — "box blurb")
- **Create** `PLAYER_GUIDE.md` — narrative player manual restructured from GLOSSARY.md content (T1.b)
- **Trim** `GLOSSARY.md` to a quick-reference appendix linking to PLAYER_GUIDE.md
- **Restructure** `README.md` into T2-friendly top half (managers) + T3-friendly bottom half (developers), with a reading guide table routing audiences
- **Trim** `GAME_DESIGN.md` — remove implementation-level details (pixel values, config keys) that only developers need

## Capabilities

### New Capabilities
- `docs-cleanup`: File removals, relocations, and duplicate elimination across root-level and OpenSpec documentation
- `docs-audit`: Discrepancy fixes, deduplication, cross-referencing, and consistency enforcement across all existing documentation
- `docs-tiering`: Audience-tiered documentation structure with new player-facing files and restructured existing files

### Modified Capabilities
_(No existing spec-level behavior changes — this is documentation-only work)_

## Impact

- **Affected files:** All root-level `.md` files, `copilot-instructions.md`, 6 files in `openspec/specs/`, `openspec/changes/scoring-system/specs/scoring/spec.md`, archive README
- **New files:** `ABOUT.md`, `PLAYER_GUIDE.md`, `openspec/changes/archive/README.md`
- **Deleted files:** `CONTRADICTION_ANALYSIS.md`, `openspec/specs/multi-tier-balls/`, Phase 1 archive root `spec.md`
- **Relocated files:** `PLAYTESTING_GUIDE_PHASE_6.md` → Phase 6 archive
- **No code changes** — documentation and OpenSpec artifacts only
- **No test changes** — no functional impact
