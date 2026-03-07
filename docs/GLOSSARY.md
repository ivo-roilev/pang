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
The state when the player touches a ball and loses. Press any key three times within 2 seconds to restart. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Gravity
The downward force applied continuously to balls, causing them to accelerate toward the ground. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Ground
The bottom boundary where the player stands and balls bounce. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Hazard
Anything that ends the player's run on contact — primarily the balls. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Juice
Visual polish and satisfying feedback effects (particles, camera shake, color gradients) that make the game feel responsive and alive. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Level-Based Unlock
Power-up types become available progressively as the player's level increases (Multi-Rope at level 3 through Freeze at level 13). See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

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
Six types unlock progressively: Multi-Rope, Speed Boost, Shield, Anchor Rope, Slow Time, Freeze. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for the full table.

### Rarity
Controls how frequently each power-up type appears: Common (30–40%), Uncommon (10–15%), Rare (0.9–4%), Ultra-Rare (0.1%). See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Rope
The weapon fired upward by the player to destroy and split balls. Only one rope can be active at a time by default. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Score
Points earned for destroying balls, collecting power-ups, and completing levels. Simple scoring without combo multipliers. High scores are tracked per level and overall. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Score Popup
Visual feedback showing points earned, with size and duration scaled to the score value. White for balls, gold for power-ups, special gold for bonus scores. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Bonus Score Power-Up
Special gold-colored power-up that awards 500 points instantly upon collection. Unlocks at level 2. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Statistics Screen
Detailed gameplay metrics display (toggle with TAB key) showing games played, balls destroyed, accuracy, and other performance data. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

### Spawn Chance
The probability that a destroyed ball drops a power-up, scaling from 0% on early levels up to 100% on the highest levels. See [PLAYER_GUIDE.md](PLAYER_GUIDE.md) for details.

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

