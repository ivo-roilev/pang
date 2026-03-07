## Context

The Pang project completed 7 development phases plus a partially-implemented scoring system. Over that time, documentation grew organically — each phase added its own proposal, design, specs, and tasks, while root-level files were updated incrementally. The result is 10 root-level markdown files, 12 standalone specs, 7 archived phase changes, and 1 in-progress change. An audit identified stale content, conflicting information, duplicated material across 3-4 files per topic, and missing player-facing documentation.

This change is documentation-only (no code, no tests). Work is split into 3 sequential groups: **Group A** (cleanup — remove/relocate files), **Group B** (audit — fix discrepancies and deduplicate), **Group C** (tiering — create new audience-targeted files and restructure existing ones).

**Current root files:** README.md, GAME_DESIGN.md, DECISIONS.md, TECHNOLOGY_DECISION.md, GLOSSARY.md, TECHNICAL_GLOSSARY.md, INITIAL_REQUEST.md, CONTRADICTION_ANALYSIS.md, PLAYTESTING_GUIDE_PHASE_6.md, copilot-instructions.md

**Target root files after restructuring:** README.md, ABOUT.md (new), PLAYER_GUIDE.md (new), GAME_DESIGN.md, DECISIONS.md, TECHNOLOGY_DECISION.md, GLOSSARY.md, TECHNICAL_GLOSSARY.md, INITIAL_REQUEST.md, copilot-instructions.md

## Goals / Non-Goals

**Goals:**
- Remove 3 files and relocate 1 to reduce root-level clutter
- Fix all 15 identified discrepancies (stale references, conflicting data, wrong file extensions)
- Eliminate 7 duplication areas by establishing "source of truth" per topic with references instead of repetition
- Fill all "TBD" purpose fields in standalone specs
- Create audience-tiered documentation: T1 (users/players), T2 (managers/reviewers), T3 (senior developers)
- Add a reading guide routing each audience to the right starting point
- Ensure every root-level doc has explicit cross-references to its related detail docs

**Non-Goals:**
- Modify source code or tests
- Edit archived OpenSpec files (proposal.md, design.md, tasks.md in archive/ are immutable history)
- Create online/web documentation or a documentation site
- Restructure the openspec/ folder hierarchy beyond the specific changes listed
- Add new game features or specs for unimplemented functionality
- Resolve the scoring-system in-progress tasks (separate work)

## Decisions

### 1. Three Sequential Execution Groups (A → B → C)

**Decision:** Execute cleanup first, then audit fixes, then tiering.

**Why:** Group A simplifies the file set (removes 3 files, relocates 1) — doing audit fixes and tiering on a smaller, cleaner file set avoids wasted effort editing files that will be deleted. Group B fixes content accuracy — tiering should operate on correct content. Group C restructures content for audiences — this is the final layer.

**Alternative considered:** All in parallel → Rejected because editing a file that another task deletes wastes effort and creates merge conflicts.

### 2. CONTRADICTION_ANALYSIS.md Folded Into DECISIONS.md

**Decision:** Move findings into DECISIONS.md change log and delete the standalone file.

**Why:** All 3 findings are decision records (what was wrong, what was corrected, why). DECISIONS.md already has a change log section that captures exactly this kind of information. A standalone "contradictions" file creates a confusing parallel track for recording corrections.

**Alternative considered:** Keep CONTRADICTION_ANALYSIS.md and expand it → Rejected because it would need continuous maintenance as a separate audit trail, duplicating the change log's purpose.

### 3. multi-tier-balls/spec.md Removed, Scoring Content Relocated

**Decision:** Delete the spec and move its unique scoring-complexity content to `scoring-system/specs/scoring/spec.md`.

**Why:** The spec restates Ball Splitting + Ball Size Hierarchy content. Its only unique value is the "hits-to-eliminate" scoring complexity table, which belongs with the scoring system.

**Alternative considered:** Merge into ball-splitting/spec.md → Rejected because the scoring content doesn't belong in a splitting mechanics spec.

### 4. ABOUT.md as Separate File (Not Inline in README)

**Decision:** Create a standalone `ABOUT.md` for the game pitch rather than inlining it at the top of README.md.

**Why:** README.md serves T2 audience (project overview for managers/reviewers). The game pitch serves T1 audience (players). Mixing them dilutes both. A separate file can be reused (e.g., game store listing, website, social media) without pulling in project management content.

**Alternative considered:** Inline as README.md first section → Rejected because README then serves two audiences with no clean separation point.

### 5. PLAYER_GUIDE.md Created Alongside Trimmed GLOSSARY.md

**Decision:** Create a new narrative manual (`PLAYER_GUIDE.md`) and trim `GLOSSARY.md` to a quick-reference appendix that links to it.

**Why:** GLOSSARY.md has all the right content but in alphabetical reference format. A manual needs narrative flow (Controls → Objective → Mechanics → Power-ups). Restructuring the glossary in-place would destroy its value as a quick-reference lookup. Both formats serve different user needs.

**Alternative considered:** Transform GLOSSARY.md directly into a manual → Rejected because alphabetical quick-reference is still useful; losing it means players can't quickly look up "what does Shield do?" without reading the full manual.

### 6. README.md Split Into Two Halves (T2 Top / T3 Bottom)

**Decision:** Restructure README.md with a clear visual divider: managers stop at the top half, developers continue to the bottom.

**Why:** README is the project entry point — both audiences will read it. Rather than splitting into two files (which fragments the entry point), a single file with a clear demarcation serves both. The reading guide table at the very top routes each audience immediately.

**Alternative considered:** Separate `README.md` (managers) and `DEVELOPER.md` (devs) → Rejected because splitting the entry point means developers would need a redirect, and convention expects README to be comprehensive.

### 7. Archive Treated as Immutable History

**Decision:** Never edit archived proposal.md, design.md, or tasks.md files. Only add a new `archive/README.md` explaining the archive structure.

**Why:** Archives represent the actual decision-making and planning process at each phase. Editing them retroactively destroys the historical record. Corrections belong in current docs, not rewritten history.

### 8. Source-of-Truth Hierarchy for Deduplication

**Decision:** Establish clear ownership per topic to resolve all 7 duplication areas:

| Topic | Source of Truth | Others Reference It |
|-------|----------------|-------------------|
| Phase descriptions | GAME_DESIGN.md | README, copilot-instructions, proposals (archive) |
| Project rules | INITIAL_REQUEST.md | copilot-instructions |
| Technology choice | TECHNOLOGY_DECISION.md | DECISIONS, README, copilot-instructions |
| Power-up mechanics | GAME_DESIGN.md | GLOSSARY (terms), Phase 7 design/spec (implementation) |
| Game terms | GLOSSARY.md | TECHNICAL_GLOSSARY.md (developer depth) |
| Feature specs | openspec/specs/ | Archive copies are point-in-time snapshots |
| Decision records | DECISIONS.md | Contradiction analysis folded in |

**Why:** "One source of truth" eliminates contradictions — when content is repeated, it drifts. References can't drift because they don't contain the repeated content.

## Risks / Trade-offs

**[Broken cross-references]** → After restructuring, some internal links between docs may break. **Mitigation:** Final verification step (Task Group C, last task) greps for all internal markdown links and validates targets exist.

**[Content loss during removal]** → Deleting files risks losing unique content. **Mitigation:** Each removal task explicitly identifies unique content and where it moves before deletion. Acceptance criteria require no content loss.

**[Archive inconsistency]** → Archive specs/ folders contain point-in-time snapshots that may not match canonical openspec/specs/ after edits. **Mitigation:** Archive README.md explicitly documents this relationship. Archives are never edited.

**[Audience assumptions]** → The three-tier model (User/Manager/Developer) may not match actual reader needs. **Mitigation:** The reading guide table in README.md is a 5-line addition that's trivially updated if audience routing needs adjustment.

**[GLOSSARY.md becomes too thin]** → After extracting content to PLAYER_GUIDE.md, the glossary might feel sparse. **Mitigation:** GLOSSARY.md retains all definitions in short form and gains value as a quick-lookup appendix. It's explicitly linked from PLAYER_GUIDE.md.
