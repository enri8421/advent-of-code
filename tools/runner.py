#!/usr/bin/env -S uv run --quiet
"""Run Advent of Code solutions.

Solutions are solutions/<year>/day_<DD>_part_<N>.<py|hs|rs>: each one reads the puzzle
input on stdin and prints only the answer. Inputs and accepted answers come from aocd.

    ./tools/runner.py              run all solutions and check them against the accepted answers
    ./tools/runner.py 2025         only the solutions of 2025
    ./tools/runner.py 2025 3       only 2025 day 3
    ./tools/runner.py 2025 3 1     only 2025 day 3 part 1

Haskell and Rust solutions are compiled into compiled/ with ghc and rustc (no cabal, no cargo):
like the Haskell ones, the Rust solutions use only the standard library.
"""

import enum
import pathlib
import subprocess
import sys
import time

import aocd

ROOT = pathlib.Path(__file__).resolve().parents[1]
SOLUTIONS = ROOT / "solutions"
BUILD = ROOT / "compiled"  # binaries of the Haskell and Rust solutions


def command(path: pathlib.Path) -> list[str]:
    """Compile the solution if needed and return the command that runs it."""
    out = BUILD / f"y{path.parent.name}_{path.stem}"  # e.g. compiled/y2016_day_01_part_1
    if path.suffix == ".hs":
        ghc = ["ghc", "-O2", "-v0", "-outputdir", f"{out}.o", "-o", str(out), str(path)]
        subprocess.run(ghc, check=True)
        return [str(out)]
    if path.suffix == ".rs":
        rustc = ["rustc", "--edition", "2024", "-O", "-o", str(out), str(path)]
        subprocess.run(rustc, check=True)
        return [str(out)]
    return [sys.executable, str(path)]


class Status(enum.Enum):
    CORRECT = "✓"
    WRONG = "✗"  # solved on the site, but the code gives another answer
    CRASHED = "!"  # non-zero exit code
    UNSOLVED = "?"  # no accepted answer on the site yet: nothing to compare against


def run(path: pathlib.Path) -> tuple[Status, str, float]:
    """Run a solution on its input; return its status, its output (or error) and the time."""
    puzzle = aocd.models.Puzzle(int(path.parent.name), int(path.stem[4:6]))
    cmd = command(path)
    start = time.perf_counter()
    result = subprocess.run(cmd, input=puzzle.input_data, capture_output=True, text=True)
    seconds = time.perf_counter() - start
    if result.returncode != 0:
        return Status.CRASHED, (result.stderr.strip().splitlines() or [""])[-1], seconds
    answer = result.stdout.strip()
    expected = getattr(puzzle, f"answer_{'ab'[int(path.stem[-1]) - 1]}", None)  # hidden if unsolved
    if expected is None:
        return Status.UNSOLVED, answer, seconds
    return (Status.CORRECT if answer == expected else Status.WRONG), answer, seconds


def main() -> None:
    year, day, part = [*sys.argv[1:], "*", "*", "*"][:3]
    day = day if day == "*" else f"{int(day):02d}"
    BUILD.mkdir(exist_ok=True)
    statuses: dict[pathlib.Path, Status] = {}
    slow = []
    for path in sorted(SOLUTIONS.glob(f"{year}/day_{day}_part_{part}.*")):
        status, output, seconds = run(path)
        print(f"{status.value} {path.relative_to(SOLUTIONS)}  {seconds:6.2f}s  {output}")
        statuses[path] = status
        if seconds > 10:
            slow.append(path)
    counts = [f"{list(statuses.values()).count(s)} {s.value}" for s in Status]
    print("\n" + "   ".join(counts))
    for path, status in statuses.items():
        if status != Status.CORRECT:
            print(f"  {status.value} {path.relative_to(SOLUTIONS)}")
    for path in slow:
        print(f"  slow: {path.relative_to(SOLUTIONS)}")
    sys.exit(1 if {Status.WRONG, Status.CRASHED} & set(statuses.values()) else 0)


if __name__ == "__main__":
    main()
