from dataclasses import dataclass
from typing import Generator, Optional, Tuple, Union

from utils import get_data, get_modules, Module, Data
from config import INPUT_FILE, TEST_FILE, MODULE_PATH, ROOT_DIR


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
        self.solutions = get_modules(self.year, self.day, ROOT_DIR, MODULE_PATH)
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

    def run_all(self, data: Data) -> Generator[Tuple[Union[str, int]], None, None]:
        for i, solution in enumerate(self.solutions, 1):
            yield self._solve(solution, data.day(i)), i
