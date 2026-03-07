"""
Unit tests for PowerUpManager (dual-category stacking system).

Effect categories:
- Rope effects (MULTI_ROPE, ANCHOR_ROPE): permanent, mutually exclusive,
  tracked in rope_effect. Collecting a second rope type returns the replaced one.
- Timed effects (SPEED_BOOST, SHIELD, SLOW_TIME, FREEZE): stack independently,
  each with its own timer in timed_effects. Collecting the same type refreshes it.

Multiple power-ups can be on the field and active at the same time — no
one-at-a-time guard.
"""

import unittest
import time
from unittest.mock import Mock, patch
from entities.power_up_manager import PowerUpManager
from entities.power_up import PowerUp, PowerUpType
from config import CONFIG


class TestPowerUpManager(unittest.TestCase):
    """Test cases for PowerUpManager functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.manager = PowerUpManager()
        self.manager.set_level(5)  # Level with several unlocked types
    
    def test_initialization(self):
        """Test PowerUpManager initialises with empty dual-category state."""
        self.assertEqual(len(self.manager.power_ups), 0)
        self.assertIsNone(self.manager.get_rope_effect())
        self.assertEqual(len(self.manager.get_timed_effects()), 0)
        self.assertEqual(self.manager.current_level, 5)
    
    def test_level_based_unlocks(self):
        """Test power-up types unlock based on level."""
        # Level 1 — no types unlocked yet
        self.manager.set_level(1)
        self.assertIsNone(self.manager._select_power_up_type())
        
        # Level 3 — MULTI_ROPE should be available
        self.manager.set_level(3)
        unlocked_types = set()
        for _ in range(100):
            result = self.manager._select_power_up_type()
            if result:
                unlocked_types.add(result)
        
        self.assertIn(PowerUpType.MULTI_ROPE, unlocked_types)
        for power_type in unlocked_types:
            self.assertLessEqual(CONFIG["POWER_UP_TYPES"][power_type.value]["unlock_level"], 3)
    
    def test_spawn_chance_calculation(self):
        """Test spawn chance varies by level."""
        # Level 1-2: 0% (no bonuses on lower levels)
        self.manager.set_level(1)
        success_count = sum(1 for _ in range(1000) if self.manager._roll_spawn_chance())
        self.assertEqual(success_count, 0, "No power-ups should spawn on level 1-2")
        
        # Level 3-5: 30%
        self.manager.set_level(3)
        success_count = sum(1 for _ in range(1000) if self.manager._roll_spawn_chance())
        self.assertGreater(success_count, 250)
        self.assertLess(success_count, 350)
        
        # Level 9+: 100% (always spawn)
        self.manager.set_level(9)
        success_count = sum(1 for _ in range(1000) if self.manager._roll_spawn_chance())
        self.assertEqual(success_count, 1000, "Power-ups should always spawn on level 9+")
    
    def test_weighted_type_selection(self):
        """Test power-up type selection uses weighted rarity."""
        self.manager.set_level(5)
        type_counts = {}
        for _ in range(1000):
            power_type = self.manager._select_power_up_type()
            if power_type:
                type_counts[power_type] = type_counts.get(power_type, 0) + 1
        
        self.assertGreater(len(type_counts), 0)
        
        # Check that unlocked types are present and have reasonable distribution
        unlocked_at_level_5 = [
            PowerUpType.MULTI_ROPE,    # 40% (unlocked at level 3)
            PowerUpType.SPEED_BOOST,   # 30% (unlocked at level 5)
            PowerUpType.BONUS_SCORE     # 5% (unlocked at level 2)
        ]
        
        for power_type in unlocked_at_level_5:
            self.assertIn(power_type, type_counts)
        
        # Verify BONUS_SCORE appears with roughly 5% frequency
        if PowerUpType.BONUS_SCORE in type_counts:
            bonus_pct = type_counts[PowerUpType.BONUS_SCORE] / sum(type_counts.values())
            self.assertGreater(bonus_pct, 0.03)  # At least 3%
            self.assertLess(bonus_pct, 0.10)     # At most 10%
    
    def test_spawn_from_ball(self):
        """Test power-up spawning from ball destruction."""
        with patch.dict('config.CONFIG', {'DEBUG_FORCE_POWER_UP': None}):
            with patch.object(self.manager, '_roll_spawn_chance', return_value=True):
                with patch.object(self.manager, '_select_power_up_type', return_value=PowerUpType.SPEED_BOOST):
                    power_up = self.manager.spawn_from_ball(100, 200)
                    
                    self.assertIsNotNone(power_up)
                    self.assertEqual(power_up.type, PowerUpType.SPEED_BOOST)
                    self.assertEqual(len(self.manager.power_ups), 1)
                    self.assertEqual(power_up.y, 200)
    
    def test_spawn_multiple_different_types_simultaneously(self):
        """Different types of power-ups can exist on the field at the same time."""
        with patch.dict('config.CONFIG', {'DEBUG_FORCE_POWER_UP': None}):
            with patch.object(self.manager, '_roll_spawn_chance', return_value=True):
                # First spawn: SPEED_BOOST
                with patch.object(self.manager, '_select_power_up_type', return_value=PowerUpType.SPEED_BOOST):
                    pu1 = self.manager.spawn_from_ball(100, 200)
                # Second spawn: SHIELD (different type — allowed)
                with patch.object(self.manager, '_select_power_up_type', return_value=PowerUpType.SHIELD):
                    pu2 = self.manager.spawn_from_ball(200, 200)
                
                self.assertIsNotNone(pu1)
                self.assertIsNotNone(pu2)
                self.assertEqual(len(self.manager.power_ups), 2)
    
    def test_same_type_blocked_if_already_on_field(self):
        """A type cannot spawn while an instance of that type is already on the field."""
        with patch.dict('config.CONFIG', {'DEBUG_FORCE_POWER_UP': 'SPEED_BOOST'}):
            pu1 = self.manager.spawn_from_ball(100, 200)
            pu2 = self.manager.spawn_from_ball(200, 200)  # Same type, already on field
            
            self.assertIsNotNone(pu1)
            # Second spawn should re-roll to a different type since SPEED_BOOST is already on field
            self.assertIsNotNone(pu2)
            self.assertNotEqual(pu2.type, PowerUpType.SPEED_BOOST)
            self.assertEqual(len(self.manager.power_ups), 2)
    
    def test_same_type_blocked_if_already_active_effect(self):
        """A type cannot spawn while it is already active as an effect on the player."""
        # Activate as a timed effect
        self.manager.activate_effect(PowerUpType.SPEED_BOOST)
        
        with patch.dict('config.CONFIG', {'DEBUG_FORCE_POWER_UP': 'SPEED_BOOST'}):
            pu = self.manager.spawn_from_ball(100, 200)
            # Should re-roll to a different type since SPEED_BOOST is active
            self.assertIsNotNone(pu)
            self.assertNotEqual(pu.type, PowerUpType.SPEED_BOOST)
    
    def test_same_rope_type_blocked_if_rope_effect_active(self):
        """A rope type cannot spawn while that rope mode is already active."""
        self.manager.activate_effect(PowerUpType.MULTI_ROPE)
        
        with patch.dict('config.CONFIG', {'DEBUG_FORCE_POWER_UP': 'MULTI_ROPE'}):
            pu = self.manager.spawn_from_ball(100, 200)
            # Should re-roll to a different type since MULTI_ROPE is active
            self.assertIsNotNone(pu)
            self.assertNotEqual(pu.type, PowerUpType.MULTI_ROPE)
    
    def test_different_rope_type_allowed_while_other_rope_active(self):
        """Anchor Rope can still drop while Multi-Rope is active (different types)."""
        self.manager.activate_effect(PowerUpType.MULTI_ROPE)
        
        with patch.dict('config.CONFIG', {'DEBUG_FORCE_POWER_UP': 'ANCHOR_ROPE'}):
            pu = self.manager.spawn_from_ball(100, 200)
            self.assertIsNotNone(pu)
    
    def test_spawn_allowed_with_active_effects(self):
        """New power-ups of a different type can spawn even when other effects are active."""
        self.manager.activate_effect(PowerUpType.SHIELD)
        self.manager.activate_effect(PowerUpType.MULTI_ROPE)
        
        # SPEED_BOOST is not active, so it should be allowed
        with patch.dict('config.CONFIG', {'DEBUG_FORCE_POWER_UP': 'SPEED_BOOST'}):
            pu = self.manager.spawn_from_ball(100, 200)
            self.assertIsNotNone(pu)
        
        # SHIELD is already active — should re-roll to a different type
        with patch.dict('config.CONFIG', {'DEBUG_FORCE_POWER_UP': 'SHIELD'}):
            pu_blocked = self.manager.spawn_from_ball(200, 200)
            # Should re-roll since SHIELD is active
            self.assertIsNotNone(pu_blocked)
            self.assertNotEqual(pu_blocked.type, PowerUpType.SHIELD)
    
    def test_spawn_chance_failure(self):
        """No power-up spawns when spawn-chance roll fails."""
        with patch.dict('config.CONFIG', {'DEBUG_FORCE_POWER_UP': None}):
            with patch.object(self.manager, '_roll_spawn_chance', return_value=False):
                self.assertIsNone(self.manager.spawn_from_ball(100, 200))
                self.assertEqual(len(self.manager.power_ups), 0)
    
    def test_collection_detection(self):
        """Player collision with a power-up marks it collected and returns it."""
        power_up = PowerUp(100, 100, PowerUpType.SHIELD)
        self.manager.power_ups.append(power_up)
        
        collected = self.manager.check_collection((90, 90, 30, 30))
        
        self.assertIsNotNone(collected)
        self.assertEqual(collected.type, PowerUpType.SHIELD)
        self.assertTrue(collected.collected)
    
    def test_collection_does_not_auto_activate(self):
        """check_collection no longer calls activate_effect — caller must do it."""
        power_up = PowerUp(100, 100, PowerUpType.SHIELD)
        self.manager.power_ups.append(power_up)
        
        self.manager.check_collection((90, 90, 30, 30))
        
        # Effect must NOT be activated automatically
        self.assertIsNone(self.manager.get_rope_effect())
        self.assertEqual(len(self.manager.get_timed_effects()), 0)
    
    def test_no_collection_when_no_overlap(self):
        """No collection when player bounds do not intersect the power-up."""
        power_up = PowerUp(100, 100, PowerUpType.SHIELD)
        self.manager.power_ups.append(power_up)
        
        collected = self.manager.check_collection((200, 200, 30, 30))
        
        self.assertIsNone(collected)
    
    def test_activate_timed_effect(self):
        """Activating a timed effect adds it to timed_effects."""
        replaced = self.manager.activate_effect(PowerUpType.SPEED_BOOST)
        
        self.assertIsNone(replaced)
        self.assertIn(PowerUpType.SPEED_BOOST, self.manager.get_timed_effects())
    
    def test_activate_rope_effect(self):
        """Activating a rope type sets rope_effect and returns None (nothing replaced)."""
        replaced = self.manager.activate_effect(PowerUpType.MULTI_ROPE)
        
        self.assertIsNone(replaced)
        self.assertEqual(self.manager.get_rope_effect(), PowerUpType.MULTI_ROPE)
    
    def test_activate_rope_replaces_rope(self):
        """Collecting a second rope type replaces the first and returns it."""
        self.manager.activate_effect(PowerUpType.MULTI_ROPE)
        
        replaced = self.manager.activate_effect(PowerUpType.ANCHOR_ROPE)
        
        self.assertEqual(replaced, PowerUpType.MULTI_ROPE)
        self.assertEqual(self.manager.get_rope_effect(), PowerUpType.ANCHOR_ROPE)
    
    def test_multiple_timed_effects_stack(self):
        """Multiple timed effects can be active simultaneously."""
        self.manager.activate_effect(PowerUpType.SPEED_BOOST)
        self.manager.activate_effect(PowerUpType.SHIELD)
        
        timed = self.manager.get_timed_effects()
        self.assertIn(PowerUpType.SPEED_BOOST, timed)
        self.assertIn(PowerUpType.SHIELD, timed)
    
    def test_timed_effect_does_not_cancel_rope(self):
        """Collecting a timed effect does not remove or affect the rope effect."""
        self.manager.activate_effect(PowerUpType.MULTI_ROPE)
        self.manager.activate_effect(PowerUpType.SHIELD)
        
        self.assertEqual(self.manager.get_rope_effect(), PowerUpType.MULTI_ROPE)
        self.assertIn(PowerUpType.SHIELD, self.manager.get_timed_effects())
    
    def test_rope_does_not_cancel_timed_effects(self):
        """Collecting a rope effect does not remove active timed effects."""
        self.manager.activate_effect(PowerUpType.SPEED_BOOST)
        self.manager.activate_effect(PowerUpType.MULTI_ROPE)
        
        self.assertIn(PowerUpType.SPEED_BOOST, self.manager.get_timed_effects())
    
    def test_effect_expiration(self):
        """A timed effect is removed from timed_effects after its duration passes."""
        self.manager.activate_effect(PowerUpType.SPEED_BOOST)
        
        # Backdate start_time to simulate expiry
        self.manager.timed_effects[PowerUpType.SPEED_BOOST]["start_time"] = time.time() - 100.0
        self.manager.update(0.1)
        
        self.assertNotIn(PowerUpType.SPEED_BOOST, self.manager.get_timed_effects())
    
    def test_get_and_clear_expired_effects(self):
        """Expired effects are returned by get_and_clear, then the list is empty."""
        self.manager.activate_effect(PowerUpType.SPEED_BOOST)
        self.manager.timed_effects[PowerUpType.SPEED_BOOST]["start_time"] = time.time() - 100.0
        self.manager.update(0.1)
        
        expired = self.manager.get_and_clear_expired_effects()
        self.assertIn(PowerUpType.SPEED_BOOST, expired)
        
        # Second call returns empty
        self.assertEqual(self.manager.get_and_clear_expired_effects(), [])
    
    def test_rope_effect_does_not_expire(self):
        """Rope effects are permanent — update() never puts them in expired list."""
        self.manager.activate_effect(PowerUpType.MULTI_ROPE)
        self.manager.update(100.0)  # Far in the future
        
        self.assertEqual(self.manager.get_rope_effect(), PowerUpType.MULTI_ROPE)
        self.assertEqual(self.manager.get_and_clear_expired_effects(), [])
    
    def test_duration_progress(self):
        """get_effect_progress returns ~1.0 at start, ~0.5 at midpoint."""
        self.manager.activate_effect(PowerUpType.SPEED_BOOST)
        entry = self.manager.timed_effects[PowerUpType.SPEED_BOOST]
        entry["start_time"] = time.time()
        
        self.assertAlmostEqual(self.manager.get_effect_progress(PowerUpType.SPEED_BOOST), 1.0, places=1)
        
        # Backdate by half the duration
        entry["start_time"] = time.time() - entry["duration"] / 2
        self.assertAlmostEqual(self.manager.get_effect_progress(PowerUpType.SPEED_BOOST), 0.5, places=1)
    
    def test_progress_for_inactive_effect_is_zero(self):
        """get_effect_progress returns 0.0 for a type that is not active."""
        self.assertEqual(self.manager.get_effect_progress(PowerUpType.SHIELD), 0.0)
    
    def test_expiry_warning_timing(self):
        """should_show_expiry_warning is True only within the warning window."""
        self.manager.activate_effect(PowerUpType.SPEED_BOOST)
        duration = CONFIG["POWER_UP_TYPES"]["SPEED_BOOST"]["duration"]
        warning = CONFIG["POWER_UP_EXPIRY_WARNING"]
        
        # At start — no warning
        self.manager.timed_effects[PowerUpType.SPEED_BOOST]["start_time"] = time.time()
        self.assertFalse(self.manager.should_show_expiry_warning(PowerUpType.SPEED_BOOST))
        
        # Within warning window
        self.manager.timed_effects[PowerUpType.SPEED_BOOST]["start_time"] = (
            time.time() - (duration - warning + 0.1)
        )
        self.assertTrue(self.manager.should_show_expiry_warning(PowerUpType.SPEED_BOOST))
    
    def test_expiry_warning_false_for_inactive(self):
        """should_show_expiry_warning returns False for a type not in timed_effects."""
        self.assertFalse(self.manager.should_show_expiry_warning(PowerUpType.SHIELD))
    
    def test_clear_all_power_ups(self):
        """clear_all_power_ups resets field entities, rope_effect, and timed_effects."""
        self.manager.power_ups.append(PowerUp(100, 100, PowerUpType.SHIELD))
        self.manager.activate_effect(PowerUpType.MULTI_ROPE)
        self.manager.activate_effect(PowerUpType.SPEED_BOOST)
        
        self.manager.clear_all_power_ups()
        
        self.assertEqual(len(self.manager.power_ups), 0)
        self.assertIsNone(self.manager.get_rope_effect())
        self.assertEqual(len(self.manager.get_timed_effects()), 0)
    
    def test_power_up_removal_on_expiration(self):
        """Expired and collected power-up entities are removed during update."""
        expired_pu = PowerUp(100, 100, PowerUpType.SHIELD)
        expired_pu.lifetime = -1.0
        self.manager.power_ups.append(expired_pu)
        
        collected_pu = PowerUp(200, 200, PowerUpType.SPEED_BOOST)
        collected_pu.collect()
        self.manager.power_ups.append(collected_pu)
        
        self.manager.update(0.1)
        
        self.assertEqual(len(self.manager.power_ups), 0)
    
    def test_timed_effect_refreshed_if_collected_again(self):
        """Collecting the same timed type again resets its timer."""
        self.manager.activate_effect(PowerUpType.SPEED_BOOST)
        # Simulate time has passed
        self.manager.timed_effects[PowerUpType.SPEED_BOOST]["start_time"] = time.time() - 3.0
        
        # Collect again
        self.manager.activate_effect(PowerUpType.SPEED_BOOST)
        
        # Timer should be fresh now
        elapsed = time.time() - self.manager.timed_effects[PowerUpType.SPEED_BOOST]["start_time"]
        self.assertLess(elapsed, 0.5)

    def test_force_expire_effect_removes_from_timed_effects(self):
        """Test that force_expire_effect immediately removes a timed effect."""
        self.manager.activate_effect(PowerUpType.SHIELD)
        self.assertIn(PowerUpType.SHIELD, self.manager.get_timed_effects())
        
        self.manager.force_expire_effect(PowerUpType.SHIELD)
        
        self.assertNotIn(PowerUpType.SHIELD, self.manager.get_timed_effects())

    def test_force_expire_effect_does_not_use_expiry_queue(self):
        """Test force_expire_effect does not add the type to the expiry queue.
        
        The caller (game._consume_shield) handles entity cleanup directly to
        avoid double-removal via the normal get_and_clear_expired_effects path.
        """
        self.manager.activate_effect(PowerUpType.SHIELD)
        self.manager.force_expire_effect(PowerUpType.SHIELD)
        
        expired = self.manager.get_and_clear_expired_effects()
        self.assertNotIn(PowerUpType.SHIELD, expired)

    def test_force_expire_effect_is_safe_when_effect_not_active(self):
        """Test force_expire_effect is a no-op when the effect is not active."""
        # Should not raise
        self.manager.force_expire_effect(PowerUpType.SHIELD)
        self.assertNotIn(PowerUpType.SHIELD, self.manager.get_timed_effects())


if __name__ == '__main__':
    unittest.main()
