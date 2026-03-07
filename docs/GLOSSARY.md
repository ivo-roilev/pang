# Pang Game — Glossary

> For **technical and developer terms**, see [TECHNICAL_GLOSSARY.md](TECHNICAL_GLOSSARY.md).
> For full player-facing explanations, see [PLAYER_GUIDE.md](PLAYER_GUIDE.md).

## Game Terms (Player-Focused)

### Ball
A spherical hazard that bounces around the field under gravity. Touching one ends the game. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Ball Color Gradient
Balls are shaded by size: light pink (small) to dark crimson (large), letting players assess threat levels at a glance. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Bounce
When the ball reverses direction after hitting a wall or the floor. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Camera Shake
A brief screen-jolt effect that plays when the player is killed by a ball. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Ceiling
The top boundary of the field. Balls and ropes disappear when they reach it; the player cannot pass it. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Collision
When two objects touch. A player-ball collision causes game over. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Effect Stacking
Timed power-up effects (Speed Boost, Shield, Slow Time, Freeze) can all be active at once with independent timers. Rope effects are mutually exclusive — one replaces the other. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Expiration Warning
A flickering visual on HUD icons and on-field power-ups during the last 1.5 seconds before they expire. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Field
The rectangular play area bounded by walls, ceiling, and ground. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Fireworks
Celebratory particle bursts displayed during level completion. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Game Over
The state when the player touches a ball and loses. The game over screen shows the final score and either "NEW HIGH SCORE!" (if the overall best was beaten) or the previous best ("Best: N"). Press any key three times within 2 seconds to restart. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Gravity
The downward force applied continuously to balls, causing them to accelerate toward the ground. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Ground
The bottom boundary where the player stands and balls bounce. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Hazard
Anything that ends the player's run on contact — primarily the balls. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Juice
Visual polish and satisfying feedback effects (particles, camera shake, color gradients) that make the game feel responsive and alive. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Level-Based Unlock
Power-up types become available progressively as the player's level increases. Unlock order: Bonus Score (level 3), Anchor Rope (level 5), Slow Time (level 7), Multi-Rope (level 9), Speed Boost (level 11), Freeze (level 13), Shield (level 15). See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Message Skip / Countdown Skip
Pressing any key during a countdown sequence advances it to the next message instantly. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Particle
Small, short-lived visual elements used for ball-pop bursts and celebration confetti. Purely cosmetic — no gameplay effect. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Player
The character you control, moving left and right along the ground. The game ends if any ball touches the player. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Pop Effect / Ball Pop
The burst of colored particles that appears when a ball is destroyed. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Power-Up
A collectible item dropped by a destroyed ball that grants a temporary ability. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for the full power-up table and rules.

### Power-Up Duplicate Prevention
The system that prevents the same power-up type from dropping while it is already on the field or active. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Power-Up Duration
Timed durations: Speed Boost 5s, Shield up to 5s (consumed on first hit), Slow Time 10s, Freeze 3s. Rope effects are permanent until replaced. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Power-Up Types
Seven types unlock progressively: Bonus Score, Anchor Rope, Slow Time, Multi-Rope, Speed Boost, Freeze, Shield. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for the full table.

### Rarity
Previously used to weight power-up spawn selection. **Removed in the power-up-drop-rework change** — each power-up type now has its own independent spawn probability (`spawn_weight`) and the rarity tier concept no longer applies. See `spawn_weight` in [TECHNICAL_GLOSSARY.md](TECHNICAL_GLOSSARY.md).

### Rope
The weapon fired upward by the player to destroy and split balls. Only one rope can be active at a time by default. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Score
Points earned for destroying balls, collecting power-ups, and completing levels. Simple scoring without combo multipliers. The current score is shown as a plain number in the top-right corner during play. High scores are tracked per level and overall; the overall high score is shown on the game over screen. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Score Popup
Visual feedback showing points earned, with size and duration scaled to the score value. White for balls, gold for power-ups, special gold for bonus scores. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Bonus Score Power-Up
Special gold-colored (star-shaped) power-up that awards 1000 points instantly upon collection — equivalent to a full level-clear bonus. Unlocks at level 3. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Statistics Screen
Detailed gameplay metrics display (toggle with TAB key) showing games played, balls destroyed, accuracy, and other performance data. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Spawn Chance
The per-type probability that a destroyed splitting ball drops a specific power-up. Each unlocked type rolls independently using its own `spawn_weight` (absolute probability, 0.0–1.0). No drops occur on levels 1–2; as more types unlock each subsequent odd level, drop density increases naturally. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Walls
The left and right boundaries. Balls bounce off walls and reverse horizontal direction. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

---

## Future Game Terms (Planned for Later Phases)

### Lives — Planned (not yet scheduled)
How many times you can touch a hazard before the game is completely over.

### Sound Effects — Planned (not yet scheduled)
Audio feedback for game events: bounces, rope firing, ball splitting, level complete.

---

## Reference

For **technical and developer terms**, see [TECHNICAL_GLOSSARY.md](TECHNICAL_GLOSSARY.md).

