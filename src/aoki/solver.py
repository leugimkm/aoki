from collections.abc import Callable

from .config import AocConfig
from .models import Data, Puzzle, Result


class PuzzleSolver:
    def __init__(self, config: AocConfig, year: int, day: int) -> None:
        self.config = config
        self.year = year
        self.day = day
        self.puzzle = Puzzle(config, year, day)
        self.data = Data(config, year, day)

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
        for (part_one, part_two), day in self.puzzle.run_all(self.data.day_data):
            self._show(part_one, part_two, day)

    def _show(self, one: Result, two: Result, day: int) -> None:
        print(f"--- AOC {self.year} ... Day {day:02} ---")
        print(f"Part one: {one}")
        print(f"Part two: {two}")
