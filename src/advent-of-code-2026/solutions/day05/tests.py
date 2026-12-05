import unittest

from ..day05.solution import Solution

solution = Solution()


class Tests(unittest.TestCase):
    def test_part1(self):
        input = "[9] [*9] [/2] [1->9] [oct] [bksp]"
        self.assertEqual(solution.pt1(input), 4_268, "Oops")

    def test_part2(self):
        input = "[9] [*9] [/2] [1->9] [oct] [bksp]"
        self.assertEqual(solution.pt2(input), 35_332_647, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")


if __name__ == "__main__":
    unittest.main()
