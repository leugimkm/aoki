from dataclasses import dataclass
from typing import Optional
from utils import (
    get_modules,
    get_data,
    get_year,
    get_day,
)

TEST_FILE = "test.cover"
INPUT_FILE = "puzzles/{}/inputs/{:02}.in"


@dataclass
class Data:
    year: str
    day: int
    test_file: str = TEST_FILE

    def get(self):
        return get_data(INPUT_FILE.format(self.year, self.day))

    def get_each(self, day: int):
        return get_data(INPUT_FILE.format(self.year, day))

    def test(self):
        return get_data(self.test_file)


class Solver:

    def __init__(
        self,
        year: Optional[str] = None,
        day: Optional[int] = None,
    ) -> None:
        self._yy = year if year is not None else str(get_year())
        self._dd = day if day is not None else get_day()
        self.data = Data(self._yy, self._dd)
        self._modules = get_modules(self._yy, self._dd)
        self._curr_module = self._modules[self._dd - 1]

    @property
    def year(self) -> str:
        return self._yy

    @year.setter
    def year(self, year: str) -> None:
        self._yy = year

    @property
    def day(self) -> int:
        return self._dd

    @day.setter
    def day(self, day: int) -> None:
        self._dd = day 

    def run(self) -> None:
        self._show(self._curr_module, self.data.get(), self._dd)

    def run_test(self) -> None:
        self._show(self._curr_module, self.data.test(), self._dd)

    def run_all(self) -> None:
        for i, module in enumerate(self._modules, 1):
            self._show(module, self.data.get_each(i), i)

    def _show(self, module, data, day: int) -> None:
        print(f"--- AOC {self._yy} ... Day {day:02} ---")
        print(f"Part one: {module.part_one(data)}")
        print(f"Part two: {module.part_two(data)}")
