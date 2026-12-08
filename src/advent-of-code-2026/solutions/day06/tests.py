import unittest

from ..day06.solution import Solution

solution = Solution()


class Tests(unittest.TestCase):
    def test_part1(self):
        input = ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]
        self.assertEqual(solution.pt1(input), "6", "Oops")

    def test_part2(self):
        input = ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]
        anchors = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        target = 7
        self.assertEqual(solution.pt2(input, anchors, target), "12,22")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")


if __name__ == "__main__":
    unittest.main()
