#!/usr/bin/env python3
"""
Simple test to verify the scoring system functionality.
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from entities.score_manager import ScoreManager
from entities.level_manager import LevelManager

def test_scoring_system():
    """Test basic scoring functionality."""
    print("Testing Scoring System...")
    
    # Initialize components
    score_manager = ScoreManager()
    level_manager = LevelManager()
    
    # Test basic scoring
    print(f"Initial score: {score_manager.current_score}")
    
    # Add ball score
    points = score_manager.add_ball_score(3, 400, 300)
    print(f"Added ball score (level 3): {points}, Total: {score_manager.current_score}")
    
    # Add power-up score — non-BONUS types now award 0 points (gameplay advantage, not scoring)
    points = score_manager.add_power_up_score("MULTI_ROPE", 400, 300)
    print(f"Added power-up score (MULTI_ROPE, should be 0): {points}, Total: {score_manager.current_score}")
    
    # Test combo system
    score_manager.increment_combo()
    points = score_manager.add_ball_score(2, 400, 300)
    print(f"Added ball score with combo: {points}, Total: {score_manager.current_score}")
    print(f"Combo multiplier: {score_manager.combo_multiplier}")
    
    # Test bonus score power-up (should award 1000)
    points = score_manager.add_power_up_score("BONUS_SCORE", 400, 300)
    print(f"Added bonus score power-up (should be 1000): {points}, Total: {score_manager.current_score}")
    
    # Test level completion bonus
    bonus = score_manager.add_level_completion_bonus()
    print(f"Level completion bonus: {bonus}, Total: {score_manager.current_score}")
    
    # Test statistics
    print(f"Games played: {score_manager.statistics.get('games_played', 0)}")
    print(f"Total balls destroyed: {score_manager.statistics.get('total_balls_destroyed', 0)}")
    print(f"Total power-ups collected: {score_manager.statistics.get('total_powerups_collected', 0)}")
    print(f"Max combo: {score_manager.statistics.get('max_combo_achieved', 1)}")
    
    # Test popup system
    print(f"Active popups: {len(score_manager.score_popups)}")
    
    # Update popups
    score_manager.update_popups(0.1)
    print(f"Active popups after update: {len(score_manager.score_popups)}")
    
    print("Scoring system test completed successfully!")

if __name__ == "__main__":
    test_scoring_system()
