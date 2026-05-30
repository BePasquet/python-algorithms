import random


def fisher_yates[T](elements: list[T]) -> None:
    last_index = len(elements) - 1

    for i in range(last_index):
        swap_index = random.randint(i, last_index)

        temp = elements[i]

        elements[i] = elements[swap_index]

        elements[swap_index] = temp
