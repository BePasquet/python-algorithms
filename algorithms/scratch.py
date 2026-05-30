

from random import randint, choice, random


def generate(seed: int, period: int) -> int:
    result = (seed + 12549) % period
    return result


def generate_sequence(seed: int, period: int) -> list[int]:
    current = seed
    sequence = []

    while True:
        next = generate(current, period)

        if next in sequence:
            break
        else:
            sequence.append(next)
            current = next

    return sequence


def choose_random_values[T](elements: list[T]) -> list[T]:
    last_index = len(elements) - 1
    selected_indexes = []

    while len(selected_indexes) < 3:
        selection = randint(0, last_index)

        if selection not in selected_indexes:
            selected_indexes.append(selection)

    selected_indexes.sort()

    result = []

    for index in selected_indexes:
        element = elements[index]

        result.append(element)

    return result


def pick_random_key(dictionary: dict) -> str:
    keys = list(dictionary.keys())

    key = choice(keys)

    return key


def pick_element[T](elements: list[T]) -> T:
    count = len(elements)

    element_probability = 1 / count

    selected = random()

    for i in range(count):
        down_threshold = element_probability * i

        up_threshold = down_threshold + element_probability

        if selected >= down_threshold and selected < up_threshold:
            return elements[i]

    result = elements[count - 1]

    return result
