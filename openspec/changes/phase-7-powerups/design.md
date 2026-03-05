## Context

Phase 6 completed visual polish (particles, camera shake, ball color gradients). The game has a solid core loop: player moves, shoots rope, balls bounce and split, levels progress with countdown transitions. However, gameplay depth is limited to one rope and basic avoidance.

The existing architecture uses an entity-based OOP pattern with clear separation: `entities/` for game objects, `physics/` for collision detection, `rendering/` for display, `input/` for controls. Configuration lives in `src/config.py`. The game loop in `src/game.py` orchestrates update and render calls across all systems.

Phase 7 adds a power-up system that enhances player abilities temporarily when collectible items are picked up. This builds on the existing entity, collision, and rendering infrastructure without changing the core architecture.

## Goals / Non-Goals

**Goals:**
- Add seven distinct power-up types that create strategic depth and reward skilled play
- Implement progressive unlock system so players discover new abilities as levels increase
- Create clear visual communication for power-up state (active effect, duration, expiration warning)
- Maintain the existing single-responsibility file structure (new files per concern)
- Keep all power-up parameters configurable via `src/config.py`

**Non-Goals:**
- Scoring system or HUD beyond power-up indicators (deferred to future phase)
- Lives system or persistence (deferred)
- Sound effects (deferred)
- Power-up stacking or combining multiple effects simultaneously
- Permanent upgrades or progression between game sessions

**Design Philosophy — Enhancement, Not Replacement:**
Power-ups improve abilities without changing core mechanics. The temporary nature and one-at-a-time limitation ensures players think strategically about when to use abilities. The progressive unlock system provides a sense of advancement and discovery. Power-ups should create tactical decisions and exciting moments without fundamentally changing the Pang formula.

## Decisions

### 1. Power-Up Entity as Falling Collectible

**Decision:** Power-ups are entity objects that spawn at a destroyed ball's position, fall with gravity, and are collected via player collision. They auto-despawn after 10 seconds.

**Why:** This creates a physical presence in the game world that players must actively pursue, adding a risk/reward element — do you move toward the power-up or stay safe?

**Alternatives considered:**
- **Instant activation on ball destroy:** Too passive, removes player agency and risk/reward decisions.
- **Sticky power-ups that stay in place:** Removes urgency. Falling items feel natural given the game's gravity-based physics.

### 2. One Active Power-Up at a Time (Non-Stacking)

**Decision:** Only one power-up effect can be active simultaneously. Collecting a new power-up replaces the current one immediately.

**Why:** Stacking multiple effects creates exponential complexity in balancing and testing. A single-effect model is simpler to implement, easier to balance, and creates strategic choice (do you keep your current effect or grab a new one?).

**Alternatives considered:**
- **Effect stacking (multiple simultaneous):** Exponential balance complexity — 7 effects means 127 possible combinations. Rejected for scope and balance reasons.
- **Queue system (effects apply in order):** Added complexity with limited gameplay benefit. Players can't meaningfully plan a queue during fast gameplay.

### 3. Effect System as Separate Module

**Decision:** Create `src/entities/power_up_effects.py` as a dedicated module that applies/removes temporary modifications to player, rope, and ball systems. Effects modify entity attributes directly and restore them on expiration.

**Why:** Separating effect logic from entity logic keeps files focused on one concern. The effects module acts as a coordinator — it knows about players, ropes, and balls, but those entities don't need to know about each other's power-up states.

**Alternatives considered:**
- **Effects inline in Player class:** Would bloat player.py and couple power-up logic to player entity.
- **Observer/event pattern:** Over-engineered for 7 effects. Direct method calls are clearer for a junior developer audience.

### 4. Power-Up Manager Orchestration

**Decision:** Create `src/entities/power_up_manager.py` that owns the lifecycle: spawn decisions, active power-up tracking, collection detection, and expiration management. The game loop calls `power_up_manager.update()` each frame.

**Why:** Centralizes all power-up coordination in one place, consistent with how `ball_manager.py` and `level_manager.py` already work in the codebase. The manager pattern is established and familiar.

**Alternatives considered:**
- **Power-up logic in game.py:** Would bloat the main game loop with spawn/collect/expire logic.
- **Distributed across entities:** Each entity handling its own power-up state would scatter related logic.

### 5. Level-Based Unlock Progression

**Decision:** Each power-up type has a minimum level requirement. Only unlocked types can spawn. Levels 1–2 have no power-ups (establish core gameplay first), with the first unlock at level 3.

**Why:** Progressive unlocks give players a sense of discovery and prevent overwhelming new players with too many mechanics at once. Early levels teach core gameplay; power-ups layer on complexity gradually.

**Alternatives considered:**
- **All power-ups available from level 1:** Overwhelming for new players, diminishes sense of progression.
- **Random unlocks:** Less predictable progression, harder to balance level difficulty around available tools.

### 6. Spawn Chance with Level Scaling

**Decision:** When a ball is destroyed, there's a chance (15%–30% depending on level range) to spawn a power-up. The type is selected by weighted random from unlocked types based on rarity percentages.

**Why:** Level scaling ensures power-ups appear more frequently as the game gets harder, compensating for increased difficulty. Rarity tiers create excitement when rare power-ups appear.

**Alternatives considered:**
- **Fixed spawn rate across all levels:** Doesn't scale with difficulty. Later levels have more balls (more spawn chances), which naturally increases total drops — but having a higher per-ball rate reinforces the feeling of reward.
- **Guaranteed drops every N balls:** Too predictable, removes the surprise element.

### 7. Rope System Enhancement via Flags

**Decision:** Enhance the existing rope system with boolean flags (`is_piercing`, `is_anchor`) and a `max_ropes` count on the player. The rope entity gains optional behaviors based on these flags rather than creating subclasses.

**Why:** Flag-based behavior keeps the rope system in a single file and avoids class hierarchy complexity. With only 3 special behaviors (multi, piercing, anchor), flags are simpler than a full type hierarchy.

**Alternatives considered:**
- **Rope subclasses (PiercingRope, AnchorRope):** Over-engineered for 2 additional behaviors. Would require a factory pattern and polymorphic dispatch.
- **Strategy pattern:** Clean but adds abstraction layers unnecessary for this scope.

### 8. Spawn Position with Random Offset

**Decision:** Power-ups spawn at the destroyed ball's position with a slight random offset (±10px horizontally), not at the exact center.

**Why:** A small offset prevents power-ups from always appearing at the exact same spot as the particle burst, making the drop feel more natural and less mechanical.

**Alternatives considered:**
- **Exact ball center:** Visually overlaps with the pop particle burst, making the power-up less visible at the moment of spawn.
- **Large random spread:** Could spawn power-ups in confusing locations far from the action.

### 9. Bobbing Animation for Falling Power-Ups

**Decision:** Power-ups have a gentle floating/bobbing motion (sinusoidal vertical oscillation) while falling, in addition to gravity.

**Why:** A subtle bob makes power-ups visually distinct from other game elements (balls, particles) and signals "this is interactive / collectible" at a glance. Static falling items could be mistaken for debris.

**Alternatives considered:**
- **Static fall only:** Less visually engaging, harder to distinguish from particle effects.
- **Rotation animation:** More complex to implement for geometric shapes; bobbing achieves the same "alive" feeling with simpler math.

### 10. Explicit Render Order

**Decision:** Power-ups render in a specific layer order: field → power-ups → player → ropes → particles → UI overlay → text overlays.

**Why:** Power-ups must be visible behind the player (so the player doesn't obscure them) but in front of the field background. UI elements render last so they're never occluded. This matches the existing render pipeline.

### 11. UI Renderer as Dedicated Module

**Decision:** Create `src/rendering/ui_renderer.py` for power-up UI overlay (active icon, duration bar, warning effects). Separate from `pygame_renderer.py` which handles game world rendering.

**Why:** UI rendering has different concerns (screen-space positioning, HUD elements) compared to world rendering (entities, particles). Separation keeps both files focused.

**Alternatives considered:**
- **Add UI methods to pygame_renderer.py:** Would mix HUD and world rendering concerns.
- **UI as part of power_up_manager:** Mixes game logic with rendering.

## Risks / Trade-offs

**[Balance complexity]** Seven power-up types with different rarities and effects require extensive playtesting. → Mitigation: All parameters configurable in config.py, start with conservative spawn rates, adjust through playtesting.

**[Rope system complexity increase]** Multi-rope, piercing, and anchor behaviors add significant complexity to the existing rope system. → Mitigation: Flag-based approach keeps changes contained. Each behavior is independently testable.

**[Effect timing edge cases]** Power-up expiration during active rope flight or mid-collision could cause inconsistent states. → Mitigation: Effects module handles clean removal with guard checks. Ropes in flight complete their current trajectory even if effect expires.

**[Visual clutter]** Multiple falling power-ups plus active effect visuals could overwhelm the screen. → Mitigation: Power-ups are small (20×20px), limited spawn rate, and auto-despawn keeps the field clean.

**[Performance impact]** Additional entities and per-frame effect checks add processing overhead. → Mitigation: Power-up count is inherently limited (spawn rate × ball destruction rate). Effect checks are simple boolean flags, not complex calculations. Consider entity pooling for power-up objects to reduce allocation overhead if profiling shows GC pressure.
