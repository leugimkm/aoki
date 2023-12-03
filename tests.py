import unittest

from aoc import *


def get_test(year: str):
    return [tuple(s.split(", ")) for s in get_data(f"tests/{year}.in")]


PATH = "puzzles/{}/inputs/{:02}.in"
YEAR = get_year()
UNTIL = get_day()
ANSWERS = get_test(YEAR)


class SolutionTest(unittest.TestCase):

    def setUp(self) -> None:
        self.year = YEAR
        self.modules = get_modules(self.year, UNTIL)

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
