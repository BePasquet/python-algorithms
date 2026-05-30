def merge_sorted_lists(xs: list[float], ys: list[float]) -> list[float]:
    results = []

    left_pointer = 0

    right_pointer = 0

    left_count = len(xs)

    right_count = len(ys)

    while left_pointer < left_count and right_pointer < right_count:
        left_value = xs[left_pointer]

        right_value = ys[right_pointer]

        if left_value <= right_value:
            results.append(left_value)

            left_pointer += 1

        else:
            results.append(right_value)

            right_pointer += 1

    for i_xs in range(left_pointer, left_count):
        results.append(xs[i_xs])

    for i_ys in range(right_pointer, right_count):
        results.append(ys[i_ys])

    return results


def merge_sorted_list(left_copy: list[float], right_copy: list[float], elements: list[float]) -> None:
    left_pointer = 0
    right_pointer = 0
    elements_pointer = 0

    left_count = len(left_copy)
    right_count = len(right_copy)

    while left_pointer < left_count and right_pointer < right_count:
        left_element = left_copy[left_pointer]
        right_element = right_copy[right_pointer]

        if left_element <= right_element:
            elements[elements_pointer] = left_element
            left_pointer += 1

        else:
            elements[elements_pointer] = right_element
            right_pointer += 1

        elements_pointer += 1

    if left_pointer < left_count:
        elements[elements_pointer:] = left_copy[left_pointer:]

    if right_pointer < right_count:
        elements[elements_pointer:] = right_copy[right_pointer:]


def merge_sort(elements: list[float]) -> list[float]:
    if len(elements) <= 1:
        return elements

    mid_point = len(elements) // 2

    left = elements[:mid_point]

    right = elements[mid_point:]

    left_sorted = merge_sort(left)

    right_sorted = merge_sort(right)

    merge_sorted_list(left_sorted, right_sorted, elements)

    return elements
