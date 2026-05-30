from .custom_types import number


def selection_sort(elements: list[number]) -> list[number]:
    elements_num = len(elements)

    for i in range(elements_num - 1):
        lowest_index = i

        for j in range(i + 1, elements_num):
            if elements[j] < elements[lowest_index]:
                lowest_index = j

        if i != lowest_index:
            temp = elements[i]
            elements[i] = elements[lowest_index]
            elements[lowest_index] = temp

    return elements
