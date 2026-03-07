# Pang Game - Glossary

> For **technical and developer terms**, see [TECHNICAL_GLOSSARY.md](TECHNICAL_GLOSSARY.md).

## Game Terms (Player-Focused)

### Player
The character you control in the game. Moves left and right on the ground. Game ends if the player touches the ball.

### Ball
A spherical hazard that falls from the top and bounces around the field. Touching it ends the game. The ball bounces off walls and the ground, but not the ceiling.

### Field
The play area where the game happens. Rectangular space bounded by walls on all sides.

### Ground
The bottom boundary where the player stands. The ball bounces off the ground and moves back up.

### Walls
The left and right boundaries of the field. The ball bounces off walls and changes direction.

### Ceiling
The top boundary. The ball never actually touches it—gravity stops it before reaching the top.

### Gravity
An invisible force that pulls the ball downward. Makes the ball fall continuously.

### Bounce
When the ball hits a wall or the ground, it bounces back in the opposite direction. Like a rubber ball bouncing.

### Hazard
Anything in the game that ends your progress. In Phase 2, the ball is the hazard. In other phases, there will be more hazards (ropes, obstacles, etc.).

### Game Over
The state when the player loses because they touched a hazard. Game stops updating but you can see the final position. Press any key 3 times within 2 seconds to restart the game from the beginning.

### Collision
When two things touch. If the player touches the ball, that's a collision that causes game over.

### Rope (Phase 3+)
A weapon the player shoots upward to destroy balls. The rope is anchored at ground level and starts with an initial length equal to the player's height (as if shooting from the player's head but tied to the ground). The rope extends upward at constant speed until it reaches the ceiling. When the rope touches a ball, both rope and ball disappear immediately.

### Ball Color Gradient (Phase 6)
Balls display different shades of red based on their size level. Smaller balls are light pink (less threatening) while larger balls are dark crimson (more dangerous). This helps players instantly assess threat levels.

### Camera Shake (Phase 6)
A visual effect where the screen shakes briefly when the player dies. Makes the game over moment feel more impactful and dramatic.

### Particle (Phase 6)
Small visual elements that appear for a short time and then disappear. Used for effects like ball pops (burst of colored particles) and confetti (falling celebration particles). Particles are purely visual and don't affect gameplay.

### Power-Up Duplicate Prevention
A system in the power-up manager that prevents spawning duplicate power-up types by re-rolling for different available types when a duplicate would be spawned. Maximum 3 attempts are made to find a different power-up type before giving up.

### Pop Effect / Ball Pop (Phase 6)
When a ball is destroyed by a rope, it creates a burst of small particles that fly outward in all directions and quickly fade away. The particles match the ball's color.

### Score Popup
Visual feedback element that displays points gained from gameplay actions. Features dynamic text size and duration based on score value (larger scores display longer), clean text display without plus symbols, and automatic cleanup on level transitions.

### Fireworks (Phase 6)
Explosive particle effects that burst across the screen during level completion celebrations. Creates a festive, celebratory atmosphere with bright colors and realistic explosion patterns.

### Juice (Phase 6)
Game developer term for visual polish and satisfying feedback effects. Includes particle effects, camera shake, color gradients, and other enhancements that make the game feel more alive and responsive.

### Power-Up (Phase 7)
A collectible item that drops from a destroyed ball, falls with gravity, and grants the player a temporary ability enhancement when collected. Multiple power-ups of **different types** can be on the field and active simultaneously — timed effects stack independently with their own timers, and rope effects replace each other. The same type cannot reappear while already on the field or active. **All power-ups and effects are removed when a level ends; the player starts each new level in a standard state with no active effects.** Power-ups auto-despawn after 10 seconds if not collected, flickering 5 times in the last 1.5 seconds as a visual warning before disappearing. Power-ups bob gently while falling but rest still once they land on the ground.

### Power-Up Types (Phase 7)
Six distinct power-up types, each unlocked at a specific level:
- **Multi-Rope**: Shoot up to 3 ropes simultaneously (unlocked at level 3, common) — permanent until replaced
- **Speed Boost**: 50% increased movement speed (unlocked at level 5, common)
- **Shield**: Single-use invincibility — absorbs one ball hit, then the player flashes 3 times as a grace period before becoming mortal again. Consumed on impact even if the 5-second timer has not expired (unlocked at level 7, uncommon)
- **Anchor Rope**: Every rope fired stays attached to the ceiling until a ball hits it (unlocked at level 9, rare) — permanent until replaced by another rope type or the level ends
- **Slow Time**: All balls move at 25% speed (unlocked at level 11, rare)
- **Freeze**: All balls stop completely for 3 seconds (unlocked at level 13, ultra-rare)

### Power-Up Duration (Phase 7)
Timed effect durations: Speed Boost lasts 5 seconds; Shield has a 5-second window but is consumed on the first ball hit (whichever comes first); Slow Time lasts 10 seconds; Freeze lasts 3 seconds. Rope effects (Multi-Rope, Anchor Rope) have no timer — they are permanent until replaced by another rope type or the level ends. During the last 1.5 seconds of a timed effect, the HUD icon and timer bar flicker to warn the player. Uncollected power-ups on the ground flicker 5 times before despawning.

### Effect Stacking (Phase 7)
Timed effects (Speed Boost, Shield, Slow Time, Freeze) stack freely — all can be active at once, each with its own independent timer. Collecting the same type refreshes its timer. Rope effects (Multi-Rope, Anchor Rope) are mutually exclusive — only one rope mode can be active at a time; collecting a new rope type replaces the previous one and removes its entity-level modifications immediately.

### Rarity (Phase 7)
Power-up spawn frequency classification that controls how often each type appears. Tiers: Common (30–40%), Uncommon (10–15%), Rare (0.9–4%), Ultra-Rare (0.1%). Higher rarity power-ups are more powerful. The spawn chance itself scales with level (15% at levels 1–2, up to 30% at level 9+).

### Level-Based Unlock (Phase 7)
Power-up types become available progressively as the player advances through levels. Multi-Rope unlocks first at level 3; Freeze unlocks last at level 13. This gives players new tools as difficulty increases and creates a sense of discovery.

### Spawn Chance (Phase 7)
The probability that a destroyed ball drops a power-up. Scales with level: 15% at levels 1–2, 20% at levels 3–5, 25% at levels 6–8, and 30% at level 9+. When a power-up does spawn, the specific type is chosen by weighted rarity from the unlocked types.

### Expiration Warning (Phase 7)
Two distinct visual warnings: (1) For active effects, the HUD icon and timer bar flash 3 times during the last 1.5 seconds, with the timer bar turning red and pulsing. (2) For uncollected power-ups on the field, the power-up entity itself blinks 5 times (alternating visible/invisible) during the last 1.5 seconds before auto-despawn.

### Message Skip / Countdown Skip (Phase 6)
Player ability to advance through countdown sequences (welcome intro, level ready, level complete celebration) by pressing any key. Each press advances exactly one message and resets the timer, allowing players to skip delays without waiting. Skips are **one-way only** — you cannot go back to previous messages. Rapid successive presses skip multiple messages in sequence.

---

## Future Game Terms (Planned for Later Phases)

### Splitting / Ball Splits (Phase 4)
When a ball breaks into smaller balls. Two medium balls split into four smaller balls, and so on.

### Lives — Planned (not yet scheduled)
How many times you can touch a hazard before the game is completely lost. Each touch costs one life.

### Score — See scoring-system change (openspec/changes/scoring-system/)
Points you earn for destroying hazards and winning levels. Higher scores are better.

### Sound Effects — Planned (not yet scheduled)
Audio for game events: bounces, rope firing, ball splitting, game over, winning.

---

## Reference

For **technical and developer terms**, see [TECHNICAL_GLOSSARY.md](TECHNICAL_GLOSSARY.md).
