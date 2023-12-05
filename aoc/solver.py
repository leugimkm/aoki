from dataclasses import dataclass
from collections.abc import Generator
from typing import Optional, Tuple, Union

from utils import get_data, get_modules, Module, Data

TEST_FILE: str = "test.cover"
INPUT_FILE: str = "puzzles/{}/inputs/{:02}.in"


@dataclass
class Data:
    yy: str
    dd: int

    def input(self) -> Data:
        return get_data(INPUT_FILE.format(self.yy, self.dd))
    
    def day(self, day: int) -> Data:
        return get_data(INPUT_FILE.format(self.yy, day))

    def test(self) -> Data:
        return get_data(TEST_FILE)


@dataclass
class Puzzle:
    year: str
    day: str

    def __post_init__(self) -> None:
        self.solutions = get_modules(self.year, self.day)
        self.solution = self.solutions[self.day - 1]

    def _execute(self, module: Module, f: str, data: Data) -> Union[str, int]:
        return getattr(module, f)(data)

    def _solve(
        self, 
        solution: Module, 
        data: Data, 
        a: Optional[str] ="part_one", 
        b: Optional[str] ="part_two",
    ) -> Tuple[Union[str, int]]:
        x = self._execute(solution, a, data)
        y = self._execute(solution, b, data)
        return x, y

    def run(self, data: Data) -> Tuple[Union[str, int]]:
        return self._solve(self.solution, data)

    def run_all(self, data: Data) -> Generator[Tuple[Union[str, int]]]:
        for i, solution in enumerate(self.solutions, 1):
            yield self._solve(solution, data.day(i)), i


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
