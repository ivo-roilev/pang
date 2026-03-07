"""
Tests for ScoreManager and ScorePopup classes.

Covers:
- ScorePopup: construction, animation, lifetime, alpha fade, text sizing
- ScoreManager: add_score, ball scoring, power-up scoring, level bonus
- Popup management: creation, update, clearing, limits
- High score checking and persistence (load/save round-trip)
- Accuracy calculation and statistics tracking
- Combo system basics
"""

import json
import os
import sys
import tempfile
import unittest
from unittest.mock import patch, MagicMock

sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from entities.score_manager import ScoreManager, ScorePopup
from config import CONFIG


# ---------------------------------------------------------------------------
# Helper to build a ScoreManager without real filesystem interaction
# ---------------------------------------------------------------------------

def _make_manager():
    """Create a ScoreManager with fresh in-memory state (no disk I/O)."""
    with patch.object(ScoreManager, 'load_high_scores', return_value=None), \
         patch.object(ScoreManager, 'load_statistics', return_value=None):
        manager = ScoreManager()
    # Ensure clean default state (load_* were mocked)
    manager.high_scores = {}
    manager.overall_high_score = 0
    manager.statistics = {}
    return manager


# ===========================================================================
# ScorePopup tests
# ===========================================================================

class TestScorePopupConstruction(unittest.TestCase):
    """ScorePopup initialises with correct default state."""

    def setUp(self):
        self.popup = ScorePopup(100.0, 200.0, 50, (255, 255, 255))

    def test_position_set_correctly(self):
        self.assertEqual(self.popup.x, 100.0)
        self.assertEqual(self.popup.y, 200.0)

    def test_points_stored(self):
        self.assertEqual(self.popup.points, 50)

    def test_color_stored(self):
        self.assertEqual(self.popup.color, (255, 255, 255))

    def test_age_starts_at_zero(self):
        self.assertEqual(self.popup.age, 0.0)

    def test_initial_velocity_is_upward(self):
        self.assertLess(self.popup.velocity_y, 0, "Initial popup velocity should be upward (negative)")

    def test_initial_y_recorded(self):
        self.assertEqual(self.popup.initial_y, 200.0)


class TestScorePopupTextSizing(unittest.TestCase):
    """Text size scales with score value."""

    def test_small_score_uses_smallest_size(self):
        popup = ScorePopup(0, 0, 10, (255, 255, 255))
        self.assertEqual(popup.text_size, 20)

    def test_medium_score(self):
        popup = ScorePopup(0, 0, 200, (255, 255, 255))
        self.assertEqual(popup.text_size, 24)

    def test_large_score(self):
        popup = ScorePopup(0, 0, 500, (255, 255, 255))
        self.assertEqual(popup.text_size, 28)

    def test_huge_score(self):
        popup = ScorePopup(0, 0, 1000, (255, 255, 255))
        self.assertEqual(popup.text_size, 32)

    def test_exactly_200_is_medium(self):
        popup = ScorePopup(0, 0, 200, (255, 255, 255))
        self.assertEqual(popup.text_size, 24)

    def test_exactly_500_is_large(self):
        popup = ScorePopup(0, 0, 500, (255, 255, 255))
        self.assertEqual(popup.text_size, 28)

    def test_exactly_1000_is_huge(self):
        popup = ScorePopup(0, 0, 1000, (255, 255, 255))
        self.assertEqual(popup.text_size, 32)

    def test_below_200_is_small(self):
        popup = ScorePopup(0, 0, 199, (255, 255, 255))
        self.assertEqual(popup.text_size, 20)


class TestScorePopupLifetime(unittest.TestCase):
    """Lifetime scales with score value."""

    def test_small_score_short_lifetime(self):
        popup = ScorePopup(0, 0, 10, (255, 255, 255))
        self.assertAlmostEqual(popup.lifetime, 0.5)

    def test_medium_score_lifetime(self):
        popup = ScorePopup(0, 0, 200, (255, 255, 255))
        self.assertAlmostEqual(popup.lifetime, 0.8)

    def test_large_score_lifetime(self):
        popup = ScorePopup(0, 0, 500, (255, 255, 255))
        self.assertAlmostEqual(popup.lifetime, 1.0)

    def test_huge_score_lifetime(self):
        popup = ScorePopup(0, 0, 1000, (255, 255, 255))
        self.assertAlmostEqual(popup.lifetime, 1.2)


class TestScorePopupAnimation(unittest.TestCase):
    """ScorePopup update and fade behaviour."""

    def test_update_returns_true_when_alive(self):
        popup = ScorePopup(0, 0, 10, (255, 255, 255))
        # lifetime is 0.5 — a small step should still be alive
        alive = popup.update(0.1)
        self.assertTrue(alive, "Popup should still be alive after 0.1 s")

    def test_update_returns_false_when_expired(self):
        popup = ScorePopup(0, 0, 10, (255, 255, 255))
        # Advance past full lifetime
        alive = popup.update(1.0)
        self.assertFalse(alive, "Popup should expire after its full lifetime passes")

    def test_update_advances_age(self):
        popup = ScorePopup(0, 0, 10, (255, 255, 255))
        popup.update(0.2)
        self.assertAlmostEqual(popup.age, 0.2, places=5)

    def test_update_moves_y_position(self):
        popup = ScorePopup(0, 200.0, 10, (255, 255, 255))
        initial_y = popup.y
        popup.update(0.1)
        # After update, y should change (velocity is non-zero)
        self.assertNotEqual(popup.y, initial_y)

    def test_get_alpha_full_at_birth(self):
        popup = ScorePopup(0, 0, 10, (255, 255, 255))
        self.assertAlmostEqual(popup.get_alpha(), 1.0)

    def test_get_alpha_decreases_over_time(self):
        popup = ScorePopup(0, 0, 10, (255, 255, 255))
        popup.update(0.25)  # halfway through 0.5 s lifetime
        alpha = popup.get_alpha()
        self.assertLess(alpha, 1.0, "Alpha should decrease as popup ages")
        self.assertGreater(alpha, 0.0)

    def test_get_alpha_clamps_to_zero(self):
        popup = ScorePopup(0, 0, 10, (255, 255, 255))
        # Force age well past lifetime
        popup.age = popup.lifetime * 2
        self.assertEqual(popup.get_alpha(), 0.0)

    def test_get_render_position_returns_current_xy(self):
        popup = ScorePopup(150.0, 250.0, 100, (255, 255, 255))
        rx, ry = popup.get_render_position()
        self.assertEqual(rx, 150.0)
        self.assertEqual(ry, 250.0)

    def test_get_y_offset_zero_at_birth(self):
        popup = ScorePopup(0, 100.0, 50, (255, 255, 255))
        self.assertAlmostEqual(popup.get_y_offset(), 0.0)

    def test_get_y_offset_changes_after_update(self):
        popup = ScorePopup(0, 100.0, 50, (255, 255, 255))
        popup.update(0.2)
        self.assertNotAlmostEqual(popup.get_y_offset(), 0.0)


# ===========================================================================
# ScoreManager initialisation
# ===========================================================================

class TestScoreManagerInit(unittest.TestCase):
    """Fresh ScoreManager has clean default state."""

    def setUp(self):
        self.manager = _make_manager()

    def test_initial_score_is_zero(self):
        self.assertEqual(self.manager.current_score, 0)

    def test_initial_level_score_is_zero(self):
        self.assertEqual(self.manager.level_score, 0)

    def test_initial_combo_multiplier_is_one(self):
        self.assertEqual(self.manager.combo_multiplier, 1)

    def test_initial_combo_timer_is_zero(self):
        self.assertEqual(self.manager.combo_timer, 0.0)

    def test_initial_popups_empty(self):
        self.assertEqual(len(self.manager.score_popups), 0)

    def test_initial_high_scores_empty(self):
        self.assertEqual(self.manager.high_scores, {})

    def test_initial_overall_high_score_zero(self):
        self.assertEqual(self.manager.overall_high_score, 0)


# ===========================================================================
# Core scoring
# ===========================================================================

class TestAddScore(unittest.TestCase):
    """add_score increments scores and optionally creates popups."""

    def setUp(self):
        self.manager = _make_manager()

    def test_adds_to_current_score(self):
        self.manager.add_score(100)
        self.assertEqual(self.manager.current_score, 100)

    def test_adds_to_level_score(self):
        self.manager.add_score(50)
        self.assertEqual(self.manager.level_score, 50)

    def test_accumulates_multiple_calls(self):
        self.manager.add_score(10)
        self.manager.add_score(20)
        self.assertEqual(self.manager.current_score, 30)

    def test_creates_popup_when_position_given(self):
        self.manager.add_score(100, x=200, y=300)
        self.assertEqual(len(self.manager.score_popups), 1)

    def test_no_popup_without_position(self):
        self.manager.add_score(100)
        self.assertEqual(len(self.manager.score_popups), 0)

    def test_returns_points_awarded(self):
        result = self.manager.add_score(75)
        self.assertEqual(result, 75)


class TestAddBallScore(unittest.TestCase):
    """add_ball_score awards the correct points for each ball size level."""

    def setUp(self):
        self.manager = _make_manager()

    def test_level_1_ball_awards_10_points(self):
        pts = self.manager.add_ball_score(1, 0, 0)
        self.assertEqual(pts, 10)

    def test_level_2_ball_awards_20_points(self):
        pts = self.manager.add_ball_score(2, 0, 0)
        self.assertEqual(pts, 20)

    def test_level_3_ball_awards_40_points(self):
        pts = self.manager.add_ball_score(3, 0, 0)
        self.assertEqual(pts, 40)

    def test_level_4_ball_awards_80_points(self):
        pts = self.manager.add_ball_score(4, 0, 0)
        self.assertEqual(pts, 80)

    def test_level_5_ball_awards_160_points(self):
        pts = self.manager.add_ball_score(5, 0, 0)
        self.assertEqual(pts, 160)

    def test_ball_score_creates_popup(self):
        self.manager.add_ball_score(2, 400, 300)
        self.assertEqual(len(self.manager.score_popups), 1)

    def test_ball_score_adds_to_current(self):
        self.manager.add_ball_score(3, 0, 0)
        self.assertEqual(self.manager.current_score, 40)

    def test_unknown_size_level_defaults_to_10(self):
        pts = self.manager.add_ball_score(99, 0, 0)
        self.assertEqual(pts, 10)


class TestAddPowerUpScore(unittest.TestCase):
    """Non-BONUS power-ups award 0; BONUS_SCORE awards 1000."""

    def setUp(self):
        self.manager = _make_manager()

    def test_multi_rope_awards_zero(self):
        pts = self.manager.add_power_up_score("MULTI_ROPE", 0, 0)
        self.assertEqual(pts, 0)

    def test_speed_boost_awards_zero(self):
        pts = self.manager.add_power_up_score("SPEED_BOOST", 0, 0)
        self.assertEqual(pts, 0)

    def test_shield_awards_zero(self):
        pts = self.manager.add_power_up_score("SHIELD", 0, 0)
        self.assertEqual(pts, 0)

    def test_anchor_rope_awards_zero(self):
        pts = self.manager.add_power_up_score("ANCHOR_ROPE", 0, 0)
        self.assertEqual(pts, 0)

    def test_slow_time_awards_zero(self):
        pts = self.manager.add_power_up_score("SLOW_TIME", 0, 0)
        self.assertEqual(pts, 0)

    def test_freeze_awards_zero(self):
        pts = self.manager.add_power_up_score("FREEZE", 0, 0)
        self.assertEqual(pts, 0)

    def test_non_bonus_does_not_change_score(self):
        self.manager.add_power_up_score("SPEED_BOOST", 0, 0)
        self.assertEqual(self.manager.current_score, 0)

    def test_non_bonus_creates_no_popup(self):
        self.manager.add_power_up_score("MULTI_ROPE", 0, 0)
        self.assertEqual(len(self.manager.score_popups), 0)

    def test_bonus_score_awards_1000(self):
        pts = self.manager.add_power_up_score("BONUS_SCORE", 400, 300)
        self.assertEqual(pts, 1000)

    def test_bonus_score_adds_to_current(self):
        self.manager.add_power_up_score("BONUS_SCORE", 400, 300)
        self.assertEqual(self.manager.current_score, 1000)

    def test_bonus_score_creates_popup(self):
        self.manager.add_power_up_score("BONUS_SCORE", 400, 300)
        self.assertEqual(len(self.manager.score_popups), 1)

    def test_bonus_score_popup_is_gold(self):
        self.manager.add_power_up_score("BONUS_SCORE", 400, 300)
        popup = self.manager.score_popups[0]
        self.assertEqual(popup.color, (255, 215, 0), "BONUS_SCORE popup should be gold")


class TestLevelCompletionBonus(unittest.TestCase):
    """add_level_completion_bonus awards the configured bonus."""

    def setUp(self):
        self.manager = _make_manager()

    def test_awards_configured_bonus(self):
        expected = CONFIG["LEVEL_COMPLETION_BONUS"]
        result = self.manager.add_level_completion_bonus()
        self.assertEqual(result, expected)

    def test_adds_to_current_score(self):
        self.manager.add_level_completion_bonus()
        self.assertEqual(self.manager.current_score, CONFIG["LEVEL_COMPLETION_BONUS"])

    def test_adds_to_level_score(self):
        self.manager.add_level_completion_bonus()
        self.assertEqual(self.manager.level_score, CONFIG["LEVEL_COMPLETION_BONUS"])


# ===========================================================================
# Popup management
# ===========================================================================

class TestPopupManagement(unittest.TestCase):
    """Popup list operations: add, update, clear, limits."""

    def setUp(self):
        self.manager = _make_manager()

    def test_add_popup_creates_popup(self):
        self.manager.add_popup(100, 200, 50, (255, 255, 255))
        self.assertEqual(len(self.manager.score_popups), 1)

    def test_add_popup_respects_limit_of_ten(self):
        for _ in range(15):
            self.manager.add_popup(0, 0, 10, (255, 255, 255))
        self.assertLessEqual(len(self.manager.score_popups), 10, "Popup list must not exceed 10")

    def test_clear_popups_empties_list(self):
        for _ in range(5):
            self.manager.add_popup(0, 0, 10, (255, 255, 255))
        self.manager.clear_popups()
        self.assertEqual(len(self.manager.score_popups), 0)

    def test_update_popups_removes_expired(self):
        # Create a popup and advance time past its full lifetime
        self.manager.add_popup(0, 0, 10, (255, 255, 255))
        self.assertEqual(len(self.manager.score_popups), 1)
        self.manager.update_popups(10.0)  # well past any lifetime
        self.assertEqual(len(self.manager.score_popups), 0, "Expired popups should be removed")

    def test_update_popups_keeps_alive_ones(self):
        self.manager.add_popup(0, 0, 10, (255, 255, 255))
        self.manager.update_popups(0.05)  # tiny step — popup still alive
        self.assertEqual(len(self.manager.score_popups), 1)

    def test_start_new_level_clears_popups(self):
        self.manager.add_popup(0, 0, 10, (255, 255, 255))
        self.manager.start_new_level(2)
        self.assertEqual(len(self.manager.score_popups), 0)

    def test_start_new_level_resets_level_score(self):
        self.manager.add_score(500)
        self.manager.start_new_level(2)
        self.assertEqual(self.manager.level_score, 0)

    def test_start_new_level_preserves_current_score(self):
        self.manager.add_score(500)
        self.manager.start_new_level(2)
        self.assertEqual(self.manager.current_score, 500)


# ===========================================================================
# High score checking
# ===========================================================================

class TestHighScoreChecking(unittest.TestCase):
    """High score comparison and persistence."""

    def setUp(self):
        self.manager = _make_manager()

    def test_check_high_score_returns_true_when_new_record(self):
        self.manager.add_score(500)
        self.manager.level_score = 500
        with patch.object(self.manager, 'save_high_scores'):
            result = self.manager.check_high_score(1)
        self.assertTrue(result)

    def test_check_high_score_stores_record(self):
        self.manager.level_score = 500
        with patch.object(self.manager, 'save_high_scores'):
            self.manager.check_high_score(1)
        self.assertEqual(self.manager.get_level_high_score(1), 500)

    def test_check_high_score_returns_false_when_not_new_record(self):
        self.manager.high_scores["1"] = 1000  # existing record
        self.manager.level_score = 500
        with patch.object(self.manager, 'save_high_scores'):
            result = self.manager.check_high_score(1)
        self.assertFalse(result)

    def test_get_level_high_score_returns_zero_when_no_record(self):
        self.assertEqual(self.manager.get_level_high_score(99), 0)

    def test_check_overall_high_score_true_when_new(self):
        self.manager.current_score = 2000
        with patch.object(self.manager, 'save_high_scores'):
            result = self.manager.check_overall_high_score()
        self.assertTrue(result)

    def test_check_overall_high_score_updates_value(self):
        self.manager.current_score = 2000
        with patch.object(self.manager, 'save_high_scores'):
            self.manager.check_overall_high_score()
        self.assertEqual(self.manager.overall_high_score, 2000)

    def test_check_overall_high_score_false_when_not_new(self):
        self.manager.overall_high_score = 5000
        self.manager.current_score = 2000
        with patch.object(self.manager, 'save_high_scores'):
            result = self.manager.check_overall_high_score()
        self.assertFalse(result)


class TestHighScorePersistence(unittest.TestCase):
    """Round-trip save/load for high scores using a temporary directory."""

    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.manager = _make_manager()

    def _patch_home(self):
        """Return a context manager that redirects home to tmpdir."""
        return patch('entities.score_manager.os.path.expanduser', return_value=self.tmpdir)

    def test_save_load_roundtrip(self):
        self.manager.high_scores = {"1": 1000, "2": 500}
        self.manager.overall_high_score = 1500

        with self._patch_home():
            self.manager.save_high_scores()

        fresh = _make_manager()
        with self._patch_home():
            fresh.load_high_scores()

        self.assertEqual(fresh.high_scores.get("1"), 1000)
        self.assertEqual(fresh.high_scores.get("2"), 500)
        self.assertEqual(fresh.overall_high_score, 1500)

    def test_load_high_scores_defaults_when_no_file(self):
        # Point to temp dir (no file there)
        with self._patch_home():
            self.manager.load_high_scores()
        self.assertEqual(self.manager.high_scores, {})
        self.assertEqual(self.manager.overall_high_score, 0)

    def test_load_high_scores_handles_corrupted_file(self):
        scores_file = os.path.join(self.tmpdir, "pang_high_scores.json")
        with open(scores_file, 'w') as f:
            f.write("not valid json {{{{")

        with self._patch_home():
            self.manager.load_high_scores()

        self.assertEqual(self.manager.high_scores, {})
        self.assertEqual(self.manager.overall_high_score, 0)


# ===========================================================================
# Accuracy and statistics
# ===========================================================================

class TestAccuracy(unittest.TestCase):
    """Accuracy calculation based on rope hits and misses."""

    def setUp(self):
        self.manager = _make_manager()

    def test_accuracy_zero_when_no_shots(self):
        self.assertEqual(self.manager.calculate_accuracy(), 0.0)

    def test_accuracy_100_when_all_hits(self):
        self.manager._update_statistic("rope_hits", 10)
        self.assertAlmostEqual(self.manager.calculate_accuracy(), 100.0)

    def test_accuracy_zero_when_all_misses(self):
        self.manager._update_statistic("rope_misses", 5)
        self.assertAlmostEqual(self.manager.calculate_accuracy(), 0.0)

    def test_accuracy_50_when_half_hit(self):
        self.manager._update_statistic("rope_hits", 5)
        self.manager._update_statistic("rope_misses", 5)
        self.assertAlmostEqual(self.manager.calculate_accuracy(), 50.0)

    def test_get_accuracy_uses_total_shots_fired(self):
        self.manager._update_statistic("total_shots_fired", 4)
        self.manager._update_statistic("total_shots_hit", 1)
        accuracy = self.manager.get_accuracy()
        self.assertAlmostEqual(accuracy, 25.0)


class TestStatisticsTracking(unittest.TestCase):
    """Statistical event recording methods."""

    def setUp(self):
        self.manager = _make_manager()

    def test_add_rope_fired_increments_statistic(self):
        self.manager.add_rope_fired()
        self.assertEqual(self.manager.statistics.get("total_ropes_fired"), 1)

    def test_add_rope_hit_increments_statistic(self):
        self.manager.add_rope_hit()
        self.assertEqual(self.manager.statistics.get("rope_hits"), 1)

    def test_add_rope_miss_increments_statistic(self):
        self.manager.add_rope_miss()
        self.assertEqual(self.manager.statistics.get("rope_misses"), 1)

    def test_add_ball_destruction_increments_total(self):
        self.manager.add_ball_destruction(2)
        self.assertEqual(self.manager.statistics.get("total_balls_destroyed"), 1)

    def test_add_ball_destruction_increments_size_specific(self):
        self.manager.add_ball_destruction(3)
        self.assertEqual(self.manager.statistics.get("balls_destroyed_level_3"), 1)

    def test_record_ball_destroyed_increments(self):
        self.manager.record_ball_destroyed()
        self.assertEqual(self.manager.statistics.get("total_balls_destroyed"), 1)

    def test_record_powerup_collected_increments(self):
        self.manager.record_powerup_collected()
        self.assertEqual(self.manager.statistics.get("total_powerups_collected"), 1)

    def test_record_shot_fired_increments(self):
        self.manager.record_shot_fired()
        self.assertEqual(self.manager.statistics.get("total_shots_fired"), 1)

    def test_record_shot_hit_increments(self):
        self.manager.record_shot_hit()
        self.assertEqual(self.manager.statistics.get("total_shots_hit"), 1)

    def test_record_game_played_increments(self):
        self.manager.record_game_played()
        self.assertEqual(self.manager.statistics.get("games_played"), 1)

    def test_add_score_updates_total_points_earned(self):
        self.manager.add_score(200)
        self.assertEqual(self.manager.statistics.get("total_points_earned"), 200)

    def test_update_statistic_creates_key_if_missing(self):
        self.manager._update_statistic("new_key", 5)
        self.assertEqual(self.manager.statistics.get("new_key"), 5)

    def test_update_statistic_accumulates(self):
        self.manager._update_statistic("my_stat", 3)
        self.manager._update_statistic("my_stat", 7)
        self.assertEqual(self.manager.statistics.get("my_stat"), 10)


# ===========================================================================
# Combo system
# ===========================================================================

class TestComboSystem(unittest.TestCase):
    """Combo increment, timer, and expiry."""

    def setUp(self):
        self.manager = _make_manager()

    def test_combo_starts_at_one(self):
        self.assertEqual(self.manager.combo_multiplier, 1)

    def test_increment_combo_sets_multiplier_to_two(self):
        self.manager.increment_combo()
        self.assertEqual(self.manager.combo_multiplier, 2)

    def test_increment_combo_twice_gives_three(self):
        self.manager.increment_combo()
        self.manager.increment_combo()
        self.assertEqual(self.manager.combo_multiplier, 3)

    def test_combo_capped_at_max(self):
        for _ in range(100):
            self.manager.increment_combo()
        self.assertEqual(self.manager.combo_multiplier, CONFIG["MAX_COMBO_MULTIPLIER"])

    def test_increment_combo_sets_timer(self):
        self.manager.increment_combo()
        self.assertGreater(self.manager.combo_timer, 0.0)

    def test_update_combo_decrements_timer(self):
        self.manager.increment_combo()
        original_timer = self.manager.combo_timer
        self.manager.update_combo(0.5)
        self.assertLess(self.manager.combo_timer, original_timer)

    def test_update_combo_resets_multiplier_when_expired(self):
        self.manager.increment_combo()
        self.manager.update_combo(100.0)  # expire
        self.assertEqual(self.manager.combo_multiplier, 1)

    def test_update_combo_no_active_combo_stays_one(self):
        self.manager.update_combo(1.0)
        self.assertEqual(self.manager.combo_multiplier, 1)


# ===========================================================================
# Score validation
# ===========================================================================

class TestScoreValidation(unittest.TestCase):
    """validate_score and get_score_with_validation."""

    def setUp(self):
        self.manager = _make_manager()

    def test_zero_is_valid(self):
        self.assertTrue(self.manager.validate_score(0))

    def test_positive_is_valid(self):
        self.assertTrue(self.manager.validate_score(12345))

    def test_negative_is_invalid(self):
        self.assertFalse(self.manager.validate_score(-1))

    def test_max_boundary_is_valid(self):
        self.assertTrue(self.manager.validate_score(999999999))

    def test_over_max_is_invalid(self):
        self.assertFalse(self.manager.validate_score(1000000000))

    def test_get_score_returns_current_score_when_valid(self):
        self.manager.current_score = 500
        self.assertEqual(self.manager.get_score_with_validation(), 500)

    def test_get_score_resets_to_zero_when_invalid(self):
        self.manager.current_score = -999  # invalid
        result = self.manager.get_score_with_validation()
        self.assertEqual(result, 0)


if __name__ == '__main__':
    unittest.main()
