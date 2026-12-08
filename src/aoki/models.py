from collections.abc import Callable, Generator
from dataclasses import dataclass, field
from types import ModuleType

from .config import AocConfig
from .utils import get_data, get_modules

Result = str | int


def _to_int(value: int | str) -> int:
    return value if isinstance(value, int) else int(value)


@dataclass
class Data:
    config: AocConfig
    year: int
    day: int

    def __post_init__(self) -> None:
        self.year = _to_int(self.year)
        self.day = _to_int(self.day)

    def day_data(self, day: int) -> list[str]:
        return get_data(self.config.input_file(self.year, day))

    def input(self) -> list[str]:
        return self.day_data(self.day)

    def day_sample(self, day: int) -> list[str]:
        return get_data(self.config.sample_file(self.year, day))

    def test(self) -> list[str]:
        return self.day_sample(self.day)


@dataclass
class Puzzle:
    config: AocConfig
    year: int
    day: int
    solutions: dict[int, ModuleType] = field(init=False)
    solution: ModuleType = field(init=False)

    def __post_init__(self) -> None:
        self.year = _to_int(self.year)
        self.day = _to_int(self.day)
        self.solutions = get_modules(
            self.year, self.config.max_day_for(self.year), self.config
        )
        if self.day not in self.solutions:
            raise FileNotFoundError(
                f"Solution not found: {self.config.solution_file(self.year, self.day)}"
            )
        self.solution = self.solutions[self.day]

    @staticmethod
    def _solve(solution: ModuleType, data: list[str]) -> tuple[Result, Result]:
        for attr in ("part_one", "part_two"):
            if not hasattr(solution, attr):
                raise AttributeError(
                    f"Solution module '{solution.__name__}' is missing '{attr}'"
                )
        return solution.part_one(data), solution.part_two(data)

    def run(self, data: list[str]) -> tuple[Result, Result]:
        return self._solve(self.solution, data)

    def run_all(
        self, get_day_data: Callable[[int], list[str]]
    ) -> Generator[tuple[tuple[Result, Result], int]]:
        for day, solution in sorted(self.solutions.items()):
            yield self._solve(solution, get_day_data(day)), day
