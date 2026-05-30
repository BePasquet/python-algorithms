

def insertion_sort(elements: list[float]) -> list[float]:
    for i in range(1, len(elements)):
        element = elements[i]

        position = i - 1

        while position >= 0 and elements[position] > element:
            elements[position + 1] = elements[position]
            position -= 1

        elements[position + 1] = element

    return elements
