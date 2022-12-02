import unittest

from main import sol, get_data

TEST_INPUT = "test_input.txt"
EXPECTED = 24_000


class Test(unittest.TestCase):

    def test_part_I(self):
        data = get_data(TEST_INPUT)
        self.assertEqual(EXPECTED, max(sol(data)))


if __name__ == "__main__":
    unittest.main()
