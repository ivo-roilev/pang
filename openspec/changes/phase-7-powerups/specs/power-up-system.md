# Power-Up System Specification

## Overview

Strategic power-up system that enhances player abilities through temporary collectible bonuses. Power-ups drop from destroyed balls and provide tactical advantages while maintaining core gameplay mechanics.

## ADDED Requirements

#### Scenario: Power-Up Entity System
**Requirement:** Create PowerUp entity with position, type, movement, lifetime, and collection detection.

**Details:**
- Power-up entity falls with gravity when spawned from ball destruction
- Player collision triggers collection and immediate effect activation
- 10-second lifetime with auto-despawn if not collected
- Visual distinction through different shapes and colors per power-up type

#### Scenario: Power-Up Manager Integration  
**Requirement:** Manage spawning, collection, and active effects throughout game session.

**Details:**
- Level-based unlock system with minimum level requirements per power-up type
- Spawn chance calculation based on current level (15-30% range)
- Non-stacking rule - only one power-up active at any time
- Active effect tracking with expiration timers

#### Scenario: Player Enhancement System
**Requirement:** Handle temporary ability modifications and visual feedback for active power-ups.

**Details:**
- Seven distinct power-up types with unique gameplay effects
- 5-second duration for all temporary effects (except permanent anchor rope)
- Visual feedback through player appearance changes and UI indicators
- Effect application and removal with proper state management

#### Scenario: Rope System Enhancement
**Requirement:** Enhance rope system to support multiple simultaneous ropes and special rope types.

**Details:**
- Multi-rope capability for shooting 2-3 ropes simultaneously
- Piercing rope that passes through multiple balls without disappearing
- Anchor rope that attaches to ceiling until ball collision
- Visual distinction for special rope types through different colors/effects

#### Scenario: Ball System Enhancement
**Requirement:** Modify ball system to support slow-time and freeze effects.

**Details:**
- Speed modification system for temporary slow-time effect (25% normal speed)
- Freeze capability that completely stops ball movement with ice crystal visuals
- Visual effect rendering for both temporary states

#### Scenario: UI Integration
**Requirement:** Create visual indicators for active power-ups and remaining duration.

**Details:**
- Power-up icon display in top-right corner showing current active effect
- Horizontal duration bar showing remaining time with 3x flicker warning
- Collection particle burst effect on power-up pickup
- Clean, minimal UI that doesn't clutter gameplay

## Entities

### PowerUp

**Purpose:** Collectible entity that grants temporary abilities when collected by player.

**Attributes:**
- `x, y`: Position coordinates
- `type`: PowerUpType enum (MULTI_ROPE, SPEED_BOOST, SHIELD, PIERCING_ROPE, ANCHOR_ROPE, SLOW_TIME, FREEZE)
- `velocity_y`: Falling speed (gravity-affected)
- `lifetime`: Time before auto-despawn (10 seconds)
- `collected`: Boolean flag for collection state
- `spawn_time`: Creation timestamp for lifetime tracking

**Methods:**
- `update(delta_time)`: Update position, apply gravity, check lifetime
- `render(renderer)`: Draw power-up with type-specific visual
- `collect()`: Mark as collected and trigger collection effects
- `is_expired()`: Check if lifetime exceeded

### PowerUpManager

**Purpose:** Manages power-up spawning, collection, and active effects throughout game session.

**Attributes:**
- `active_power_up`: Currently active PowerUpType or None
- `active_end_time`: Timestamp when current effect expires
- `power_ups`: List of active PowerUp entities in game world
- `spawn_chances`: Dictionary of spawn rates by level range
- `unlocked_types`: Set of available PowerUpType by current level

**Methods:**
- `update(delta_time)`: Update all power-ups, check collections, handle expiration
- `spawn_from_ball(ball_position, level)`: Chance-based power-up creation
- `collect_power_up(power_up)`: Activate new power-up, replace current
- `get_spawn_chance(level)`: Calculate spawn probability based on level
- `is_type_unlocked(power_type, level)`: Check level requirements

### PowerUpEffects

**Purpose:** Handles temporary ability modifications and visual feedback for active power-ups.

**Methods:**
- `apply_multi_rope(player, duration)`: Enable 2-3 rope shooting with visual indicators
- `apply_speed_boost(player, duration)`: Increase movement speed by 50% with motion trail
- `apply_shield(player, duration)`: Grant invincibility with bubble/aura visual effect
- `apply_piercing_rope(player, duration)`: Enable rope to pass through multiple balls
- `apply_anchor_rope(player)`: Create ceiling-attached rope until ball collision
- `apply_slow_time(balls, duration)`: Reduce ball speed to 25% with slow-motion effect
- `apply_freeze(balls, duration)`: Stop all ball movement with ice crystal effect
- `remove_all_effects(player, balls)`: Clear all active power-up modifications

## Configuration

### Power-Up Types

```python
POWER_UP_TYPES = {
    "MULTI_ROPE": {
        "unlock_level": 3,
        "rarity": "common",  # 40% of spawns
        "duration": 5.0,
        "spawn_chance": 0.40,
        "color": (255, 200, 0),  # Orange
        "shape": "star"
    },
    "SPEED_BOOST": {
        "unlock_level": 5,
        "rarity": "common",  # 30% of spawns
        "duration": 5.0,
        "spawn_chance": 0.30,
        "color": (0, 255, 255),  # Cyan
        "shape": "circle"
    },
    "SHIELD": {
        "unlock_level": 7,
        "rarity": "uncommon",  # 15% of spawns
        "duration": 5.0,
        "spawn_chance": 0.15,
        "color": (255, 255, 0),  # Yellow
        "shape": "shield"
    },
    "PIERCING_ROPE": {
        "unlock_level": 9,
        "rarity": "uncommon",  # 10% of spawns
        "duration": null,  # Until ceiling reached
        "spawn_chance": 0.10,
        "color": (255, 0, 255),  # Magenta
        "shape": "triangle"
    },
    "ANCHOR_ROPE": {
        "unlock_level": 11,
        "rarity": "rare",  # 4% of spawns
        "duration": null,  # Until ball hit
        "spawn_chance": 0.04,
        "color": (128, 128, 128),  # Gray
        "shape": "anchor"
    },
    "SLOW_TIME": {
        "unlock_level": 13,
        "rarity": "rare",  # 0.9% of spawns
        "duration": 5.0,
        "spawn_chance": 0.009,
        "color": (100, 200, 255),  # Light blue
        "shape": "clock"
    },
    "FREEZE": {
        "unlock_level": 15,
        "rarity": "ultra_rare",  # 0.1% of spawns
        "duration": 3.0,
        "spawn_chance": 0.001,
        "color": (200, 255, 255),  # Light cyan
        "shape": "snowflake"
    }
}

SPAWN_RATES = {
    "level_1_2": 0.15,   # 15% chance
    "level_3_5": 0.20,   # 20% chance
    "level_6_8": 0.25,   # 25% chance
    "level_9_plus": 0.30   # 30% chance
}
```

## Game Integration

### Update Loop Integration

1. **Power-up Updates**: Call `power_up_manager.update(delta_time)` each frame
2. **Effect Updates**: Call `power_up_effects.update_effects(player, balls, delta_time)` each frame
3. **Collection Detection**: Check player-power-up collision during update
4. **Expiration Handling**: Automatic effect removal and UI updates

### Render Order

```
1. Field and game entities
2. Power-ups (behind entities, in front of background)
3. Player (with power-up visual effects)
4. Rope system (with special rope types)
5. UI overlay (power-up indicators and duration bars)
6. Text overlays (game state messages)
```

### State Management

- **Non-Stacking**: New power-up replaces current active one
- **Immediate Activation**: Effect applies on collection
- **Clear Expiration**: Automatic removal with visual/audio feedback
- **UI Synchronization**: Active indicator matches current effect state

## Performance Considerations

- **Entity Pooling**: Reuse power-up entities to reduce allocation
- **Efficient Collision**: Simple AABB collision for collection
- **Minimal Per-Frame Work**: Effect updates only when active
- **Visual Optimization**: Simple shapes with minimal overdraw
