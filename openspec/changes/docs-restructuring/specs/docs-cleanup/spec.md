## ADDED Requirements

### Requirement: CONTRADICTION_ANALYSIS.md findings folded into DECISIONS.md
All 3 findings from CONTRADICTION_ANALYSIS.md (player-ball collision algorithm, ceiling behavior terminology, ball rendering consistency) SHALL be added as a change log entry in DECISIONS.md before the file is deleted.

#### Scenario: Contradiction findings preserved
- **WHEN** CONTRADICTION_ANALYSIS.md is deleted
- **THEN** DECISIONS.md change log contains all 3 findings with their resolutions and prevention measures

### Requirement: multi-tier-balls spec removed with scoring content relocated
The `openspec/specs/multi-tier-balls/` folder SHALL be deleted. Its unique content (size-based scoring complexity — hits-to-eliminate per ball tier) SHALL be moved to `openspec/changes/scoring-system/specs/scoring/spec.md` before deletion.

#### Scenario: Scoring complexity content preserved
- **WHEN** multi-tier-balls/spec.md is deleted
- **THEN** scoring/spec.md contains a "Size-Based Scoring Complexity" section with hits-to-eliminate data for all ball tiers

#### Scenario: No duplicate spec content remains
- **WHEN** multi-tier-balls/ folder is deleted
- **THEN** no markdown file outside the archive references `multi-tier-balls` as a valid spec path

### Requirement: Duplicate Phase 1 archive spec removed
The root-level `openspec/changes/archive/2026-03-05-phase-1-canvas-player/spec.md` SHALL be deleted. The canonical copy at `specs/phase-1/spec.md` inside the same archive folder SHALL remain unchanged.

#### Scenario: Only one Phase 1 spec remains in archive
- **WHEN** the root-level spec.md is deleted
- **THEN** `openspec/changes/archive/2026-03-05-phase-1-canvas-player/specs/phase-1/spec.md` exists and is unchanged

### Requirement: PLAYTESTING_GUIDE_PHASE_6.md relocated to Phase 6 archive
`PLAYTESTING_GUIDE_PHASE_6.md` SHALL be moved from project root to `openspec/changes/archive/2026-03-05-phase-6-polish-juice/PLAYTESTING_GUIDE.md` (renamed without the `_PHASE_6` suffix).

#### Scenario: File no longer at root
- **WHEN** the relocation is complete
- **THEN** no file named `PLAYTESTING_GUIDE_PHASE_6.md` exists at project root
- **THEN** `openspec/changes/archive/2026-03-05-phase-6-polish-juice/PLAYTESTING_GUIDE.md` exists with identical content

#### Scenario: No broken references
- **WHEN** any markdown file previously referenced `PLAYTESTING_GUIDE_PHASE_6.md`
- **THEN** that reference is updated to the new path

### Requirement: Root directory contains only project-wide documentation
After all cleanup tasks, the project root SHALL contain exactly these `.md` files: README.md, GAME_DESIGN.md, DECISIONS.md, TECHNOLOGY_DECISION.md, GLOSSARY.md, TECHNICAL_GLOSSARY.md, INITIAL_REQUEST.md, copilot-instructions.md. No phase-specific or obsolete documentation SHALL remain at root.

#### Scenario: Root file inventory after cleanup
- **WHEN** all Group A tasks are complete
- **THEN** root `.md` files match the expected list (8 files, no extras)
