from .custom_types import number


def bubble_sort(elements: list[number]) -> list[number]:
    # keeps of the rightmost index that has not yet been sorted
    unsorted_until_index = len(elements) - 1

    # flag to see if there has been a swap
    # not swapping means the array is sorted
    sorted = False

    while not sorted:
        # sets the swap to true so if there is no swap
        # then next iteration of the while loop will exit
        sorted = True

        # does not include the last unsorted index but go over all unsorted element
        # the last unsorted element that is in the unsorted until index is access through i + 1
        # and to avoid going over elements that has been already sorted
        for i in range(unsorted_until_index):

            # is left hand side element bigger than right hand side
            if elements[i] > elements[i + 1]:
                # temporary copy to avoid overwriting
                copy = elements[i]

                elements[i] = elements[i + 1]

                elements[i + 1] = copy

                # swap has been performed so still not sorted
                sorted = False

        # moves last unsorted index to avoid going over already sorted elements
        # each iteration will bubble highest element to the unsorted index
        unsorted_until_index -= 1

    return elements
