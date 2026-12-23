import pytest

from exercises.ex001_fizzbuzz import fizzbuzz


@pytest.mark.parametrize(
    ("i", "expected"),
    [(1, "1"), (3, "Fizz"), (5, "Buzz"), (15, "FizzBuzz"), (30, "FizzBuzz"), (7, "7")],
)
def test_fizzbuzz(i, expected):
    assert fizzbuzz(i) == expected
