from collections.abc import Generator
from dataclasses import dataclass, field
from types import ModuleType

from .config import MODULE_PATH, PUZZLES_DIR, TEST_FILE, SolutionResult, puzzle_input
from .utils import get_data, get_modules


@dataclass
class Data:
    yy: str
    dd: int

    def day(self, day: int) -> list[str]:
        return get_data(puzzle_input(self.yy, day))

    def input(self) -> list[str]:
        return self.day(self.dd)

    def test(self) -> list[str]:
        return get_data(TEST_FILE)


@dataclass
class Puzzle:
    year: str
    day: int
    solutionns: list[ModuleType] = field(init=False)
    solution: ModuleType = field(init=False)

    def __post_init__(self) -> None:
        self.solutions = get_modules(self.year, self.day, str(PUZZLES_DIR), MODULE_PATH)
        self.solution = self.solutions[self.day - 1]

    def _execute(self, module: ModuleType, f: str, data: list[str]) -> SolutionResult:
        return getattr(module, f)(data)

    def _solve(
        self,
        solution: ModuleType,
        data: list[str],
        part_one: str = "part_one",
        part_two: str = "part_two",
    ) -> tuple[SolutionResult, SolutionResult]:
        return (
            self._execute(solution, part_one, data),
            self._execute(solution, part_two, data),
        )

    def run(self, data: list[str]) -> tuple[SolutionResult, SolutionResult]:
        return self._solve(self.solution, data)

    def run_all(
        self, data: Data
    ) -> Generator[tuple[tuple[SolutionResult, SolutionResult], int]]:
        for i, solution in enumerate(self.solutions, 1):
            yield self._solve(solution, data.day(i)), i
