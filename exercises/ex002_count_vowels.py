"""Exercise 002: Count vowels.

Return how many vowels (a, e, i, o, u) are in a string, ignoring case."""



def count_vowels(text: str) -> int:
    count = 0
    for ch in text:
        if ch.lower() in "aeiou":
            count = count + 1
    return count



def main() -> None:
    print(count_vowels("Hello World")) # should print 3


if __name__ == "__main__":
    main()