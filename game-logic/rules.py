"""Game rules as plain functions, Python only

Every action takes the game state (a dict) and returns a NEW state, leaving the
original untouched. Invalid actions raise GameError and change nothing

State layout (one game):
    player, day, energy, max_energy, coins, score, status ("active"/"finished"),
    plots: a 2D list indexed [row][col] of {"crop": None or 0,1,2,3, "bug": bool}
"""

import config


class GameError(Exception):
    """Raised when an action isn't allowed. This becomes a 400 to routes"""


def new_game():
    """Return a fresh game state"""
    return {
        "player": None,  # 3-letter initials, only entered when the season ends
        "day": 1,
        "energy": config.START_ENERGY,
        "max_energy": config.START_ENERGY,
        "coins": config.START_COINS,
        "score": config.START_SCORE,
        "status": "active",
        # Nested for loops create the rows then cols of the plot grid, initialized to starting variables
        # _ is a throwaway variable, as you don't need to track the index of the loop at all
        "plots": [
            [{"crop": None, "bug": False} for _ in range(config.GRID_START)]
            for _ in range(config.GRID_START)
        ],
    }
