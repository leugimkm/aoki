import unittest

from main import get_data, sol_one, sol_two

TEST_INPUT = "test_input.txt"
EXPECTED_ONE = 157
EXPECTED_TWO = 70


class Test(unittest.TestCase):

    def test_part_one(self):
        data = get_data(TEST_INPUT)
        self.assertEqual(EXPECTED_ONE, sol_one(data)) 

    def test_part_two(self):
        data = get_data(TEST_INPUT)
        self.assertEqual(EXPECTED_TWO, sol_two(data))


if __name__ == "__main__":
    unittest.main()