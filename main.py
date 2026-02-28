"""Entrypoint for the Number Battle Tree Game simulation."""

from tree_game.game import NumberBattleGame
from tree_game.tree import Node


def demo() -> None:
    game = NumberBattleGame()
    # build a small example tree
    a = game.add_number(game.root, 5)
    b = game.add_number(game.root, 3)
    game.add_number(a, 2)
    game.add_number(a, 7)

    print("root subtree sum", game.query_subtree())
    print("subtree at a sum", game.query_subtree(a))

    merged = game.merge_nodes(a, b)
    print("after merge, root subtree sum", game.query_subtree())
    print("merged node value", merged.value)


if __name__ == "__main__":
    demo()
