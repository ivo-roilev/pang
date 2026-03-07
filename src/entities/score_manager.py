"""
Score Manager - Handles scoring events, combos, high scores, and statistics.
"""

import json
import os
import time
from typing import Dict, List, Optional, Tuple
from config import CONFIG


class ScorePopup:
    """Visual feedback for score events."""
    
    def __init__(self, x: float, y: float, points: int, color: Tuple[int, int, int]):
        self.x = x
        self.y = y
        self.points = points
        self.color = color
        
        # Dynamic text size and duration based on score value
        self.text_size = self._calculate_text_size(points)
        self.lifetime = self._calculate_lifetime(points)
        
        self.age = 0.0
        self.velocity_y = CONFIG["SCORE_POPUP_VELOCITY"]
        self.initial_y = y
        self.gravity = 200  # pixels/s² downward acceleration
        
        # Combo display properties
        self.show_combo = False
        self.combo_multiplier = 1
        
    def _calculate_text_size(self, points: int) -> int:
        """Calculate text size based on score value."""
        if points >= 1000:
            return 32  # Large text for big scores
        elif points >= 500:
            return 28  # Medium-large text
        elif points >= 200:
            return 24  # Medium text
        else:
            return 20  # Default small text
    
    def _calculate_lifetime(self, points: int) -> float:
        """Calculate display duration based on score value."""
        if points >= 1000:
            return 1.2  # Longer for big scores
        elif points >= 500:
            return 1.0  # Medium-long
        elif points >= 200:
            return 0.8  # Medium
        else:
            return 0.5  # Quick for small scores
        
    def update(self, delta_time: float) -> bool:
        """Update popup animation. Returns False when expired."""
        self.age += delta_time
        self.y += self.velocity_y * delta_time
        self.velocity_y += self.gravity * delta_time  # gravity effect
        
        # Fade out based on age
        return self.age < self.lifetime
    
    def get_alpha(self) -> float:
        """Get transparency based on age."""
        return max(0.0, 1.0 - (self.age / self.lifetime))
    
    def get_y_offset(self) -> float:
        """Get Y offset from initial position."""
        return self.y - self.initial_y
    
    def get_render_position(self) -> Tuple[float, float]:
        """Get the current render position."""
        return (self.x, self.y)


class ScoreManager:
    """Manages scoring, combos, high scores, and statistics."""
    
    def __init__(self):
        self.current_score = 0
        self.level_score = 0
        self.combo_multiplier = 1
        self.combo_timer = 0.0
        self.high_scores = {}  # level -> high_score
        self.overall_high_score = 0
        self.statistics = {}
        self.score_popups = []
        
        # Scoring configuration
        self.ball_base_scores = CONFIG["BALL_BASE_SCORES"]
        self.power_up_score = CONFIG["POWER_UP_SCORE"]
        self.bonus_power_up_score = CONFIG["BONUS_POWER_UP_SCORE"]
        self.level_completion_bonus = CONFIG["LEVEL_COMPLETION_BONUS"]
        self.combo_window = CONFIG["COMBO_WINDOW"]
        
        # Initialize storage
        self.load_high_scores()
        self.load_statistics()
    
    def add_score(self, points: int, x: float = None, y: float = None, color: Tuple[int, int, int] = CONFIG["SCORE_POPUP_COLOR"]) -> int:
        """Add points to current score with combo multiplier."""
        # Apply combo multiplier to score calculation
        final_points = points * self.combo_multiplier
        
        # Update scores
        self.current_score += final_points
        self.level_score += final_points
        
        # Create visual popup if position provided
        if x is not None and y is not None:
            # Include combo multiplier in popup if active
            popup_points = points
            if self.combo_multiplier > 1:
                # For combo popups, show the total with multiplier
                popup_points = final_points
                color = CONFIG["COMBO_POPUP_COLOR"]
            
            # Create popup with combo info
            popup = ScorePopup(x, y, popup_points, color)
            
            # Store combo multiplier for display
            popup.show_combo = self.combo_multiplier > 1
            popup.combo_multiplier = self.combo_multiplier
            
            self.score_popups.append(popup)
        
        # Update combo timer
        self.combo_timer = self.combo_window
        
        # Update statistics
        self._update_statistic("total_points_earned", final_points)
        
        return final_points
    
    def add_ball_score(self, ball_size_level: int, x: float, y: float) -> int:
        """Add score for ball destruction."""
        base_points = self.ball_base_scores.get(ball_size_level, 10)
        self.increment_combo()  # Start/increment combo
        return self.add_score(base_points, x, y, CONFIG["SCORE_POPUP_COLOR"])
    
    def add_power_up_score(self, power_up_type: str, x: float, y: float) -> int:
        """Add score for power-up collection."""
        self.increment_combo()  # Start/increment combo
        
        # Bonus score power-ups give extra points with special styling
        if power_up_type == "BONUS_SCORE":
            # Use special gold color for bonus score popups
            bonus_color = (255, 215, 0)  # Gold color
            return self.add_score(self.bonus_power_up_score, x, y, bonus_color)
        else:
            return self.add_score(self.power_up_score, x, y, CONFIG["COMBO_POPUP_COLOR"])
    
    def add_level_completion_bonus(self) -> int:
        """Add level completion bonus."""
        bonus_points = self.level_completion_bonus
        self.current_score += bonus_points
        self.level_score += bonus_points
        
        # Update statistics
        self._update_statistic("total_points_earned", bonus_points)
        
        return bonus_points
    
    def update_combo(self, delta_time: float):
        """Update combo system."""
        if self.combo_timer > 0:
            self.combo_timer -= delta_time
            if self.combo_timer <= 0:
                # Combo expired
                self.combo_multiplier = 1
                self.combo_timer = 0
        else:
            # No active combo
            self.combo_multiplier = 1
    
    def increment_combo(self):
        """Increment combo multiplier and update combo statistics."""
        if self.combo_timer <= 0:
            # Start new combo
            self.combo_multiplier = 2
        else:
            # Increment existing combo
            self.combo_multiplier = min(self.combo_multiplier + 1, CONFIG["MAX_COMBO_MULTIPLIER"])
        
        self.combo_timer = self.combo_window
        self._update_statistic("max_combo_achieved", self.combo_multiplier)
        self._update_statistic("total_combos_started", 1)
    
    def add_ball_destruction(self, ball_size_level: int):
        """Track ball destruction statistics."""
        self._update_statistic(f"balls_destroyed_level_{ball_size_level}", 1)
        self._update_statistic("total_balls_destroyed", 1)
    
    def add_power_up_collection(self, power_up_type):
        """Track power-up collection statistics."""
        self._update_statistic(f"power_ups_collected_{power_up_type.value}", 1)
        self._update_statistic("total_power_ups_collected", 1)
    
    def add_rope_fired(self):
        """Track rope firing statistics."""
        self._update_statistic("total_ropes_fired", 1)
    
    def add_level_completed(self, level: int):
        """Track level completion statistics."""
        self._update_statistic("levels_completed", 1)
        self._update_statistic("highest_level_reached", max(
            self.statistics.get("highest_level_reached", 0), level
        ))
    
    def add_rope_hit(self):
        """Track successful rope hit statistics."""
        self._update_statistic("rope_hits", 1)
    
    def add_rope_miss(self):
        """Track missed rope shot statistics."""
        self._update_statistic("rope_misses", 1)
    
    def calculate_accuracy(self) -> float:
        """Calculate rope firing accuracy as percentage."""
        hits = self.statistics.get("rope_hits", 0)
        misses = self.statistics.get("rope_misses", 0)
        total = hits + misses
        if total == 0:
            return 0.0
        return (hits / total) * 100.0
    
    def start_session(self):
        """Initialize session-based metrics tracking."""
        self.session_start_time = time.time()
        self.session_start_score = self.current_score
        self._update_statistic("total_sessions", 1)
    
    def end_session(self):
        """Finalize session-based metrics."""
        if hasattr(self, 'session_start_time'):
            session_duration = time.time() - self.session_start_time
            session_score_gained = self.current_score - self.session_start_score
            self._update_statistic("total_playtime", session_duration)
            self._update_statistic("session_score_gained", session_score_gained)
    
    def update_popups(self, delta_time: float):
        """Update score popups."""
        self.score_popups = [popup for popup in self.score_popups if popup.update(delta_time)]
    
    def add_popup(self, x: float, y: float, points: int, color: Tuple[int, int, int]):
        """Add a new score popup."""
        if len(self.score_popups) < 10:  # Limit to prevent clutter
            self.score_popups.append(ScorePopup(x, y, points, color))
    
    def clear_popups(self):
        """Clear all score popups."""
        self.score_popups.clear()
    
    def start_new_level(self, level: int):
        """Reset level-specific scoring for new level."""
        self.level_score = 0
        self.combo_multiplier = 1
        self.combo_timer = 0
        self.score_popups.clear()
    
    def check_high_score(self, level: int) -> bool:
        """Check if current score is a high score for this level."""
        current_high = self.high_scores.get(str(level), 0)
        if self.level_score > current_high:
            self.high_scores[str(level)] = self.level_score
            self.save_high_scores()
            return True
        return False
    
    def check_overall_high_score(self) -> bool:
        """Check if current score is overall high score."""
        if self.current_score > self.overall_high_score:
            self.overall_high_score = self.current_score
            self.save_high_scores()
            return True
        return False
    
    def get_level_high_score(self, level: int) -> int:
        """Get high score for specific level."""
        return self.high_scores.get(str(level), 0)
    
    def load_high_scores(self):
        """Load high scores from file."""
        scores_file = os.path.join(os.path.expanduser("~"), "pang_high_scores.json")
        try:
            if os.path.exists(scores_file):
                with open(scores_file, 'r') as f:
                    data = json.load(f)
                    self.high_scores = data.get("level_scores", {})
                    self.overall_high_score = data.get("overall_high_score", 0)
            else:
                # File doesn't exist, use defaults
                self.high_scores = {}
                self.overall_high_score = 0
        except json.JSONDecodeError as e:
            print(f"Warning: Corrupted high scores file: {e}")
            self.high_scores = {}
            self.overall_high_score = 0
        except Exception as e:
            print(f"Warning: Failed to load high scores: {e}")
            self.high_scores = {}
            self.overall_high_score = 0
    
    def save_high_scores(self):
        """Save high scores to file."""
        scores_file = os.path.join(os.path.expanduser("~"), "pang_high_scores.json")
        data = {
            "level_scores": self.high_scores,
            "overall_high_score": self.overall_high_score
        }
        try:
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(scores_file), exist_ok=True)
            
            with open(scores_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Warning: Failed to save high scores: {e}")
            pass
    
    def load_statistics(self):
        """Load statistics from file."""
        stats_file = os.path.join(os.path.expanduser("~"), "pang_statistics.json")
        try:
            if os.path.exists(stats_file):
                with open(stats_file, 'r') as f:
                    self.statistics = json.load(f)
            else:
                # File doesn't exist, use defaults
                self.statistics = {
                    "games_played": 0,
                    "total_balls_destroyed": 0,
                    "total_powerups_collected": 0,
                    "total_shots_fired": 0,
                    "total_shots_hit": 0,
                    "total_points_earned": 0,
                    "total_playtime": 0.0
                }
        except json.JSONDecodeError as e:
            print(f"Warning: Corrupted statistics file: {e}")
            self.statistics = {
                "games_played": 0,
                "total_balls_destroyed": 0,
                "total_powerups_collected": 0,
                "total_shots_fired": 0,
                "total_shots_hit": 0,
                "total_points_earned": 0,
                "total_playtime": 0.0
            }
        except Exception as e:
            print(f"Warning: Failed to load statistics: {e}")
            self.statistics = {
                "games_played": 0,
                "total_balls_destroyed": 0,
                "total_powerups_collected": 0,
                "total_shots_fired": 0,
                "total_shots_hit": 0,
                "total_points_earned": 0,
                "total_playtime": 0.0
            }
    
    def save_statistics(self):
        """Save statistics to file."""
        try:
            stats_file = os.path.join(os.path.expanduser("~"), "pang_statistics.json")
            with open(stats_file, 'w') as f:
                json.dump(self.statistics, f, indent=2)
        except Exception:
            # Silently fail if saving doesn't work
            pass
    
    def _update_statistic(self, key: str, value: int = 1):
        """Update a statistic value."""
        if key not in self.statistics:
            self.statistics[key] = 0
        self.statistics[key] += value
    
    def validate_score(self, score: int) -> bool:
        """Validate that a score is within reasonable bounds."""
        return 0 <= score <= 999999999  # Max 9,999,999 points
    
    def get_score_with_validation(self) -> int:
        """Get current score with validation."""
        if not self.validate_score(self.current_score):
            print(f"Warning: Invalid score detected: {self.current_score}")
            self.current_score = 0
        return self.current_score
    
    def record_ball_destroyed(self):
        """Record that a ball was destroyed."""
        self._update_statistic("total_balls_destroyed")
    
    def record_powerup_collected(self):
        """Record that a power-up was collected."""
        self._update_statistic("total_powerups_collected")
    
    def record_shot_fired(self):
        """Record that a shot was fired."""
        self._update_statistic("total_shots_fired")
    
    def record_shot_hit(self):
        """Record that a shot hit a ball."""
        self._update_statistic("total_shots_hit")
    
    def record_game_played(self):
        """Record that a game was played."""
        self._update_statistic("games_played")
    
    def get_accuracy(self) -> float:
        """Get shooting accuracy as percentage."""
        shots_fired = self.statistics.get("total_shots_fired", 0)
        shots_hit = self.statistics.get("total_shots_hit", 0)
        if shots_fired == 0:
            return 0.0
        return (shots_hit / shots_fired) * 100
    
    def reset_current_score(self):
        """Reset current score for new game."""
        self.current_score = 0
        self.level_score = 0
        self.combo_multiplier = 1
        self.combo_timer = 0
        self.score_popups.clear()
