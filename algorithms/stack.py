
class Stack[T]:
    def __init__(self) -> None:
        self.data: list[T] = []

    def push(self, element: T) -> None:
        self.data.append(element)

    def pop(self) -> T | None:
        if not self.data:
            return None

        result = self.data.pop()

        return result

    def read(self) -> T | None:
        if not self.data:
            return None

        result = self.data[-1]

        return result
