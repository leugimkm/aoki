import unittest

from aoc.utils import get_data, get_modules

ANSWERS = (
    (70764, 203905),
    (13221, 13131),
    (7872, 2497),
    (599, 928),
    ("WCZTHTMPS", "BLSGJSDTS"),
    (1896, 3452),
    (1611443, 2086088),
    (1688, 410400),
    (6498, 2531),
    (11720, "ERCREPCJ"),
    (64032, 12729522272),
    (352, 345),
    (5882, 24948),
    (897, 26683),
    (5100463, 11557863040754),
    (1940, 2469),
    (3109, 1541449275365),
    (3374, 2010),
    (1725, 15510),
    (872, 5382459262696),
    (51928383302238, 3305669217840),
    (43466, 162155),
    (238, 751),
    #("122-12==0-01=00-0=02",),
)


class SolutionTest(unittest.TestCase):

    def setUp(self) -> None:
        self.year = "2022"
        self.modules = get_modules(self.year, 13)

    def test_part_one(self):
        for i, module in enumerate(self.modules, 1):
            data = get_data(f"{self.year}/inputs/{i:02}.in")
            self.assertEqual(module.part_one(data), ANSWERS[i-1][0])

    def test_part_two(self):
        for i, module in enumerate(self.modules, 1):
            data = get_data(f"{self.year}/inputs/{i:02}.in")
            self.assertEqual(module.part_two(data), ANSWERS[i-1][1])


if __name__ == "__main__":
    unittest.main()
