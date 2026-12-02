import unittest

from aoc import get_data, get_date, get_modules, get_test
from aoc.config import INPUT_FILE, MODULE_PATH, ROOT_DIR, TEST_DIR

YEAR, DAY = get_date()
ANSWERS = get_test(YEAR, test_dir=str(TEST_DIR))


class SolutionTest(unittest.TestCase):
    def setUp(self) -> None:
        self.year = YEAR
        self.day = DAY
        self.path = str(INPUT_FILE)
        self.modules = get_modules(str(self.year), self.day, str(ROOT_DIR), MODULE_PATH)

    def test_part_one(self) -> None:
        for i, module in enumerate(self.modules, 1):
            data = get_data(self.path.format(year=self.year, day=i))
            self.assertEqual(str(module.part_one(data)), ANSWERS[i - 1][0])

    def test_part_two(self) -> None:
        for i, module in enumerate(self.modules, 1):
            data = get_data(self.path.format(year=self.year, day=i))
            self.assertEqual(str(module.part_two(data)), ANSWERS[i - 1][1])


if __name__ == "__main__":
    unittest.main()
