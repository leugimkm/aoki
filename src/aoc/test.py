import unittest
from collections.abc import Iterator
from types import ModuleType

from .config import MODULE_PATH, ROOT_DIR, TESTS_DIR, input_path
from .utils import get_data, get_date, get_modules, get_test


class SolutionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        super().setUpClass()
        cls.year, cls.day = get_date()
        cls.answers = get_test(cls.year, dirname=TESTS_DIR)
        cls.modules = get_modules(str(cls.year), cls.day, ROOT_DIR, MODULE_PATH)

    def _iter_day_solutions(self) -> Iterator[tuple[int, ModuleType, list[str]]]:
        for day_num, module in enumerate(self.modules, 1):
            data = get_data(input_path(self.year, day_num))
            yield day_num, module, data

    def _assert_part(self, part_index: int, attr_name: str) -> None:
        for day_num, module, data in self._iter_day_solutions():
            with self.subTest(day=day_num, part=attr_name):
                self.assertLess(
                    day_num - 1,
                    len(self.answers),
                    f"Missing expected answers for day {day_num}",
                )
                expected = self.answers[day_num - 1][part_index]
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
