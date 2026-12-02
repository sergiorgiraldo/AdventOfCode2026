import unittest

from ..day02.solution import Solution

solution = Solution()


class Tests(unittest.TestCase):
    def test_part1(self):
        input = "obbvb"
        self.assertEqual(solution.pt1(input), 16, "Oops")

        input = "roygbv"
        self.assertEqual(solution.pt1(input), 11, "Oops")

        input = "vbgyor"
        self.assertEqual(solution.pt1(input), 30, "Oops")

        input = "vvvvvv"
        self.assertEqual(solution.pt1(input), 35, "Oops")

    def test_part2(self):
        input = "rybryb"
        self.assertEqual(solution.pt2(input), 32, "Oops")

        input = "vrvbvg"
        self.assertEqual(solution.pt2(input), 33, "Oops")

        input = "groovyyoyo"
        self.assertEqual(solution.pt2(input), 55, "Oops")

        input = "roygbvroygbvroygbv"
        self.assertEqual(solution.pt2(input), 103, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")


if __name__ == "__main__":
    unittest.main()
