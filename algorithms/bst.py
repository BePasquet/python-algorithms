from typing import Callable


class BSTNode[T]:
    key: float

    data: T | None

    left: BSTNode[T] | None

    right: BSTNode[T] | None

    def __init__(self,
                 key: float,
                 data: T,
                 left: BSTNode[T] | None = None,
                 right: BSTNode[T] | None = None
                 ) -> None:

        self.key = key
        self.data = data
        self.left = left
        self.right = right


class BST[T]:
    __root: BSTNode[T] | None = None

    def search(self, key: float) -> BSTNode[T] | None:
        result = search(key, self.__root)

        return result

    def insert(self, key: float, data: T) -> None:
        node = BSTNode(key, data)

        if self.__root is None:
            self.__root = node
        else:
            insert(self.__root, node)

    def delete(self, key: float) -> None:
        self.__root = delete(self.__root, key)

    def in_order_traversal(self, fn: Callable[[BSTNode[T]], None]) -> None:
        in_order_traversal(self.__root, fn)


def in_order_traversal[T](node: BSTNode[T] | None, fn: Callable[[BSTNode[T]], None]) -> None:
    if not node:
        return

    in_order_traversal(node.left, fn)

    fn(node)

    in_order_traversal(node.right, fn)


def delete[T= object](node: BSTNode[T] | None, key: float) -> BSTNode[T] | None:
    if node is None:
        return None

    if key < node.key:
        node.left = delete(node.left, key)

        return node

    if key > node.key:
        node.right = delete(node.right, key)

        return node

    if key == node.key:
        # when node right is none return subsequent left subtree or none
        if node.right is None:
            return node.left

        # when has right child replace node value and key by successor and attach remaining subtree to right
        # if single right node will simply switch value and remove it
        else:
            node.right = lift(node.right, node)
            return node


def lift[T = object](node: BSTNode[T], node_to_delete: BSTNode[T]) -> BSTNode[T] | None:
    if node.left is None:
        node_to_delete.key = node.key
        node_to_delete.data = node.data

        return node.right

    else:
        node.left = lift(node.left, node_to_delete)
        return node


def insert[T= object](node: BSTNode[T], new_node: BSTNode) -> None:
    if new_node.key < node.key:
        if node.left is None:
            node.left = new_node
        else:
            insert(node.left, new_node)
    else:
        if node.right is None:
            node.right = new_node
        else:
            insert(node.right, new_node)


def search[T = object](key: float, node: BSTNode[T] | None) -> BSTNode[T] | None:
    if node is None:
        return None

    if key == node.key:
        return node

    if key < node.key:
        return search(key, node.left)

    return search(key, node.right)
