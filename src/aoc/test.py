import unittest
from collections.abc import Iterator
from types import ModuleType

from .config import DATA_DIR, MODULE_PATH, PUZZLES_DIR, TESTS_DIR, input_file
from .utils import get_data, get_date, get_modules, get_test


class SolutionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        super().setUpClass()
        cls.year, cls.day = get_date()
        cls.answers = get_test(cls.year, dir=DATA_DIR / TESTS_DIR)
        cls.modules = get_modules(str(cls.year), cls.day, PUZZLES_DIR, MODULE_PATH)

    def _iter_day_solutions(self) -> Iterator[tuple[int, ModuleType, list[str]]]:
        for day, module in enumerate(self.modules, 1):
            data = get_data(input_file(self.year, day))
            yield day, module, data

    def _assert_part(self, part_index: int, attr_name: str) -> None:
        for day, module, data in self._iter_day_solutions():
            with self.subTest(day=day, part=attr_name):
                self.assertLess(
                    day - 1,
                    len(self.answers),
                    f"Missing expected answers for day {day}",
                )
                expected = self.answers[day - 1][part_index]
                actual = str(getattr(module, attr_name)(data))
                self.assertEqual(actual, expected)

    def test_part_one(self) -> None:
        self._assert_part(0, "part_one")

    def test_part_two(self) -> None:
        self._assert_part(1, "part_two")


def run_suite() -> None:
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(SolutionTest)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)


if __name__ == "__main__":
    unittest.main()
