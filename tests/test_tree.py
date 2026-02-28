import pytest

from tree_game.tree import Node


def test_subtree_sum_and_find():
    root = Node(10)
    a = root.add_value_child(4)
    b = root.add_value_child(6)
    a.add_value_child(1)
    a.add_value_child(2)

    assert root.subtree_sum() == 23
    assert a.find(2) is not None
    assert root.find(100) is None


def test_merge():
    root = Node(0)
    a = root.add_value_child(5)
    b = root.add_value_child(7)
    merged = a.merge_with(b)

    # merged should not be a child of root yet
    assert merged.value == 12
    assert merged.subtree_sum() == 12
