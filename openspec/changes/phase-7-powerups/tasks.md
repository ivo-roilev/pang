## Phase 7: Power-Ups — Strategic Enhancement System

### 1. Power-Up Entity System

- [ ] 1.1 Create `src/entities/power_up.py` — Power-up entity with position, type, movement, lifetime, and collection detection
- [ ] 1.2 Add power-up gravity and movement physics — falling motion with boundary collision
- [ ] 1.3 Implement power-up despawn after 10 seconds if not collected
- [ ] 1.4 Add power-up visual rendering — distinct shapes and colors per type

### 2. Power-Up Manager

- [ ] 2.1 Create `src/entities/power_up_manager.py` — manages active power-ups, spawning, and collection
- [ ] 2.2 Implement level-based power-up availability system — unlock types at specific levels
- [ ] 2.3 Add spawn chance calculation with level scaling — 15-30% based on level progression
- [ ] 2.4 Implement power-up spawning from ball destruction positions
- [ ] 2.5 Add power-up collection detection and activation

### 3. Power-Up Effects System

- [ ] 3.1 Create `src/entities/power_up_effects.py` — handles temporary ability modifications
- [ ] 3.2 Implement multi-rope effect — 2-3 simultaneous ropes with visual indicators
- [ ] 3.3 Implement speed boost effect — 50% movement speed increase with motion trail
- [ ] 3.4 Implement shield effect — temporary invincibility with visual bubble/aura
- [ ] 3.5 Implement piercing rope effect — passes through multiple balls without disappearing
- [ ] 3.6 Implement anchor rope effect — ceiling attachment until ball collision
- [ ] 3.7 Implement slow time effect — 25% ball speed with visual slow-motion
- [ ] 3.8 Implement freeze effect — complete ball stop with ice crystal visuals

### 4. Player Integration

- [ ] 4.1 Modify `src/entities/player.py` — add power-up state management and effect application
- [ ] 4.2 Implement power-up collision detection — collect power-ups on contact
- [ ] 4.3 Add power-up effect methods — apply/remove temporary ability modifications
- [ ] 4.4 Add visual feedback for active power-ups — player appearance changes

### 5. Rope System Enhancement

- [ ] 5.1 Modify `src/entities/rope.py` — support multiple simultaneous ropes
- [ ] 5.2 Implement piercing rope logic — collision detection for multiple balls
- [ ] 5.3 Implement anchor rope logic — ceiling attachment and persistence
- [ ] 5.4 Add visual rope variations — different colors/effects for special rope types

### 6. Ball System Enhancement

- [ ] 6.1 Modify `src/entities/ball.py` — support slow time and freeze effects
- [ ] 6.2 Implement speed modification — apply slow time multiplier to ball movement
- [ ] 6.3 Add freeze state — complete stop with visual ice effect
- [ ] 6.4 Add visual effect rendering — slow-motion and ice crystal overlays

### 7. UI System

- [ ] 7.1 Create `src/rendering/ui_renderer.py` — UI overlay system for power-up indicators
- [ ] 7.2 Implement active power-up icon display — top-right corner indicator
- [ ] 7.3 Add duration timer bar — horizontal bar showing remaining time
- [ ] 7.4 Implement expiration warning system — 3x flicker in last 1.5 seconds
- [ ] 7.5 Add collection visual feedback — particle burst on power-up pickup

### 8. Configuration System

- [ ] 8.1 Add power-up config to `src/config.py` — spawn rates, durations, unlock levels
- [ ] 8.2 Configure power-up rarity percentages — common, uncommon, rare, ultra-rare distribution
- [ ] 8.3 Add visual configuration — colors, shapes, effects per power-up type
- [ ] 8.4 Configure level-based unlock system — minimum levels for each power-up type

### 9. Game Integration

- [ ] 9.1 Modify `src/game.py` — integrate power-up manager into game loop
- [ ] 9.2 Add power-up update calls — update spawning, collection, and effects each frame
- [ ] 9.3 Integrate power-up rendering — render power-ups before/after game entities
- [ ] 9.4 Add power-up UI rendering — render active indicators and duration bars
- [ ] 9.5 Wire power-up spawning to ball destruction — trigger on rope-ball collision

### 10. Testing & Polish

- [ ] 10.1 Add unit tests for Power-Up entity — spawning, movement, collection, despawn
- [ ] 10.2 Add unit tests for Power-Up Manager — spawn rates, level unlocks, effect management
- [ ] 10.3 Add unit tests for Power-Up Effects — each effect applies and removes correctly
- [ ] 10.4 Add unit tests for Player integration — power-up collection and effect application
- [ ] 10.5 Manual playtest — verify power-up balance, visual clarity, strategic depth
- [ ] 10.6 Update GLOSSARY.md and TECHNICAL_GLOSSARY.md with power-up terms
