# Pang Game - Glossary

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
The state when the player loses because they touched a hazard. Game stops updating but you can see the final position.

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

### Pop Effect / Ball Pop (Phase 6)
When a ball is destroyed by a rope, it creates a burst of small particles that fly outward in all directions and quickly fade away. The particles match the ball's color.

### Fireworks (Phase 6)
Explosive particle effects that burst across the screen during level completion celebrations. Creates a festive, celebratory atmosphere with bright colors and realistic explosion patterns.

### Juice (Phase 6)
Game developer term for visual polish and satisfying feedback effects. Includes particle effects, camera shake, color gradients, and other enhancements that make the game feel more alive and responsive.

### Power-Up (Phase 7)
Temporary ability enhancement that drops from destroyed balls and grants strategic advantages when collected. Examples include multi-rope shooting, speed boost, shield, and special rope types. Each power-up lasts 5 seconds with visual warnings before expiration.

### Power-Up Types (Phase 7)
- **Multi-Rope**: Shoot 2-3 ropes simultaneously (unlocked at level 3)
- **Speed Boost**: 50% increased movement speed (unlocked at level 5)
- **Shield**: Temporary invincibility to ball collisions (unlocked at level 7)
- **Piercing Rope**: Rope passes through multiple balls (unlocked at level 9)
- **Anchor Rope**: Rope attaches to ceiling until ball hit (unlocked at level 11)
- **Slow Time**: All balls move at 25% speed (unlocked at level 13)
- **Freeze**: All balls stop completely (unlocked at level 15)

### Rarity (Phase 7)
Power-up spawn frequency classification - common (40%), uncommon (15%), rare (4%), ultra-rare (0.1%). Higher levels have more balls destroyed, creating more spawn opportunities.

### Message Skip / Countdown Skip (Phase 6)
Player ability to advance through countdown sequences (welcome intro, level ready, level complete celebration) by pressing the space key. Each press advances exactly one message and resets the timer, allowing players to skip delays without waiting. Skips are **one-way only** — you cannot go back to previous messages. Rapid successive presses skip multiple messages in sequence.

---

## Future Game Terms (Planned for Later Phases)

### Splitting / Ball Splits (Phase 4)
When a ball breaks into smaller balls. Two medium balls split into four smaller balls, and so on.

### Lives (Phase 5)
How many times you can touch a hazard before the game is completely lost. Each touch costs one life.

### Score (Phase 5)
Points you earn for destroying hazards and winning levels. Higher scores are better.

### Sound Effects (Phase 5)
Audio for game events: bounces, rope firing, ball splitting, game over, winning.

### Power-Up (Phase 7)
Temporary bonus that gives the player special abilities. Examples: move faster, temporary shield, slow down ball, etc.

---

## Reference

For **technical and developer terms**, see [TECHNICAL_GLOSSARY.md](TECHNICAL_GLOSSARY.md).
