from double_ended_linked_list_node import DoubleEndedLinkedListNode


class DoubleEndedLinkedList[T]:
    def __init__(self) -> None:
        self.head: DoubleEndedLinkedListNode[T] | None = None

        self.tail: DoubleEndedLinkedListNode[T] | None = None

    def append(self, data: T) -> DoubleEndedLinkedListNode[T]:
        node = DoubleEndedLinkedListNode(data)

        if not self.head or not self.tail:
            self.head = node
            self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

        return node

    def insert_head(self, data: T) -> DoubleEndedLinkedListNode[T]:
        node = DoubleEndedLinkedListNode(data)

        if not self.head:
            self.head = node
            self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node

        return node

    def pop_head(self) -> DoubleEndedLinkedListNode[T] | None:

        if not self.head:
            return None

        node = self.head

        if not self.head.next:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None

        return node

    def pop_tail(self) -> DoubleEndedLinkedListNode[T] | None:

        if not self.tail:
            return None

        node = self.tail

        if not self.tail.prev:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None

        return node

    def move_to_head(self, node: DoubleEndedLinkedListNode[T]) -> None:
        if self.head == node:
            return

        is_tail = not node.next

        if is_tail:
            self.tail = node.prev

            if self.tail:
                self.tail.next = None
        else:
            if node.prev:
                node.prev.next = node.next

            if node.next:
                node.next.prev = node.prev

        node.next = self.head

        if node.next:
            node.next.prev = node

        node.prev = None

        self.head = node

    def pop_index(self, index: int) -> DoubleEndedLinkedListNode[T]:
        if index <= 0:
            head = self.pop_head()

            assert head

            return head

        if not self.head:
            raise Exception(f"Range error list is empty")

        current_node = self.head

        for i in range(index):
            if not current_node.next:
                raise Exception(f"Range error index: {i} doesn't exist")

            current_node = current_node.next

        if not current_node.next:
            tail = self.pop_tail()

            assert tail

            return tail

        assert current_node.prev

        current_node.prev.next = current_node.next

        current_node.next.prev = current_node.prev

        return current_node
