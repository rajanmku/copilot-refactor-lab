import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 3, 1, 2, 1], [1, 1, 2, 3, 3]),
        ([], []),
        ([42], [42]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_does_not_modify_input():
    values = [3, 1, 2]

    bubble_sort(values)

    assert values == [3, 1, 2]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([1, -2, 3], 14),
        ([], 0),
        ((4,), 16),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_generator():
    numbers = (number for number in range(4))

    assert sum_of_squares(numbers) == 14
