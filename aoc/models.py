from dataclasses import dataclass
from types import ModuleType
from typing import Generator, List, Tuple, Union

from config import INPUT_FILE, MODULE_PATH, ROOT_DIR, TEST_FILE
from utils import get_data, get_modules


@dataclass
class Data:
    yy: str
    dd: int

    def input(self) -> List[str]:
        return get_data(INPUT_FILE.format(self.yy, self.dd))

    def day(self, day: int) -> List[str]:
        return get_data(INPUT_FILE.format(self.yy, day))

    def test(self) -> List[str]:
        return get_data(TEST_FILE)


@dataclass
class Puzzle:
    year: str
    day: int

    def __post_init__(self) -> None:
        self.solutions = get_modules(self.year, self.day, ROOT_DIR, MODULE_PATH)
        self.solution = self.solutions[self.day - 1]

    def _execute(self, module: ModuleType, f: str, data: List[str]) -> Union[str, int]:
        return getattr(module, f)(data)

    def _solve(
        self,
        solution: ModuleType,
        data: List[str],
        a: str = "part_one",
        b: str = "part_two",
    ) -> Tuple[Union[str, int], Union[str, int]]:
        x = self._execute(solution, a, data)
        y = self._execute(solution, b, data)
        return x, y

    def run(self, data: List[str]) -> Tuple[Union[str, int], Union[str, int]]:
        return self._solve(self.solution, data)

    def run_all(
        self, data: Data
    ) -> Generator[Tuple[Tuple[Union[str, int], Union[str, int]], int], None, None]:
        for i, solution in enumerate(self.solutions, 1):
            yield self._solve(solution, data.day(i)), i
