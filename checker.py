"""Python Practice Checker.

Usage:   python checker.py <problem_name> <your_file.py>
Example: python checker.py is_leap_year examples/leap_year_bug.py

It runs a student's function on a few test cases, explains each failure
in plain words and saves the score to scores.csv.

It runs the student's code on your computer, so only check code you trust.
"""

import csv
import json
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

from problems import PROBLEMS

TIME_LIMIT = 2  # seconds allowed for each test
SCORES_FILE = Path(__file__).with_name("scores.csv")

# This small program runs in a separate Python process. If the student's code
# crashes or loops forever, the checker itself keeps working. The answer comes
# back in its own file, so whatever the student prints cannot mix with it.
RUNNER = """
import json, os, runpy, sys
path, name, args, result_file = sys.argv[1], sys.argv[2], json.loads(sys.argv[3]), sys.argv[4]
sys.argv = [path]
sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
try:
    functions = runpy.run_path(path)
    if name not in functions:
        out = {"error": "I could not find a function called " + name + "."}
    else:
        out = {"answer": repr(functions[name](*args))}
except BaseException as error:
    message = type(error).__name__
    if str(error):
        message += ": " + str(error)
    out = {"error": message}
with open(result_file, "w", encoding="utf-8") as file:
    json.dump(out, file)
"""


def run_one_test(path, name, args):
    """Run one test and return {"answer": ...} or {"error": ...}."""
    with tempfile.TemporaryDirectory() as folder:
        result_file = Path(folder) / "result.json"
        command = [sys.executable, "-X", "utf8", "-c", RUNNER, str(path), name,
                   json.dumps(args), str(result_file)]
        try:
            # The student's own print() output is thrown away, so even a loop
            # that prints forever cannot fill up the memory.
            subprocess.run(command, timeout=TIME_LIMIT, stdin=subprocess.DEVNULL,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return {"error": "It took too long. Do you have a loop that never ends?"}
        try:
            return json.loads(result_file.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {"error": "The program stopped before giving an answer."}


def check(name, path):
    """Run every test for a problem. Return (passed, total, messages)."""
    tests = PROBLEMS[name]
    passed = 0
    messages = []
    for args, expected, hint in tests:
        call = name + "(" + ", ".join(repr(a) for a in args) + ")"
        result = run_one_test(path, name, args)
        if result.get("answer") == repr(expected):
            passed += 1
            messages.append("PASS  " + call)
            continue
        got = result.get("error") or "got " + result["answer"]
        messages.append(f"FAIL  {call}: expected {expected!r}, {got}\n      Hint: {hint}")
    return passed, len(tests), messages


def save_score(name, path, passed, total):
    """Add one line to the score report."""
    is_new = not SCORES_FILE.exists()
    with open(SCORES_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        if is_new:
            writer.writerow(["time", "problem", "file", "passed", "total"])
        time = datetime.now().isoformat(timespec="seconds")
        writer.writerow([time, name, Path(path).name, passed, total])


def main():
    # Some Windows terminals cannot show every character. Replace those
    # instead of crashing.
    sys.stdout.reconfigure(errors="replace")
    if len(sys.argv) != 3 or sys.argv[1] not in PROBLEMS:
        print("Usage: python checker.py <problem_name> <your_file.py>")
        print("Problems:", ", ".join(PROBLEMS))
        return
    name, path = sys.argv[1], Path(sys.argv[2])
    if not path.is_file():
        print("File not found:", path)
        return
    passed, total, messages = check(name, path)
    print("\n".join(messages))
    print(f"\nScore: {passed}/{total}")
    try:
        save_score(name, path, passed, total)
    except PermissionError:
        print("Could not save the score. Is scores.csv open in another program?")


if __name__ == "__main__":
    main()
