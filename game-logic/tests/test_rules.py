"""Tests for the game rules"""

import config
import rules


def test_new_game_starting_values():
    """A new game starts with the values from config"""
    state = rules.new_game()
    assert state["day"] == 1
    assert state["energy"] == config.START_ENERGY
    assert state["max_energy"] == config.START_ENERGY
    assert state["coins"] == config.START_COINS
    assert state["score"] == config.START_SCORE
    assert state["status"] == "active"
    assert state["player"] is None


def test_new_game_grid_is_empty():
    """The starting grid is the right size, with no crops or bugs"""
    plots = rules.new_game()["plots"]
    assert len(plots) == config.GRID_START
    for row in plots:
        assert len(row) == config.GRID_START
        for plot in row:
            assert plot == {"crop": None, "bug": False}


def test_new_game_plots_are_independent():
    """Changing one plot saves the change, but doesn't change the others"""
    plots = rules.new_game()["plots"]
    plots[0][0]["crop"] = 1
    assert plots[0][0]["crop"] == 1
    assert plots[0][0]["bug"] is False
    assert plots[0][1]["crop"] is None
    assert plots[1][0]["crop"] is None
