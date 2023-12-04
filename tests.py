import unittest

from aoc import *

PATH = "puzzles/{}/inputs/{:02}.in"
YEAR, DAY = get_date()
ANSWERS = get_test(YEAR)


class SolutionTest(unittest.TestCase):

    def setUp(self) -> None:
        self.year = YEAR
        self.day = DAY
        self.modules = get_modules(self.year, self.day)

    def test_part_one(self) -> None:
        for i, module in enumerate(self.modules, 1):
            data = get_data(PATH.format(self.year, i))
            self.assertEqual(str(module.part_one(data)), ANSWERS[i-1][0])

    def test_part_two(self) -> None:
        for i, module in enumerate(self.modules, 1):
            data = get_data(PATH.format(self.year, i))
            self.assertEqual(str(module.part_two(data)), ANSWERS[i-1][1])


if __name__ == "__main__":
    unittest.main()
