"""Tests for the checker itself.  Run with:  python -m unittest -v"""

import tempfile
import unittest
from pathlib import Path

import checker

EXAMPLES = Path(__file__).with_name("examples")

# example file: (problem, how many tests it should pass)
EXPECTED = {
    "gcd_correct": ("gcd", 4),
    "gcd_bug": ("gcd", 3),
    "gcd_syntax_error": ("gcd", 0),
    "palindrome_correct": ("is_palindrome", 4),
    "palindrome_bug": ("is_palindrome", 2),
    "fibonacci_correct": ("fibonacci", 3),
    "fibonacci_bug": ("fibonacci", 1),
    "strong_correct": ("is_strong", 4),
    "strong_bug": ("is_strong", 3),
    "leap_year_bug": ("is_leap_year", 3),
    "vowels_correct": ("count_vowels", 3),
    "largest_endless": ("largest", 0),
}


class ExampleTests(unittest.TestCase):
    def test_every_example_gets_the_expected_score(self):
        for file, (problem, score) in EXPECTED.items():
            with self.subTest(file=file):
                passed, _, _ = checker.check(problem, EXAMPLES / (file + ".py"))
                self.assertEqual(passed, score)


class AwkwardCodeTests(unittest.TestCase):
    """Things a learner might really do. The checker must survive them all."""

    def run_code(self, code, helper=None):
        with tempfile.TemporaryDirectory() as folder:
            if helper:
                Path(folder, "helper.py").write_text(helper, encoding="utf-8")
            student = Path(folder, "student.py")
            student.write_text(code, encoding="utf-8")
            return checker.run_one_test(student, "gcd", (12, 18))

    def test_printing_does_not_change_the_answer(self):
        code = "def gcd(a, b):\n    print('héllo ✓')\n    return 6\n"
        self.assertEqual(self.run_code(code), {"answer": "6"})

    def test_printing_raw_bytes(self):
        code = ("import sys\ndef gcd(a, b):\n"
                "    sys.stdout.buffer.write(b'\\xff\\xfe')\n    return 6\n")
        self.assertEqual(self.run_code(code), {"answer": "6"})

    def test_importing_a_file_next_to_it(self):
        code = "from helper import six\ndef gcd(a, b):\n    return six()\n"
        result = self.run_code(code, helper="def six():\n    return 6\n")
        self.assertEqual(result, {"answer": "6"})

    def test_missing_function(self):
        self.assertIn("could not find", self.run_code("x = 1\n")["error"])

    def test_asking_for_input(self):
        code = "def gcd(a, b):\n    return int(input())\n"
        self.assertIn("EOFError", self.run_code(code)["error"])

    def test_calling_exit(self):
        code = "def gcd(a, b):\n    exit()\n"
        self.assertEqual(self.run_code(code), {"error": "SystemExit: None"})

    def test_endless_recursion(self):
        code = "def gcd(a, b):\n    return gcd(a, b)\n"
        self.assertIn("RecursionError", self.run_code(code)["error"])

    def test_printing_forever(self):
        code = "def gcd(a, b):\n    while True:\n        print('x' * 1000)\n"
        self.assertIn("too long", self.run_code(code)["error"])

    def test_process_stopping_early(self):
        code = "import os\ndef gcd(a, b):\n    os._exit(3)\n"
        self.assertIn("stopped", self.run_code(code)["error"])


if __name__ == "__main__":
    unittest.main()
