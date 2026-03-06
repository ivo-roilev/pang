"""
Unit tests for PowerUpManager.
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
        self.manager.set_level(5)  # Level with multiple unlocked types
    
    def test_initialization(self):
        """Test PowerUpManager initializes correctly."""
        self.assertEqual(len(self.manager.power_ups), 0)
        self.assertIsNone(self.manager.get_current_effect_type())
        self.assertEqual(self.manager.current_level, 5)
    
    def test_level_based_unlocks(self):
        """Test power-up types unlock based on level."""
        # Level 1 - no power-ups unlocked
        self.manager.set_level(1)
        unlocked_types = self.manager._select_power_up_type()
        self.assertIsNone(unlocked_types)
        
        # Level 3 - multi-rope unlocked
        self.manager.set_level(3)
        unlocked_types = []
        for _ in range(100):  # Try many times
            result = self.manager._select_power_up_type()
            if result and result not in unlocked_types:
                unlocked_types.append(result)
        
        # Should only have MULTI_ROPE at level 3
        self.assertIn(PowerUpType.MULTI_ROPE, unlocked_types)
        for power_type in unlocked_types:
            self.assertLessEqual(CONFIG["POWER_UP_TYPES"][power_type.value]["unlock_level"], 3)
    
    def test_spawn_chance_calculation(self):
        """Test spawn chance varies by level."""
        # Test level 1-2 spawn rate (15%)
        self.manager.set_level(1)
        success_count = 0
        for _ in range(1000):
            if self.manager._roll_spawn_chance():
                success_count += 1
        
        # Should be approximately 15%
        self.assertGreater(success_count, 100)  # > 10%
        self.assertLess(success_count, 200)      # < 20%
        
        # Test level 9+ spawn rate (30%)
        self.manager.set_level(9)
        success_count = 0
        for _ in range(1000):
            if self.manager._roll_spawn_chance():
                success_count += 1
        
        # Should be approximately 30%
        self.assertGreater(success_count, 250)  # > 25%
        self.assertLess(success_count, 350)      # < 35%
    
    def test_weighted_type_selection(self):
        """Test power-up type selection uses weighted rarity."""
        # Set level high enough to unlock common types
        self.manager.set_level(5)
        
        # Track selection frequency
        type_counts = {}
        for _ in range(1000):
            power_type = self.manager._select_power_up_type()
            if power_type:
                type_counts[power_type] = type_counts.get(power_type, 0) + 1
        
        # Should have some selections
        self.assertGreater(len(type_counts), 0)
        
        # If MULTI_ROPE is in the selections, check it's reasonably common
        if PowerUpType.MULTI_ROPE in type_counts:
            multi_count = type_counts[PowerUpType.MULTI_ROPE]
            total_count = sum(type_counts.values())
            multi_percentage = multi_count / total_count
            
            # Should be approximately 40%, but allow for randomness
            self.assertGreater(multi_percentage, 0.20)  # At least 20%
            self.assertLess(multi_percentage, 0.65)     # At most 65%
    
    def test_spawn_from_ball(self):
        """Test power-up spawning from ball destruction."""
        # Disable debug override so mocks work correctly
        with patch.dict('config.CONFIG', {'DEBUG_FORCE_POWER_UP': None}):
            # Mock spawn chance to always succeed
            with patch.object(self.manager, '_roll_spawn_chance', return_value=True):
                with patch.object(self.manager, '_select_power_up_type', return_value=PowerUpType.SPEED_BOOST):
                    power_up = self.manager.spawn_from_ball(100, 200)
                    
                    self.assertIsNotNone(power_up)
                    self.assertEqual(power_up.type, PowerUpType.SPEED_BOOST)
                    self.assertEqual(len(self.manager.power_ups), 1)
                    
                    # Check position has random offset
                    self.assertNotEqual(power_up.x, 100)  # Should have offset
                    self.assertEqual(power_up.y, 200)      # Y should be exact
    
    def test_spawn_chance_failure(self):
        """Test no power-up spawns when chance fails."""
        # Disable debug override so mocks work correctly
        with patch.dict('config.CONFIG', {'DEBUG_FORCE_POWER_UP': None}):
            # Mock spawn chance to always fail
            with patch.object(self.manager, '_roll_spawn_chance', return_value=False):
                power_up = self.manager.spawn_from_ball(100, 200)
                
                self.assertIsNone(power_up)
                self.assertEqual(len(self.manager.power_ups), 0)
    
    def test_collection_detection(self):
        """Test power-up collection when player collides."""
        # Create a power-up at known position
        power_up = PowerUp(100, 100, PowerUpType.SHIELD)
        self.manager.power_ups.append(power_up)
        
        # Player bounds that overlap with power-up
        player_bounds = (90, 90, 30, 30)  # x, y, width, height
        
        collected = self.manager.check_collection(player_bounds)
        
        self.assertIsNotNone(collected)
        self.assertEqual(collected.type, PowerUpType.SHIELD)
        self.assertTrue(collected.collected)
        self.assertEqual(self.manager.get_current_effect_type(), PowerUpType.SHIELD)
    
    def test_no_collection_when_no_overlap(self):
        """Test no collection when player doesn't overlap."""
        power_up = PowerUp(100, 100, PowerUpType.SHIELD)
        self.manager.power_ups.append(power_up)
        
        # Player bounds that don't overlap
        player_bounds = (200, 200, 30, 30)
        
        collected = self.manager.check_collection(player_bounds)
        
        self.assertIsNone(collected)
        self.assertIsNone(self.manager.get_current_effect_type())
    
    def test_effect_replacement(self):
        """Test collecting new power-up replaces current effect."""
        # Activate first effect
        self.manager.activate_effect(PowerUpType.SPEED_BOOST)
        self.assertEqual(self.manager.get_current_effect_type(), PowerUpType.SPEED_BOOST)
        
        # Collect different power-up
        power_up = PowerUp(100, 100, PowerUpType.SHIELD)
        self.manager.power_ups.append(power_up)
        player_bounds = (90, 90, 30, 30)
        
        self.manager.check_collection(player_bounds)
        
        # Should have replaced effect
        self.assertEqual(self.manager.get_current_effect_type(), PowerUpType.SHIELD)
    
    def test_effect_expiration(self):
        """Test effect expires after duration."""
        # Activate effect
        self.manager.activate_effect(PowerUpType.SPEED_BOOST)
        
        # SPEED_BOOST has duration 5.0 from config, so it should expire
        # Set start time far in the past to simulate expiration
        self.manager.current_effect_start_time = time.time() - 10.0  # 10 seconds ago
        
        # Update to trigger expiration check
        self.manager.update(0.1)
        
        # Effect should be expired
        self.assertIsNone(self.manager.get_current_effect_type())
    
    def test_duration_progress(self):
        """Test duration progress calculation."""
        self.manager.activate_effect(PowerUpType.SPEED_BOOST)
        self.manager.current_effect_duration = 10.0
        self.manager.current_effect_start_time = time.time()
        
        # At start, progress should be 1.0 (full time remaining)
        progress = self.manager.get_current_effect_progress()
        self.assertAlmostEqual(progress, 1.0, places=1)
        
        # After 5 seconds, progress should be 0.5
        self.manager.current_effect_start_time = time.time() - 5.0
        progress = self.manager.get_current_effect_progress()
        self.assertAlmostEqual(progress, 0.5, places=1)
    
    def test_expiry_warning_timing(self):
        """Test expiry warning timing."""
        self.manager.activate_effect(PowerUpType.SPEED_BOOST)
        self.manager.current_effect_duration = 10.0
        
        # Should not show warning at start
        self.assertFalse(self.manager.should_show_expiry_warning())
        
        # Should show warning in last 1.5 seconds
        self.manager.current_effect_start_time = time.time() - 9.0
        self.assertTrue(self.manager.should_show_expiry_warning())
    
    def test_clear_all_power_ups(self):
        """Test clearing all power-ups and effects."""
        # Add power-ups and activate effect
        self.manager.power_ups.append(PowerUp(100, 100, PowerUpType.SHIELD))
        self.manager.power_ups.append(PowerUp(200, 200, PowerUpType.SPEED_BOOST))
        self.manager.activate_effect(PowerUpType.MULTI_ROPE)
        
        # Clear everything
        self.manager.clear_all_power_ups()
        
        self.assertEqual(len(self.manager.power_ups), 0)
        self.assertIsNone(self.manager.get_current_effect_type())
    
    def test_power_up_removal_on_expiration(self):
        """Test expired power-ups are removed during update."""
        # Add expired power-up
        expired_power_up = PowerUp(100, 100, PowerUpType.SHIELD)
        expired_power_up.lifetime = -1.0  # Already expired
        self.manager.power_ups.append(expired_power_up)
        
        # Add collected power-up
        collected_power_up = PowerUp(200, 200, PowerUpType.SPEED_BOOST)
        collected_power_up.collect()
        self.manager.power_ups.append(collected_power_up)
        
        # Update should remove both
        self.manager.update(0.1)
        
        self.assertEqual(len(self.manager.power_ups), 0)


if __name__ == '__main__':
    unittest.main()
