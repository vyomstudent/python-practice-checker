"""Practice problems. All written for this project, not taken from any course.

Each test is (arguments, expected answer, hint shown if it fails).
"""

PROBLEMS = {
    "is_leap_year": [
        ((2024,), True, "A year divisible by 4 is usually a leap year."),
        ((2023,), False, "A year not divisible by 4 is not a leap year."),
        ((1900,), False, "Check the rule for years ending in 00."),
        ((2000,), True, "Years divisible by 400 are leap years."),
    ],
    "count_vowels": [
        (("robot",), 2, "Look at every letter and count a, e, i, o, u."),
        (("APPLE",), 2, "Capital letters are vowels too."),
        (("",), 0, "An empty word has no vowels."),
    ],
    "largest": [
        (([3, 9, 2],), 9, "Compare each number with the biggest seen so far."),
        (([-5, -2, -8],), -2, "Do not start your biggest value at 0."),
        (([7],), 7, "A list with one item should still work."),
    ],
    "gcd": [
        ((12, 18), 6, "Find the biggest number that divides both."),
        ((7, 13), 1, "Two primes only share 1."),
        ((100, 25), 25, "One number can itself be the answer."),
        ((0, 5), 5, "The GCD of 0 and a number is that number."),
    ],
    "is_palindrome": [
        (("madam",), True, "A palindrome reads the same both ways."),
        (("python",), False, "Compare the word with its reverse."),
        (("Level",), True, "Ignore capital letters."),
        (("nurses run",), True, "Ignore spaces."),
    ],
    "fibonacci": [
        ((10,), [0, 1, 1, 2, 3, 5, 8], "Return every term that is not bigger than n."),
        ((8,), [0, 1, 1, 2, 3, 5, 8], "If n is a term itself, include it."),
        ((0,), [0], "When n is 0 the series is just [0]."),
    ],
    "is_strong": [
        ((145,), True, "1! + 4! + 5! = 145, so add the factorial of each digit."),
        ((123,), False, "1! + 2! + 3! is 9, not 123."),
        ((1,), True, "1! is 1."),
        ((40585,), True, "Remember that 0! is 1, not 0."),
    ],
}
