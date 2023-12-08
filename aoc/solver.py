from typing import Union

from models import Data, Puzzle


class PuzzleSolver:

    def __init__(self, year: int, day: int) -> None:
        self.puzzle = Puzzle(year, day)
        self.data = Data(year, day)
        self.year = year
        self.day = day

    def run(self) -> None:
        a, b = self.puzzle.run(self.data.input())
        self._show(a, b, self.day)

    def run_test(self) -> None:
        a, b = self.puzzle.run(self.data.test())
        self._show(a, b, self.day)

    def run_all(self) -> None:
        for (a, b), day in self.puzzle.run_all(self.data):
            self._show(a, b, day)

    def _show(
        self,
        one: Union[str, int],
        two: Union[str, int],
        day: int
    ) -> None:
        print(f"--- AOC {self.year} ... Day {day:02} ---")
        print(f"Part one: {one}")
        print(f"Part two: {two}")
