class Queue[T]:
    def __init__(self) -> None:
        self.data = []
        self.size = 0

    def enqueue(self, element: T) -> None:
        self.data.append(element)
        self.size += 1

    def dequeue(self) -> T | None:
        if not self.data:
            return None

        result = self.data.pop(0)

        self.size -= 1

        return result

    def read(self) -> T | None:
        if not self.data:
            return None

        result = self.data[0]

        return result
