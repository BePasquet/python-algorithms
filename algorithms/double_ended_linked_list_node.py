class DoubleEndedLinkedListNode[T]:
    def __init__(self, data: T) -> None:
        self.data = data

        self.prev: DoubleEndedLinkedListNode[T] | None = None

        self.next: DoubleEndedLinkedListNode[T] | None = None
