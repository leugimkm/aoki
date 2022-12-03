import unittest

from main import sol_part_one, get_data

TEST_INPUT = "test_input.txt"
EXPECTED = 15


class Test(unittest.TestCase):

    def test_part_I(self):
        data = get_data(TEST_INPUT)
        self.assertEqual(EXPECTED, sol_part_one(data)) 


if __name__ == "__main__":
    unittest.main()
