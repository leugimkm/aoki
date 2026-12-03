from collections.abc import Callable

from .config import SolutionResult
from .models import Data, Puzzle


class PuzzleSolver:
    def __init__(self, year: int, day: int) -> None:
        self.year = year
        self.day = day
        year_str = str(year)
        self.puzzle = Puzzle(year_str, day)
        self.data = Data(year_str, day)

    def _run_with(
        self, dataset: Callable[[], list[str]], day: int | None = None
    ) -> None:
        target_day = self.day if day is None else day
        part_one, part_two = self.puzzle.run(dataset())
        self._show(part_one, part_two, target_day)

    def run(self) -> None:
        self._run_with(self.data.input)

    def run_test(self) -> None:
        self._run_with(self.data.test)

    def run_all(self) -> None:
        for (part_one, part_two), day in self.puzzle.run_all(self.data):
            self._show(part_one, part_two, day)

    def _show(self, one: SolutionResult, two: SolutionResult, day: int) -> None:
        print(f"--- AOC {self.year} ... Day {day:02} ---")
        print(f"Part one: {one}")
        print(f"Part two: {two}")
