import unittest

from main import sol, get_data

TEST_INPUT = "test_input.txt"
EXPECTED = 0 


class Test(unittest.TestCase):

    def test_part_I(self):
        data = get_data(TEST_INPUT)
        self.assertEqual(EXPECTED, sol(data)) 


if __name__ == "__main__":
    unittest.main()
