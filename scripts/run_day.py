"""Simple runner for AoC days.

Usage:
  python3 scripts/run_day.py 1
  python3 scripts/run_day.py 01

This script imports `src.solutions.dayNN` and calls `part1` and `part2`.
"""

import argparse
import importlib
import sys
from pathlib import Path


def run_day(day: str):
    day_padded = day.zfill(2)
    module_name = f"src.solutions.day{day_padded}"
    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError:
        # Fallback: add repo root to sys.path and retry. This allows
        # running the runner from arbitrary working directories when
        # `src` isn't an installed package or missing `src/__init__.py`.
        repo_root = Path(__file__).resolve().parents[1]
        repo_root_str = str(repo_root)
        if repo_root_str not in sys.path:
            sys.path.insert(0, repo_root_str)
        try:
            module = importlib.import_module(module_name)
        except ModuleNotFoundError:
            print(f"Module {module_name} not found.")
            return 2

    input_path = Path("inputs") / f"day{day_padded}.txt"
    if input_path.exists():
        content = input_path.read_text()
    else:
        content = ""

    part1 = getattr(module, "part1", None)
    part2 = getattr(module, "part2", None)

    if callable(part1):
        try:
            print("Part 1:", part1(content))
        except Exception as e:
            print("Part1 raised:", e)
    else:
        print("part1 not implemented in", module_name)

    if callable(part2):
        try:
            print("Part 2:", part2(content))
        except Exception as e:
            print("Part2 raised:", e)
    else:
        print("part2 not implemented in", module_name)

    return 0


def main():
    p = argparse.ArgumentParser()
    p.add_argument("day", help="Day number (e.g. 1 or 01)")
    args = p.parse_args()
    sys.exit(run_day(args.day))


if __name__ == "__main__":
    main()
