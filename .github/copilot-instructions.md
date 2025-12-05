# Copilot / AI Agent Instructions — AoC_2025

This repo contains Advent of Code 2025 solution scripts written in Python. Use these notes to be productive immediately when contributing code or generating solutions automatically.

- **Big picture**: each problem/day is a small, independent Python module in `src/solutions` named `dayNN.py` (e.g. `day01.py`). Modules expose two functions `part1(input: str) -> Any` and `part2(input: str) -> Any`. Inputs live in `inputs/dayNN.txt` and are passed as raw string content to the functions.

- **Why this structure**: keeping each day as a self-contained module makes it easy to iterate on a single puzzle, run parts locally with `scripts/run_day.py`, and write focused unit tests in `tests/`.

- **Key files and patterns**:
  - `src/solutions/dayNN.py` — solution module for a single day. Implement `part1(input: str)` and `part2(input: str)`.
  - `inputs/dayNN.txt` — problem input (raw text). Runner reads this file and passes the contents to functions.
  - `scripts/run_day.py` — small CLI that imports a `dayNN` module and runs `part1`/`part2`. Use for quick verification.
  - `templates/day_template.py` — copy for new days to follow the exact function signature and docstring style.
  - `tests/test_dayNN.py` — pytest tests verifying sample inputs / outputs. Tests import `src.solutions.dayNN` directly and call `part1`/`part2` with strings.

- **Coding conventions (project-specific)**:
  - Functions must accept a single `input: str` and return a value (int/str/tuple) — the runner and test harness expect this shape.
  - Module name format: `day` + zero-padded two-digit number (e.g. `day01.py`, `day12.py`). Import paths use `src.solutions.dayNN`.
  - Avoid side-effects at import time; heavy computation should be in `part1` / `part2` functions so tests and the runner can import safely.

- **Running locally**:
  - Install deps: `pip install -r requirements.txt` (the repo is minimal; `pytest` is provided).
  - Run a day: `python3 scripts/run_day.py 1` or `python3 scripts/run_day.py 01`.
  - Run tests: `python3 -m pytest -q`.

- **Examples from this repo**:
  - See `src/solutions/day01.py` for a minimal example implementing `part1` and `part2`.
  - See `scripts/run_day.py` for how modules are imported dynamically and how inputs are loaded from `inputs/`.

- **When asked to add a day**:
  1. Copy `templates/day_template.py` to `src/solutions/dayNN.py` (update NN).
  2. Add `inputs/dayNN.txt` (real input) and a `tests/test_dayNN.py` with sample assertions.
  3. Run `python3 scripts/run_day.py NN` to verify outputs.

- **What not to change**:
  - Do not change the runner signature or the `part1` / `part2` function signatures — many tools, tests, and automation expect that exact API.

If anything here is unclear or you'd like the runner to accept different formats (stdin, single-file, other CLI flags), say so and I'll adapt the runner and the template.
