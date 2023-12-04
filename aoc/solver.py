from dataclasses import dataclass
from typing import Any

from utils import get_data, get_modules

TEST_FILE = "test.cover"
INPUT_FILE = "puzzles/{}/inputs/{:02}.in"


@dataclass
class Data:
    yy: str
    dd: int

    def input(self):
        return get_data(INPUT_FILE.format(self.yy, self.dd))
    
    def day(self, day: int):
        return get_data(INPUT_FILE.format(self.yy, day))

    def test(self):
        return get_data(TEST_FILE)


@dataclass
class Puzzle:
    year: str
    day: str

    def __post_init__(self):
        self.solutions = get_modules(self.year, self.day)
        self.solution = self.solutions[self.day - 1]

    def _execute(self, module: Any, fn: str, data: Any):
        return getattr(module, fn)(data)

    def _solve(self, solution, data, a="part_one", b="part_two"):
        x = self._execute(solution, a, data)
        y = self._execute(solution, b, data)
        return x, y

    def run(self, data) -> None:
        return self._solve(self.solution, data)

    def run_all(self, data) -> None:
        for i, solution in enumerate(self.solutions, 1):
            yield self._solve(solution, data.day(i)), i


class PuzzleSolver:

    def __init__(self, year: int, day: int) -> None:
        self.year = year
        self.day = day
        self.puzzle = Puzzle(year, day)
        self.data = Data(year, day)

    def run(self):
        a, b = self.puzzle.run(self.data.input())
        self._show(a, b, self.day)

    def run_test(self):
        a, b = self.puzzle.run(self.data.test())
        self._show(a, b, self.day)

    def run_all(self):
        for (a, b), i in self.puzzle.run_all(self.data):
            self._show(a, b, i)

    def _show(self, one, two, day: int) -> None:
        print(f"--- AOC {self.year} ... Day {day:02} ---")
        print(f"Part one: {one}")
        print(f"Part two: {two}")
