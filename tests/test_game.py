import pytest

from tree_game.game import NumberBattleGame
from tree_game.tree import Node


def test_add_and_query():
    game = NumberBattleGame()
    a = game.add_number(game.root, 5)
    game.add_number(a, 3)
    assert game.query_subtree() == 8
    assert game.query_subtree(a) == 8


def test_merge_nodes():
    game = NumberBattleGame()
    a = game.add_number(game.root, 2)
    b = game.add_number(game.root, 4)
    merged = game.merge_nodes(a, b)
    assert merged.value == 6
    assert game.query_subtree() == 6
