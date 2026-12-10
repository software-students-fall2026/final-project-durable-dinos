"""Checks for the game configuration"""

import config


def test_grid_sizes_are_consistent():
    """The starting grid fits inside the maximum grid"""
    assert 1 <= config.GRID_START <= config.GRID_MAX


def test_expand_costs_cover_every_larger_grid():
    """Every grid size above the start has an expansion price"""
    for size in range(config.GRID_START + 1, config.GRID_MAX + 1):
        assert size in config.EXPAND_COSTS
