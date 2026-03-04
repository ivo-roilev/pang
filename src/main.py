#!/usr/bin/env python3
"""
Pang Game - Phase 1: Core Canvas & Player
Entry point for the game.
"""

from game import Game


def main():
    """Initialize and run the game."""
    game = Game()
    game.init()
    game.start()


if __name__ == "__main__":
    main()
