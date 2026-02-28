from __future__ import annotations

from typing import List, Optional


class Node:
    """Represents a node in the number tree.

    Each node holds an integer value and may have zero or more children.
    The node tracks its parent to facilitate operations such as merging and
    subtree queries.
    """

    def __init__(self, value: int, parent: Optional[Node] = None) -> None:
        self.value: int = value
        self.children: List[Node] = []
        self.parent: Optional[Node] = parent

    def add_child(self, child: Node) -> None:
        """Attach an existing node as a child of this node."""
        child.parent = self
        self.children.append(child)

    def add_value_child(self, value: int) -> Node:
        """Create a new child node with a given value and attach it."""
        child = Node(value, parent=self)
        self.children.append(child)
        return child

    def merge_with(self, other: Node) -> Node:
        """Merge this node with another node.

        The operation creates a new node whose value is the sum of both nodes,
        and whose children are the concatenation of the two sets of children. The
        original nodes are detached from their parents.

        Returns:
            Node: the new merged node.
        """
        merged = Node(self.value + other.value)
        # adopt children
        for c in self.children:
            merged.add_child(c)
        for c in other.children:
            merged.add_child(c)

        # detach originals from their parents
        if self.parent:
            self.parent.children.remove(self)
        if other.parent:
            other.parent.children.remove(other)

        return merged

    def subtree_sum(self) -> int:
        """Return the sum of values for this node and all descendants."""
        total = self.value
        for c in self.children:
            total += c.subtree_sum()
        return total

    def find(self, value: int) -> Optional[Node]:
        """Search for the first node with the given value in the subtree."""
        if self.value == value:
            return self
        for c in self.children:
            found = c.find(value)
            if found:
                return found
        return None
