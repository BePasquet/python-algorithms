from typing import Literal, cast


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

    def _search(self, key: float) -> RedBlackTreeNode[T] | None:
        current_node = self._root

        while current_node:
            if current_node.key == key:
                return current_node

            if key <= current_node.key:
                current_node = current_node.left
            else:
                current_node = current_node.right

        return None

    def _replace_with_successor(self, node: RedBlackTreeNode[T]):
        successor = node.right

        if not successor:
            raise Exception(
                f"When replacing with successor there must be a right child"
            )

        if not successor.left:
            node.key = successor.key
            node.data = successor.data
            node.right = successor.right

            if successor.right:
                successor.right.parent = node

            return successor

        while successor.left:
            successor = successor.left

        assert successor.parent

        if successor.right:
            successor.parent.left = successor.right
            successor.right.parent = successor.parent
        else:
            successor.parent.left = None

        successor.parent = None

        node.key = successor.key

        node.data = successor.data

        return successor

    def _rebalance_delete(self, node: RedBlackTreeNode[T]):
        pass

        # • Case A (the deleted node has no children): We simply remove the node
        # from the tree, without the need for any further action.
        # • Case B (the deleted node has only one child): We change the parent of the
        # deleted node so that its child is no longer the deleted node, but instead
        # the deleted node’s own child.
        # • Case C (the deleted node has two children, and the successor node is the
        # deleted node’s right child): We change the parent of the deleted node so
        # that its child is no longer the deleted node, but instead the successor
        # node. In this case, the successor node is the deleted node’s right child.
        # • Case D (the deleted node has two children, and the successor node is not
        # the deleted node’s right child): We take the successor node’s value and
        # use that value to overwrite the deleted node’s value. We then delete the
        # successor node from the tree in the following way: if the successor node
        # has a right child, we modify the successor node’s parent so that its left
        # child is now the successor node’s right child. If the successor node does
        # not have a right child, then the successor node’s left child can simply
        # point to None.

    def delete(self, key: float) -> RedBlackTreeNode[T] | None:
        node_to_delete = self._search(key)

        if not node_to_delete:
            return

        node_to_fix: RedBlackTreeNode[T] | None = None

        parent_from_node_to_fix: RedBlackTreeNode[T] | None = None

        if node_to_delete.left and node_to_delete.right:
            deleted_node = self._replace_with_successor(node_to_delete)

            node_to_fix = deleted_node.right

            parent_from_node_to_fix = deleted_node.parent

            deleted_color = deleted_node.color
        else:
            deleted_color = node_to_delete.color

            node_to_fix = node_to_delete.left or node_to_delete.right

            parent_from_node_to_fix = node_to_delete.parent

            if not node_to_delete.parent:
                self._root = node_to_fix

                if node_to_fix:
                    node_to_fix.parent = None

            else:
                if node_to_delete.parent.left == node_to_delete:
                    node_to_delete.parent.left = node_to_fix
                else:
                    node_to_delete.parent.right = node_to_fix

            if node_to_fix:
                node_to_fix.parent = node_to_delete.parent

        if deleted_color == 'black':
            if not node_to_fix:
                phantom = RedBlackTreeNode(-1, cast(T, {}), 'black')
                phantom.parent = parent_from_node_to_fix
                node_to_fix = phantom

            self._rebalance_delete(node_to_fix)

        return node_to_delete
