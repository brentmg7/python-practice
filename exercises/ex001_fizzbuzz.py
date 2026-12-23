"""Exercise 001: FizzBuzz.

For 1..n, return "Fizz" for multiples of 3, "Buzz" for multiples of 5,
"FizzBuzz" for multiples of both, and the number itself otherwise.
"""


def fizzbuzz(i: int) -> str:
    if i % 15 == 0:
        return "FizzBuzz"
    if i % 3 == 0:
        return "Fizz"
    if i % 5 == 0:
        return "Buzz"
    return str(i)


def main(n: int = 15) -> None:
    for i in range(1, n + 1):
        print(fizzbuzz(i))


if __name__ == "__main__":
    main()
