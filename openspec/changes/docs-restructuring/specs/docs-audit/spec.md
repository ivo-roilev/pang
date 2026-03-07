## ADDED Requirements

### Requirement: DECISIONS.md reflects final implemented phase structure
DECISIONS.md SHALL contain only the final implemented phase structure (Phase 5 = Multi-level & Variants, Phase 6 = Polish & Juice, Phase 7 = Power-Ups). The original planning-era phase list SHALL be removed. The "Phase Structure Evolution" section SHALL be kept as historical record with clear "was → became" framing. The "Optional Phase 7" section SHALL be updated to reflect that power-ups were fully implemented.

#### Scenario: No conflicting phase lists
- **WHEN** a reader scans DECISIONS.md
- **THEN** there is exactly one authoritative phase list matching the implemented game

#### Scenario: Open Questions resolved
- **WHEN** DECISIONS.md is updated
- **THEN** "Open Questions" section marks resolved items (tech stack, power-up rates, difficulty curve) as resolved, and notes that the lives system was descoped

### Requirement: Code examples use Python syntax
All code examples in DECISIONS.md SHALL use `.py` file extensions and Python syntax. All code examples in TECHNOLOGY_DECISION.md SHALL clearly distinguish current Python files from hypothetical porting targets.

#### Scenario: No stale JS extensions in DECISIONS.md
- **WHEN** a grep for `.js` is run on DECISIONS.md
- **THEN** zero matches are returned (excluding archive references)

#### Scenario: Porting examples labeled by language
- **WHEN** TECHNOLOGY_DECISION.md shows a porting example
- **THEN** Python files are labeled "(current)" and JS/Rust files are labeled "(target port)"

### Requirement: copilot-instructions.md reflects current project state
copilot-instructions.md SHALL state Phase 7 complete and scoring-system in-progress. The code structure section SHALL list all current source files (not just Phase 1 files). The player-ball collision detection SHALL be described as "circle-rectangle" (not "AABB").

#### Scenario: Status is current
- **WHEN** copilot-instructions.md is read
- **THEN** status says "Phase 7 Complete" and mentions scoring-system as in-progress

#### Scenario: Collision detection terminology is correct
- **WHEN** copilot-instructions.md references player-ball collision
- **THEN** it uses the term "circle-rectangle collision"

### Requirement: GLOSSARY.md future terms section is accurate
GLOSSARY.md future terms SHALL reference correct phases or mark unimplemented features as "Planned (not yet scheduled)". "Lives" and "Sound Effects" SHALL be marked as not implemented. "Score" SHALL reference the scoring-system change (not Phase 5).

#### Scenario: No wrong phase references
- **WHEN** GLOSSARY.md future terms are read
- **THEN** no term references Phase 5 for features that were not part of Phase 5

### Requirement: README.md documentation section is comprehensive
README.md documentation section SHALL reference all 7 phases, standalone specs, and the scoring-system change — not just Phase 1.

#### Scenario: All phases referenced
- **WHEN** README.md documentation section is read
- **THEN** it provides navigation to specs and archive for all phases 1-7

### Requirement: All standalone spec purpose fields are filled
Every spec.md file in `openspec/specs/` SHALL have a meaningful purpose statement. No "TBD" or placeholder text SHALL remain.

#### Scenario: No TBD purpose fields
- **WHEN** a grep for "TBD" is run across `openspec/specs/`
- **THEN** zero matches are returned

### Requirement: GAME_DESIGN.md spawn chance values are internally consistent
The Core Gameplay section and the Phase 7 section in GAME_DESIGN.md SHALL use the same spawn chance values, matching the implemented configuration in `src/config.py`.

#### Scenario: Consistent spawn chance
- **WHEN** both sections of GAME_DESIGN.md mention spawn chance
- **THEN** the values agree with each other and with config.py

### Requirement: Cross-references between glossaries are explicit
GLOSSARY.md and TECHNICAL_GLOSSARY.md SHALL each contain a clear cross-reference to the other at the top of the file, explaining the different audience and scope. Shared terms (Ball, Player, Field, Hazard, Rope, Collision) SHALL not have conflicting definitions.

#### Scenario: No conflicting definitions
- **WHEN** a term appears in both glossaries
- **THEN** the definitions are complementary (player-focused vs developer-focused), not contradictory

### Requirement: Phase descriptions follow source-of-truth pattern
GAME_DESIGN.md SHALL be the source of truth for phase descriptions. README.md and copilot-instructions.md SHALL summarize with concise bullets and reference GAME_DESIGN.md for detail, not duplicate full descriptions.

#### Scenario: README references GAME_DESIGN
- **WHEN** README.md lists phase features
- **THEN** it includes a reference to GAME_DESIGN.md for the full design rationale

### Requirement: Project rules not duplicated
copilot-instructions.md SHALL reference INITIAL_REQUEST.md for the project rules instead of repeating all 10 rules inline.

#### Scenario: Rules referenced not repeated
- **WHEN** copilot-instructions.md discusses project rules
- **THEN** it links to INITIAL_REQUEST.md as the authoritative source

### Requirement: Archive structure documented
An `openspec/changes/archive/README.md` SHALL exist, explaining that archive folders contain point-in-time snapshots and that `openspec/specs/` is the canonical source for current specifications.

#### Scenario: Archive README exists
- **WHEN** a developer navigates to `openspec/changes/archive/`
- **THEN** a README.md explains the archive structure and canonical spec location
