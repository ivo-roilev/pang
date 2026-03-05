## Power-Up System Design

### 1. Power-Up Drops — Strategic Rewards from Ball Destruction

**Decision:** When balls are destroyed by rope collision, they have a chance to drop collectible power-ups. Power-ups fall with gravity and can be collected by player collision. Each power-up type has a minimum level requirement and spawn rarity.

**Spawn Mechanics:**
- **Trigger**: Ball destruction via rope collision (same trigger as particle burst)
- **Chance**: Base spawn rate with level-based modifications
- **Position**: Drop from destroyed ball's location with slight random offset
- **Movement**: Fall with gravity, no horizontal movement
- **Lifetime**: 10 seconds before auto-despawn (if not collected)
- **Collection**: Player collision pickup with visual feedback

**Spawn Chance Balance:**
```
Level 1-2: 15% chance per ball destroyed
Level 3-5: 20% chance per ball destroyed  
Level 6-8: 25% chance per ball destroyed
Level 9+: 30% chance per ball destroyed
```

### 2. Power-Up Types — Progressive Ability Enhancement

**Level 3: Multi-Rope (Common)**
- **Effect**: Shoot 2-3 ropes simultaneously instead of 1
- **Duration**: 5 seconds
- **Visual**: Player shows 2-3 rope indicators
- **Rarity**: Common (40% of power-ups)

**Level 5: Speed Boost (Common)**
- **Effect**: Player movement speed increased by 50%
- **Duration**: 5 seconds
- **Visual**: Player has motion trail effect
- **Rarity**: Common (30% of power-ups)

**Level 7: Shield (Uncommon)**
- **Effect**: Temporary invincibility to ball collisions
- **Duration**: 5 seconds
- **Visual**: Player has shield bubble/aura effect
- **Rarity**: Uncommon (15% of power-ups)

**Level 9: Piercing Rope (Uncommon)**
- **Effect**: Rope passes through multiple balls without disappearing
- **Duration**: Until rope reaches ceiling (not time-based)
- **Visual**: Rope has different color/energy effect
- **Rarity**: Uncommon (10% of power-ups)

**Level 11: Anchor Rope (Rare)**
- **Effect**: Rope attaches to ceiling and remains until ball hit
- **Duration**: Permanent until ball collision
- **Visual**: Rope has anchor attachment indicator
- **Rarity**: Rare (4% of power-ups)

**Level 13: Slow Time (Rare)**
- **Effect**: All balls move at 25% normal speed
- **Duration**: 5 seconds
- **Visual**: Balls have slow-motion visual effect
- **Rarity**: Rare (0.9% of power-ups)

**Level 15: Freeze (Ultra-Rare)**
- **Effect**: All balls stop moving completely
- **Duration**: 3 seconds
- **Visual**: Balls have ice crystal effect
- **Rarity**: Ultra-Rare (0.1% of power-ups)

### 3. Collection & Expiration — Clear Player Communication

**Collection Mechanics:**
- **Trigger**: Player collision with power-up entity
- **Effect**: Immediate activation with particle burst feedback
- **UI**: Power-up icon appears in top-right corner
- **Timer**: 5-second countdown with visual bar

**Expiration Warning:**
- **Flicker**: Player icon flickers 3 times in last 1.5 seconds
- **Audio**: Optional warning sound effect
- **Visual**: Power-up icon pulses/red-tint as warning

**Non-Stacking Rules:**
- **One Active**: Only one power-up can be active at a time
- **Replacement**: New power-up replaces current one immediately
- **Choice**: Players can strategically avoid collecting unwanted power-ups

### 4. Visual Design — Clear Communication

**Power-Up Appearance:**
- **Shapes**: Distinct geometric shapes per type (circle=speed, star=multi-rope, shield=shield)
- **Colors**: Bright, saturated colors distinct from game elements
- **Size**: 20x20px collectible icons
- **Animation**: Gentle floating/bobbing motion

**UI Integration:**
- **Active Indicator**: Top-right corner icon showing current power-up
- **Duration Bar**: Horizontal bar showing remaining time
- **Collection Effect**: Small particle burst on pickup
- **Warning Effects**: Flicker and color change before expiration

### 5. Game Balance — Strategic Depth Without Overpowering

**Design Philosophy:**
- **Enhancement, Not Replacement**: Power-ups improve abilities without changing core mechanics
- **Temporary Advantage**: Short duration creates urgency and strategic timing
- **Risk/Reward**: Players must choose between collecting power-ups vs. positioning
- **Progressive Complexity**: Early levels introduce basic concepts, later levels add tactical options

**Spawn Rate Philosophy:**
- **Constant Base Rate**: Same spawn chance across all levels
- **Level Scaling**: Higher levels have more balls = more total spawn opportunities
- **Rarity System**: Ultra-rare power-ups create exciting moments without breaking game

**Why This Approach:**
Power-ups should create tactical decisions and exciting moments without fundamentally changing the Pang formula. The temporary nature and one-at-a-time limitation ensures players must think strategically about when to use abilities, while the progressive unlock system provides a sense of advancement and discovery.
