"""Small examples of sorting and numeric operations."""


def bubble_sort(values):
    """Sort a list of comparable values using bubble sort.

    Args:
        values: The list to sort.

    Returns:
        A sorted copy of the input list.
    """
    result = values.copy()

    for end in range(len(result) - 1, 0, -1):
        swapped = False

        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True

        if not swapped:
            break

    return result


def sum_of_squares(numbers):
    """Return the sum of the squares of all numbers in an iterable.

    Args:
        numbers: The iterable of numbers.

    Returns:
        The sum of the squares of the numbers in the input iterable.
    """
    return sum(number**2 for number in numbers)


