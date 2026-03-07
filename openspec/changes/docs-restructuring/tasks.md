# Tasks: Documentation Restructuring

**Execution order:** Group A → Group B → Group C. Within each group, tasks can be done in any order unless noted.

---

## Group A: File Removals & Relocations (Cleanup)

### 1. Remove CONTRADICTION_ANALYSIS.md

- [x] 1.1 Read `CONTRADICTION_ANALYSIS.md` fully — identify all 3 findings and prevention strategies
- [x] 1.2 Read `DECISIONS.md` — locate the "Change Log" section at the bottom
- [x] 1.3 Add a new change log entry to DECISIONS.md capturing all 3 findings (player-ball collision algorithm, ceiling behavior terminology, ball rendering consistency), their resolutions, and prevention measures adopted
- [x] 1.4 Verify copilot-instructions.md says "circle-rectangle collision" for player-ball collision (not "AABB") — fix if needed
- [x] 1.5 Delete `CONTRADICTION_ANALYSIS.md`
- [x] 1.6 Search all `.md` files for references to `CONTRADICTION_ANALYSIS.md` — update any found to point to DECISIONS.md

### 2. Remove multi-tier-balls Spec

- [x] 2.1 Read `openspec/specs/multi-tier-balls/spec.md` fully
- [x] 2.2 Read `openspec/specs/ball-splitting/spec.md` and `openspec/specs/ball-size-hierarchy/spec.md` — confirm all non-scoring content is already covered
- [x] 2.3 Read `openspec/changes/scoring-system/specs/scoring/spec.md` — identify where to add the scoring complexity content
- [x] 2.4 Add "Size-Based Scoring Complexity" section to scoring/spec.md with hits-to-eliminate data for all ball tiers
- [x] 2.5 Verify moved content doesn't conflict with existing scoring spec content
- [x] 2.6 Delete `openspec/specs/multi-tier-balls/` folder
- [x] 2.7 Search all `.md` files for references to `multi-tier-balls` — update links to point to `ball-splitting` or `ball-size-hierarchy` as appropriate

### 3. Remove Duplicate Phase 1 Archive Spec

- [x] 3.1 Verify both files are identical: `openspec/changes/archive/2026-03-05-phase-1-canvas-player/spec.md` and `openspec/changes/archive/2026-03-05-phase-1-canvas-player/specs/phase-1/spec.md`
- [x] 3.2 Delete the root-level copy: `openspec/changes/archive/2026-03-05-phase-1-canvas-player/spec.md`
- [x] 3.3 Search for references to the deleted root-level path — update to `specs/phase-1/spec.md`

> **Decision (2026-03-07):** Files are NOT identical — the root `spec.md` is the full/detailed Phase 1 specification; `specs/phase-1/spec.md` is the condensed delta version. Both are intentionally kept. The archive structure uses root-level spec for full context and `specs/` subfolder for the delta. No deletion performed.

### 4. Relocate Playtesting Guide

- [x] 4.1 Move `PLAYTESTING_GUIDE_PHASE_6.md` to `openspec/changes/archive/2026-03-05-phase-6-polish-juice/PLAYTESTING_GUIDE.md`
- [x] 4.2 Search all `.md` files for references to `PLAYTESTING_GUIDE_PHASE_6.md` — update to new path
- [x] 4.3 Verify file renders correctly at new location (no broken relative links inside it)

### 5. Group A Verification

- [x] 5.1 Confirm root directory has exactly 8 `.md` files: README, GAME_DESIGN, DECISIONS, TECHNOLOGY_DECISION, GLOSSARY, TECHNICAL_GLOSSARY, INITIAL_REQUEST, copilot-instructions
- [x] 5.2 Confirm `openspec/specs/` has 11 feature spec folders (multi-tier-balls removed)
- [x] 5.3 Grep for `CONTRADICTION_ANALYSIS` across all `.md` files — expect 0 hits
- [x] 5.4 Grep for `PLAYTESTING_GUIDE_PHASE_6` at root level — expect 0 hits

---

## Group B: Discrepancy Fixes & Deduplication (Audit)

### 6. Fix DECISIONS.md

- [x] 6.1 Remove the original planning-era phase list (Phase 5 = "Sound, Scores & Lives", Phase 6 = "Difficulty Scaling", Phase 7 = "Power-ups (Optional)")
- [x] 6.2 Keep the "Phase Structure Evolution" section but frame it clearly as historical ("Original → Implemented") 
- [x] 6.3 Update "Optional Phase 7" section to reflect power-ups were fully implemented
- [x] 6.4 Update "Open Questions" — mark resolved items (tech stack, power-up rates, difficulty curve) as resolved; note lives system was descoped
- [x] 6.5 Fix all `.js` file extensions to `.py` in code examples (File Organization, Entity System, etc.)
- [x] 6.6 Fix JavaScript code syntax to Python syntax in entity and game loop pattern examples
- [x] 6.7 Replace duplicated tech stack details with reference to TECHNOLOGY_DECISION.md (keep only a 1-2 line summary)
- [x] 6.8 Grep DECISIONS.md for `.js` — confirm 0 hits

### 7. Fix TECHNOLOGY_DECISION.md

- [x] 7.1 In the "How Porting Works" section, clearly label Python files as "(current)" and JS/Rust files as "(target)" in the directory tree examples
- [x] 7.2 Fix the `Game.js` reference in the Python directory tree to `game.py`

### 8. Fix copilot-instructions.md

- [x] 8.1 Update project status to "Phase 7 Complete + Scoring System In-Progress"
- [x] 8.2 Update code structure listing to show all current source files (entities/ball.py, entities/ball_manager.py, entities/power_up.py, etc.)
- [x] 8.3 Verify player-ball collision says "circle-rectangle collision" (should be done in task 1.4, confirm here)
- [x] 8.4 Replace duplicated 10-rules listing with reference to INITIAL_REQUEST.md
- [x] 8.5 Replace duplicated phase descriptions with reference to GAME_DESIGN.md

### 9. Fix GLOSSARY.md

- [x] 9.1 Update "Future Game Terms" section: change "Lives (Phase 5)" to "Lives — Planned (not yet scheduled)"
- [x] 9.2 Change "Score (Phase 5)" to "Score — See scoring-system change (openspec/changes/scoring-system/)"
- [x] 9.3 Change "Sound Effects (Phase 5)" to "Sound Effects — Planned (not yet scheduled)"

### 10. Fix README.md

- [x] 10.1 Expand documentation section to reference all 7 phases (archive paths), standalone specs, and scoring-system change
- [x] 10.2 Add reference to GAME_DESIGN.md in the phase features section ("See GAME_DESIGN.md for full design rationale")

### 11. Fix Standalone Spec Purpose Fields

- [x] 11.1 Fill purpose field in `openspec/specs/ball-size-hierarchy/spec.md` (currently "TBD - created by archiving change phase-5-multi-level")
- [x] 11.2 Fill purpose field in `openspec/specs/ball-visuals/spec.md` (currently "TBD - created by archiving change phase-6-polish-juice")
- [x] 11.3 Fill purpose field in `openspec/specs/camera-shake/spec.md` (currently "TBD - created by archiving change phase-6-polish-juice")
- [x] 11.4 Fill purpose field in `openspec/specs/countdown-transitions/spec.md` (currently "TBD - created by archiving change phase-5-multi-level")
- [x] 11.5 Fill purpose field in `openspec/specs/level-management/spec.md` (currently "TBD - created by archiving change phase-5-multi-level")
- [x] 11.6 Fill purpose field in `openspec/specs/particle-effects/spec.md` (currently "TBD - created by archiving change phase-6-polish-juice")
- [x] 11.7 Grep `openspec/specs/` for "TBD" — confirm 0 hits

### 12. Fix GAME_DESIGN.md Spawn Chance Inconsistency

- [x] 12.1 Read `src/config.py` to find the implemented spawn chance values (source of truth)
- [x] 12.2 Update Core Gameplay section to match implemented values
- [x] 12.3 Update Phase 7 section to match implemented values
- [x] 12.4 Verify both sections now state the same values

### 13. Add Cross-References Between Glossaries

- [x] 13.1 Add a header note to GLOSSARY.md: "For technical and developer terms, see [TECHNICAL_GLOSSARY.md]"
- [x] 13.2 Add a header note to TECHNICAL_GLOSSARY.md: "For player-facing game terms, see [GLOSSARY.md]"
- [x] 13.3 Verify shared terms (Ball, Player, Field, Hazard, Rope, Collision) have complementary, non-contradictory definitions across both files

### 14. Create Archive README

- [x] 14.1 Create `openspec/changes/archive/README.md` explaining: archive folders contain point-in-time snapshots from each phase; `openspec/specs/` is the canonical source for current specifications; archived files are immutable history; specs/ subfolders within each archive may differ from canonical specs

### 15. Group B Verification

- [x] 15.1 Grep DECISIONS.md for `.js` — expect 0 hits
- [x] 15.2 Grep `openspec/specs/` for "TBD" — expect 0 hits
- [x] 15.3 Confirm copilot-instructions.md status matches README.md status
- [x] 15.4 Confirm GAME_DESIGN.md spawn chance values are internally consistent
- [x] 15.5 Confirm every root `.md` file has explicit references to its related detail docs

---

## Group C: Audience Tiering (New Files & Restructuring)

### 16. Create ABOUT.md (T1.a — Game Pitch)

- [x] 16.1 Read first paragraph of GAME_DESIGN.md for source content
- [x] 16.2 Create `docs/ABOUT.md`: 10-15 line player-facing game pitch in excited, concise tone
- [x] 16.3 Mention: ropes, ball splitting, power-ups (name at least 3), progressive levels, lose condition
- [x] 16.4 Verify no technical terms, phase numbers, pixel values, or config references

### 17. Create PLAYER_GUIDE.md (T1.b — Player Manual)

- [x] 17.1 Read GLOSSARY.md fully — identify all content to restructure
- [x] 17.2 Read README.md controls section for keyboard mappings
- [x] 17.3 Create `docs/PLAYER_GUIDE.md` with these sections in order: Controls, Objective, The Ball, The Rope, Ball Splitting, Levels, Power-Ups, Visual Cues, Game Over & Restart
- [x] 17.4 Power-Ups section: include a table with all 6 types showing name, effect, unlock level, and duration
- [x] 17.5 Source all content from existing GLOSSARY.md entries — do not invent new mechanics
- [x] 17.6 Verify all 9 sections are present and substantive

### 18. Trim GLOSSARY.md to Appendix

- [x] 18.1 Shorten each glossary entry to 1-2 sentences maximum
- [x] 18.2 Replace detailed explanations with "See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details" links
- [x] 18.3 Keep alphabetical structure intact
- [x] 18.4 Verify no terms were removed — every previous entry still exists (just shortened)

### 19. Restructure README.md with Reading Guide

- [x] 19.1 Add a reading guide table at the very top of README.md routing Players → PLAYER_GUIDE.md, Reviewers/Managers → README + GAME_DESIGN, Developers → DECISIONS + openspec/
- [x] 19.2 Add the ABOUT.md game pitch (or a link to it) near the top for project context
- [x] 19.3 Add a clear visual divider (`---`) between the manager-friendly top half (status, features) and developer-friendly bottom half (install, tests, structure, config)
- [x] 19.4 Verify managers can stop reading at the divider with a complete picture

### 20. Trim GAME_DESIGN.md for Manager Audience

- [x] 20.1 Replace specific pixel values (e.g., "5px radius", "20×20px") with plain-English descriptions ("small/medium/large")
- [x] 20.2 Remove config key references (e.g., "CONFIG['BALL_COLORS']") — replace with "See openspec/specs/ for implementation details"
- [x] 20.3 Remove internal architecture references — replace with plain English
- [x] 20.4 Grep GAME_DESIGN.md for `px` — expect 0 hits
- [x] 20.5 Grep GAME_DESIGN.md for `CONFIG\[` — expect 0 hits

### 21. Group C Verification

- [x] 21.1 Confirm `docs/ABOUT.md` exists (10-20 lines, no technical terms)
- [x] 21.2 Confirm `docs/PLAYER_GUIDE.md` exists with all 9 sections and complete power-up table
- [x] 21.3 Confirm `docs/GLOSSARY.md` entries are max 2 sentences each with links to PLAYER_GUIDE.md
- [x] 21.4 Confirm README.md has reading guide table as first content section
- [x] 21.5 Confirm README.md has `---` divider between manager and developer sections
- [x] 21.6 Confirm root directory has exactly 2 `.md` files (README, copilot-instructions) and `docs/` has exactly 8 `.md` files
- [x] 21.7 Scan all root and `docs/` `.md` files for broken internal markdown links — expect 0 broken links
