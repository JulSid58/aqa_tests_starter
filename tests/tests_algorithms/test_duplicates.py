import pytest

from algorithms.duplicates import (
    has_duplicate_slow,
    has_duplicate,
    has_duplicate_set,
)


@pytest.mark.parametrize("check", [
    has_duplicate_slow,
    has_duplicate,
    has_duplicate_set,
])
@pytest.mark.parametrize("numbers, expected", [
    ([], False),
    ([5], False),
    ([1, 2, 3], False),
    ([4, 4, 4], True),
    ([7, 7, 2], True),
    ([4, 8, 2, 8], True),
    ([0, -1, 0], True),
])
def test_has_duplicate(check, numbers, expected):
    assert check(numbers) is expected


from algorithms.duplicates import duplicate_ids


@pytest.mark.parametrize("numbers, expected", [
    ([], []),
    ([5], []),
    ([1, 2, 3], []),
    ([7, 3, 3, 7, 7, 9], [7, 3]),
    ([4, 4, 4], [4]),
    ([1, 2, 2, 1], [1, 2]),
    ([0, -1, 0, -1], [0, -1]),
    ([5, 5], [5]),
])
def test_duplicate_ids(numbers, expected):
    assert duplicate_ids(numbers) == expected
