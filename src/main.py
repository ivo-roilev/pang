#!/usr/bin/env python3
"""
Pang Game - Phase 3: Rope & Ball-Rope Interaction
Entry point for the game.
"""

import sys
import os

# Add src directory to Python path for imports
sys.path.insert(0, os.path.dirname(__file__))

from game import Game


def main():
    """Initialize and run the game."""
    game = Game()
    game.init()
    game.start()


if __name__ == "__main__":
    main()
