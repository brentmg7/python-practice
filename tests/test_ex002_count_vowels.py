from exercises.ex002_count_vowels import count_vowels


def test_basic():
    assert count_vowels("Hello World") == 3


def test_uppercase():
    assert count_vowels("AEIOU") == 5


def test_no_vowels():
    assert count_vowels("rhythm") == 0


def test_empty():
    assert count_vowels("") ==0