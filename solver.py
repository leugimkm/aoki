from utils import (
    get_modules,
    get_data,
    get_year,
    get_day,
)


class Solver:

    def __init__(
        self,
        year: str = None,
        day: int = None
    ) -> None:
        self._yy = year if year is not None else str(get_year())
        self._dd = day if day is not None else get_day()
        self._modules = get_modules(self._yy, self._dd)
        self._curr_module = self._modules[self._dd - 1]

    def _get_data(self, day: int):
        return get_data(f"{self._yy}/inputs/{day:02}.in")

    def run(self) -> None:
        self._show(self._curr_module, self._get_data(self._dd), self._dd)

    def run_test(self) -> None:
        self._show(self._curr_module, get_data("test.cover"), self._dd)

    def run_all(self) -> None:
        for i, module in enumerate(self._modules, 1):
            self._show(module, self._get_data(i), i)

    def _show(self, module, data, day: int) -> None:
        print(f"--- AOC {self._yy} ... Day {day:02} ---")
        print("Part one: ", module.part_one(data))
        print("Part two: ", module.part_two(data))
