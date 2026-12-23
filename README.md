# python-practice

Exercises I'm working through while learning Python. The code here is practice and will be rough in places. Exercises are numbered in the order I did them.

## Layout

```
exercises/   one file per exercise: exNNN_short_name.py
tests/       pytest tests: test_exNNN_short_name.py
```

## Running

Needs [uv](https://docs.astral.sh/uv/).

```bash
uv sync                                  # set up the environment
uv run python -m exercises.ex001_fizzbuzz
uv run pytest                            # run all tests
uv run pytest -k fizzbuzz                # run one exercise's tests
```

## Exercises

| # | Exercise | Topic |
|---|----------|-------|
| 001 | [FizzBuzz](exercises/ex001_fizzbuzz.py) | control flow, modulo |
| 002 | [Count Vowels](exercises/ex002_count_vowels.py) | command structure