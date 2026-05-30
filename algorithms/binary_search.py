
from math import floor
from .custom_types import number


def binary_search(elements: list[number], value: number) -> number | None:
    lower_bound = 0

    upper_bound = len(elements) - 1

    while lower_bound <= upper_bound:
        mid = (lower_bound + upper_bound) / 2

        mid_index = floor(mid)

        element = elements[mid_index]

        if element == value:
            return mid_index

        if value < element:
            upper_bound = mid_index - 1
        else:
            lower_bound = mid_index + 1

    return None
