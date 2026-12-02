import unittest

from aoc import get_data, get_date, get_modules, get_test
from aoc.config import INPUT_FILE, MODULE_PATH, ROOT_DIR, TEST_DIR

YEAR, DAY = get_date()
ANSWERS = get_test(YEAR, test_dir=str(TEST_DIR))
MODULES = get_modules(str(YEAR), DAY, str(ROOT_DIR), MODULE_PATH)


class SolutionTest(unittest.TestCase):
    def test_part_one(self) -> None:
        for i, module in enumerate(MODULES, 1):
            data = get_data(str(INPUT_FILE).format(year=YEAR, day=i))
            self.assertEqual(str(module.part_one(data)), ANSWERS[i - 1][0])

    def test_part_two(self) -> None:
        for i, module in enumerate(MODULES, 1):
            data = get_data(str(INPUT_FILE).format(year=YEAR, day=i))
            self.assertEqual(str(module.part_two(data)), ANSWERS[i - 1][1])


if __name__ == "__main__":
    unittest.main()
