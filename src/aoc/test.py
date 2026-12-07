import unittest
from collections.abc import Callable, Iterator
from types import ModuleType

from .config import AocConfig
from .utils import get_data, get_modules, get_test, get_year

PartSolver = Callable[[list[str]], object]


class SolutionTest(unittest.TestCase):
    config: AocConfig
    year: int
    max_day: int
    answers: list[tuple[str, ...]]
    modules: dict[int, ModuleType]
    _inputs: dict[int, list[str]]

    @classmethod
    def setUpClass(cls) -> None:
        super().setUpClass()
        cls.year = get_year()
        cls.max_day = cls.config.max_day_for(cls.year)
        cls.answers = get_test(cls.year, cls.config)
        cls.modules = get_modules(cls.year, cls.max_day, cls.config)
        cls._inputs = {
            day: get_data(cls.config.input_file(cls.year, day)) for day in cls.modules
        }

    def _iter_solutions(self) -> Iterator[tuple[int, ModuleType, list[str]]]:
        if not self.modules:
            self.skipTest(f"No solution modules found for year {self.year}")
        for day, module in sorted(self.modules.items()):
            yield day, module, self._inputs[day]

    def _assert_part(self, part_index: int, part_name: str) -> None:
        for day, module, data in self._iter_solutions():
            with self.subTest(day=day, part=part_name):
                if not hasattr(module, part_name):
                    self.fail(f"Missing {part_name} in day {day:02} module")
                self.assertLess(
                    day - 1,
                    len(self.answers),
                    f"Missing expected answers row for day {day}",
                )
                row = self.answers[day - 1]
                self.assertLess(
                    part_index,
                    len(row),
                    f"Missing {part_name} expected answer for day {day}",
                )
                solver: PartSolver = getattr(module, part_name)
                self.assertEqual(str(solver(data)), row[part_index])

    def test_part_one(self) -> None:
        self._assert_part(0, "part_one")

    def test_part_two(self) -> None:
        self._assert_part(1, "part_two")


def run_suite(config: AocConfig) -> None:
    bound_case = type("BoundSolutionTest", (SolutionTest,), {"config": config})
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(bound_case)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
