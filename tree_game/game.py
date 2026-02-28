from __future__ import annotations

from typing import List, Optional

from .tree import Node


class NumberBattleGame:
    """Manages a simple tree-based number battle game.

    The game maintains a root node and allows players to add nodes, merge
    existing nodes, and query subtree sums. This class is currently a stub to
    illustrate how game-specific rules could be layered atop the tree
    structure.
    """

    def __init__(self) -> None:
        # we're using a single-rooted tree for simplicity
        self.root: Node = Node(0)

    def add_number(self, parent: Node, value: int) -> Node:
        """Add a new node with the specified value under the given parent."""
        return parent.add_value_child(value)

    def merge_nodes(self, first: Node, second: Node) -> Node:
        """Merge two existing nodes and attach the result under their common parent.

        Both nodes must share the same parent, otherwise an error is raised.
        """
        if first.parent is None or second.parent is None:
            raise ValueError("Both nodes must have a parent to merge.")
        if first.parent is not second.parent:
            raise ValueError("Nodes to merge must share the same parent.")

        merged = first.merge_with(second)
        # attach merged to parent
        first.parent.add_child(merged)
        return merged

    def query_subtree(self, node: Optional[Node] = None) -> int:
        """Get sum of a subtree; defaults to root."""
        if node is None:
            node = self.root
        return node.subtree_sum()
