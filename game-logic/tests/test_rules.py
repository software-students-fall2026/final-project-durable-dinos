"""Tests for the game rules"""

import copy
import pytest

import config
import rules
from rules import GameError


# Helper function so you don't have to continuously build new states
# **changes allows for packing extra args into a dict
def state_with(plot=None, row=0, col=0, **changes):
    """Build a new game, then change one plot and/or top-level fields"""
    state = rules.new_game()
    state.update(changes)  # .update() modifies the dict in place
    if plot is not None:
        state["plots"][row][col].update(plot)
    return state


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


def test_plant_success():
    """Planting starts a crop at growth 0 and spends energy and coins"""
    state = state_with()
    new_state = rules.plant(state, 1, 2)
    assert new_state["plots"][1][2]["crop"] == 0
    assert new_state["energy"] == state["energy"] - config.PLANT_ENERGY
    assert new_state["coins"] == state["coins"] - config.PLANT_COINS


def test_plant_does_not_change_the_original_state():
    """Actions return a new state and leave the old one alone"""
    state = state_with()
    before = copy.deepcopy(state)
    rules.plant(state, 0, 0)
    assert state == before


def test_plant_on_previously_planted_plot():
    """A plot with a crop can't be planted again, even a new crop at 0"""
    state = state_with({"crop": 0})
    with pytest.raises(GameError, match="already has a crop"):
        rules.plant(state, 0, 0)


def test_plant_on_plot_with_bug():
    """A bug has to be swatted before planting"""
    state = state_with({"bug": True})
    with pytest.raises(GameError, match="Swat the bug"):
        rules.plant(state, 0, 0)


def test_plant_without_energy():
    """Planting needs energy"""
    state = state_with(energy=config.PLANT_ENERGY - 1)
    with pytest.raises(GameError, match="Not enough energy"):
        rules.plant(state, 0, 0)


def test_plant_without_coins():
    """Planting needs coins"""
    state = state_with(coins=config.PLANT_COINS - 1)
    with pytest.raises(GameError, match="Not enough coins"):
        rules.plant(state, 0, 0)


def test_harvest_success():
    """Harvesting a ripe crop clears the plot and pays out coins and score"""
    state = state_with({"crop": config.RIPE_GROWTH})
    new_state = rules.harvest(state, 0, 0)
    assert new_state["plots"][0][0]["crop"] is None
    assert new_state["energy"] == state["energy"] - config.HARVEST_ENERGY
    assert new_state["coins"] == state["coins"] + config.HARVEST_COINS
    assert new_state["score"] == state["score"] + config.HARVEST_SCORE


def test_harvest_ripe_crop_with_bug():
    """A bug stops a harvest"""
    state = state_with({"crop": config.RIPE_GROWTH, "bug": True})
    with pytest.raises(GameError, match="Swat the bug"):
        rules.harvest(state, 0, 0)


def test_harvest_unripe_crop():
    """A crop that hasn't reached full growth can't be harvested"""
    state = state_with({"crop": config.RIPE_GROWTH - 1})
    with pytest.raises(GameError, match="isn't ripe"):
        rules.harvest(state, 0, 0)


def test_harvest_empty_plot():
    """There's nothing to harvest on an empty plot"""
    with pytest.raises(GameError, match="nothing to harvest"):
        rules.harvest(state_with(), 0, 0)


def test_harvest_without_energy():
    """Harvesting needs energy"""
    state = state_with({"crop": config.RIPE_GROWTH}, energy=0)
    with pytest.raises(GameError, match="Not enough energy"):
        rules.harvest(state, 0, 0)
