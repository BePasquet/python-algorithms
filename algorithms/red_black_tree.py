from typing import Literal


class RedBlackTreeNode[T]:
    def __init__(self, key: float, data: T, color: Literal['red', 'black']) -> None:
        self.key = key

        self.data = data

        self.color = color

        self.parent: RedBlackTreeNode[T] | None = None

        self.left: RedBlackTreeNode[T] | None = None

        self.right: RedBlackTreeNode[T] | None = None


class RedBlackTree[T]:

    def __init__(self, root: RedBlackTreeNode[T] | None = None) -> None:
        self._root = root

    def _rotate_counter_clock_wise(self, parent: RedBlackTreeNode[T]) -> None:
        if not parent.right:
            raise Exception(
                f"Can't rotate counter clockwise if there isn't a right child"
            )

        right_child = parent.right

        # cross over
        parent.right = right_child.left

        if parent.right:
            parent.right.parent = parent

        # parent rearrangement
        right_child.parent = parent.parent

        if not right_child.parent:
            self._root = right_child

        elif right_child.parent.left == parent:
            right_child.parent.left = right_child

        else:
            right_child.parent.right = right_child

        # rotation
        right_child.left = parent

        parent.parent = right_child

    def _rotate_clock_wise(self, parent: RedBlackTreeNode[T]) -> None:
        if not parent.left:
            raise Exception(
                f"Can't rotate clockwise if there isn't a left child"
            )

        left_child = parent.left

        # cross over
        parent.left = left_child.right

        if parent.left:
            parent.left.parent = parent

        # parent rearrangement
        left_child.parent = parent.parent

        if not left_child.parent:
            self._root = left_child

        elif left_child.parent.left == parent:
            left_child.parent.left = left_child

        else:
            left_child.parent.right = left_child

        # rotation
        left_child.right = parent

        parent.parent = left_child

    def _find_uncle(self, node: RedBlackTreeNode[T]) -> RedBlackTreeNode[T] | None:
        if not node.parent or not node.parent.parent:
            raise Exception(
                "Can't find uncle when parent or grandparent doesn't exist"
            )

        grand_parent = node.parent.parent

        if grand_parent.right == node.parent:
            return grand_parent.left

        return grand_parent.right

    def _rebalance(self, node: RedBlackTreeNode[T]) -> None:
        current_node = node

        while current_node.parent and current_node.color == 'red' and current_node.parent.color == 'red':

            # parent root case
            if current_node.parent == self._root:
                current_node.parent.color = 'black'
                return

            grand_parent = current_node.parent.parent

            assert grand_parent

            uncle = self._find_uncle(current_node)

            if uncle and uncle.color == 'red':
                uncle.color = 'black'

                current_node.parent.color = 'black'

                grand_parent.color = 'red'

                current_node = grand_parent
            # non existence or black uncle case
            else:
                is_left_oriented = grand_parent.left == current_node.parent and current_node.parent.left == current_node

                is_right_oriented = grand_parent.right == current_node.parent and current_node.parent.right == current_node

                if not is_left_oriented and not is_right_oriented:
                    parent = current_node.parent

                    if current_node.parent.left == current_node:
                        self._rotate_clock_wise(current_node.parent)
                    else:
                        self._rotate_counter_clock_wise(current_node.parent)

                    current_node = parent

                if not current_node.parent:
                    raise Exception("Node parent doesn't exist")

                new_grandparent = current_node.parent.parent

                if not new_grandparent:
                    raise Exception("Node grandparent doesn't exist")

                current_node.parent.color = 'black'

                new_grandparent.color = 'red'

                if new_grandparent.left == current_node.parent:
                    self._rotate_clock_wise(new_grandparent)
                else:
                    self._rotate_counter_clock_wise(
                        new_grandparent
                    )

                current_node = new_grandparent

    def insert(self, key: float, data: T) -> None:
        node = RedBlackTreeNode(key, data, 'red')

        if not self._root:
            self._root = node

            return

        current = self._root

        while current:

            if key <= current.key:
                if not current.left:
                    current.left = node
                    node.parent = current
                    current = None

                else:
                    current = current.left
            else:
                if not current.right:
                    current.right = node
                    node.parent = current
                    current = None
                else:
                    current = current.right

        self._rebalance(node)

        self._root.color = 'black'
