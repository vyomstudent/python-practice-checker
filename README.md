# Python Practice Checker

[![tests](https://github.com/vyomstudent/python-practice-checker/actions/workflows/tests.yml/badge.svg)](https://github.com/vyomstudent/python-practice-checker/actions/workflows/tests.yml)

When you are learning Python, "it doesn't work" is the hardest part.
This small tool runs your function on a few test cases and tells you, in
plain words, which ones failed and what to look at next.

![The checker finding bugs in one solution, then passing the fixed one](images/demo.gif)

## Try it

You only need Python 3.9 or newer. There is nothing to install.

```bash
git clone https://github.com/vyomstudent/python-practice-checker.git
cd python-practice-checker
python checker.py is_palindrome examples/palindrome_bug.py
```

On some computers the command is `python3` or `py` instead of `python`.

## Check your own code

1. Pick a problem from the table.
2. Write the function in a new file, for example `my_gcd.py`.
3. Run `python checker.py gcd my_gcd.py`.

| Problem | Write this function | It should return |
| --- | --- | --- |
| `is_leap_year` | `is_leap_year(year)` | `True` for a leap year, otherwise `False` |
| `count_vowels` | `count_vowels(word)` | how many letters are a, e, i, o or u |
| `largest` | `largest(numbers)` | the biggest number in a list |
| `gcd` | `gcd(a, b)` | the greatest common divisor |
| `is_palindrome` | `is_palindrome(text)` | `True` if it reads the same backwards, ignoring capitals and spaces |
| `fibonacci` | `fibonacci(n)` | a list of the Fibonacci numbers from 0 that are not bigger than `n` |
| `is_strong` | `is_strong(n)` | `True` if the factorials of the digits add up to `n` |

Return the answer. Printing it is not enough.

## What the feedback looks like

A small mistake (`<` where `<=` was needed):

![Two failing Fibonacci tests, each with a hint](images/wrong-answer.png)

A correct solution:

![All four strong number tests passing](images/correct.png)

It also explains syntax errors, crashes, endless loops and a missing
function. Each score is added to `scores.csv`, so you can see your progress.

## How it works

- Every test runs in its own Python process with a 2 second limit, so a
  crash or an endless loop in your code cannot stop the checker.
- The answer is sent back in a temporary file, so your own `print()` calls
  never get mixed up with it.
- Answers must match exactly: `6.0` is not accepted when `6` is expected.

| File | What is in it |
| --- | --- |
| `checker.py` | runs the tests and prints the feedback |
| `problems.py` | the problems, their test cases and hints |
| `examples/` | correct and deliberately broken solutions to try |
| `test_checker.py` | tests for the checker itself |

## Add a problem

Add an entry to `PROBLEMS` in `problems.py`. Each test is
`(arguments, expected answer, hint)`:

```python
"is_even": [
    ((4,), True, "An even number divides by 2."),
    ((7,), False, "Check the remainder."),
],
```

## Run the project's tests

```bash
python -m unittest -v
```

## Good to know

This is a practice tool, not a sandbox. It really runs the file you give it,
so only check code you trust. The problems are simple practice exercises and
are not taken from any course.

Made by Vyom Patel in December 2026, with help from an AI assistant.
