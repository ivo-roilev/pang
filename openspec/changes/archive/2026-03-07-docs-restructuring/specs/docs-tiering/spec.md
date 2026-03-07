## ADDED Requirements

### Requirement: ABOUT.md provides a player-facing game pitch
A file named `ABOUT.md` SHALL exist at project root containing a 10-15 line game pitch written in player voice. It SHALL mention core mechanics (shooting ropes, splitting balls), power-ups (by name), progressive levels, and the lose condition. It SHALL NOT contain technical terms, phase numbers, pixel values, or developer jargon.

#### Scenario: Game pitch is player-readable
- **WHEN** a non-technical person reads ABOUT.md
- **THEN** they understand what the game is about without seeing any code or config references

#### Scenario: Content is concise
- **WHEN** ABOUT.md is measured
- **THEN** it contains between 10 and 20 lines (excluding blank lines)

### Requirement: PLAYER_GUIDE.md provides a narrative player manual
A file named `PLAYER_GUIDE.md` SHALL exist at project root, structured as a gameplay-flow narrative with these sections in order:
1. Controls (keyboard mappings)
2. Objective (destroy all balls)
3. The Ball (physics behavior, danger)
4. The Rope (shooting mechanics, one-at-a-time rule)
5. Ball Splitting (splitting chain, smallest balls disappear)
6. Levels (progression, countdown system)
7. Power-Ups (full table: type, effect, unlock level, duration)
8. Visual Cues (ball colors, particles, camera shake)
9. Game Over & Restart (3-key restart within 2 seconds)

All content SHALL be sourced from existing `GLOSSARY.md` entries. No new game mechanics SHALL be invented.

#### Scenario: All sections present
- **WHEN** PLAYER_GUIDE.md is read
- **THEN** all 9 sections listed above exist with substantive content

#### Scenario: Power-up table is complete
- **WHEN** the Power-Ups section is read
- **THEN** all 6 power-up types are listed with their effect, unlock level, and duration

### Requirement: GLOSSARY.md trimmed to quick-reference appendix
After PLAYER_GUIDE.md is created, GLOSSARY.md SHALL be trimmed to contain short definitions only (1-2 sentences per term). Detailed explanations SHALL be replaced with links to the corresponding PLAYER_GUIDE.md section. The glossary SHALL retain its alphabetical structure.

#### Scenario: Definitions are concise
- **WHEN** any glossary entry is read
- **THEN** it is at most 2 sentences long, with a "See PLAYER_GUIDE.md" link for details

#### Scenario: No content lost
- **WHEN** GLOSSARY.md is trimmed
- **THEN** every term that existed before still has an entry (none removed, only shortened)

### Requirement: README.md has a reading guide and audience-split structure
README.md SHALL begin with a reading guide table routing audiences:

| Audience | Start Here |
|----------|-----------|
| Players | PLAYER_GUIDE.md |
| Reviewers / Managers | This file (README.md) + GAME_DESIGN.md |
| Developers | DECISIONS.md + openspec/ |

The file SHALL be structured with a clear visual divider (`---`) between the top half (project overview, status, features — for managers) and the bottom half (installation, running, project structure, configuration — for developers).

#### Scenario: Reading guide present
- **WHEN** README.md is opened
- **THEN** the first content section is the reading guide table with all 3 audience rows

#### Scenario: Two-half structure
- **WHEN** README.md is scanned
- **THEN** a horizontal rule (`---`) separates manager-friendly content from developer-friendly content

### Requirement: GAME_DESIGN.md trimmed of implementation details
GAME_DESIGN.md SHALL NOT contain specific pixel values (e.g., "5px radius"), config key names (e.g., "CONFIG['BALL_COLORS']"), or internal architecture references. These SHALL be replaced with plain-English descriptions or "See openspec/specs/ for implementation details" references.

#### Scenario: No pixel values in design doc
- **WHEN** a grep for `px` is run on GAME_DESIGN.md
- **THEN** zero matches are returned (approximate sizes like "small/medium/large" are acceptable)

#### Scenario: No config key references
- **WHEN** a grep for `CONFIG\[` is run on GAME_DESIGN.md
- **THEN** zero matches are returned

### Requirement: Final document tree matches target structure
After all tiering tasks, the root-level documentation SHALL match this structure:

```
pang/
├── README.md              T2.a  Project overview + T3 dev setup (split)
├── ABOUT.md               T1.a  Game pitch (NEW)
├── PLAYER_GUIDE.md        T1.b  Player manual (NEW)
├── GLOSSARY.md            T1.b  Quick-reference appendix (trimmed)
├── GAME_DESIGN.md         T2.b  Design vision (trimmed)
├── DECISIONS.md           T3.a  Decision log
├── TECHNOLOGY_DECISION.md T3.a  Tech stack analysis
├── TECHNICAL_GLOSSARY.md  T3.b  Developer term reference
├── INITIAL_REQUEST.md     T3.e  Project charter
└── copilot-instructions.md T3.b AI agent config
```

#### Scenario: All target files exist
- **WHEN** root directory is listed
- **THEN** ABOUT.md and PLAYER_GUIDE.md exist alongside the existing 8 files (10 total)
