import unittest

from config import INPUT_FILE, MODULE_PATH, ROOT_DIR, TEST_DIR
from utils import get_data, get_date, get_modules, get_test


class SolutionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        super().setUpClass()
        cls.year, cls.day = get_date()
        cls.answers = get_test(cls.year, dirname=str(TEST_DIR))
        cls.modules = get_modules(str(cls.year), cls.day, str(ROOT_DIR), MODULE_PATH)

    def test_part_one(self) -> None:
        for i, module in enumerate(self.modules, 1):
            data = get_data(str(INPUT_FILE).format(year=self.year, day=i))
            self.assertEqual(str(module.part_one(data)), self.answers[i - 1][0])

    def test_part_two(self) -> None:
        for i, module in enumerate(self.modules, 1):
            data = get_data(str(INPUT_FILE).format(year=self.year, day=i))
            self.assertEqual(str(module.part_two(data)), self.answers[i - 1][1])


def run_suite() -> None:
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(SolutionTest)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)


if __name__ == "__main__":
    unittest.main()
