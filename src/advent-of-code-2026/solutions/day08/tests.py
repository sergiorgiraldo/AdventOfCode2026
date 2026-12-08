import unittest

from ..day08.solution import Solution

solution = Solution()


class Tests(unittest.TestCase):
    def test_part1(self):
        input = ["Seed: abcde", "Password start: 60", "Password length: 8"]
        self.assertEqual(solution.pt1(input), "dceacbed", "Oops")

    def test_part2(self):
        input = ["Seed: abcde", "Password start: 60", "Password length: 8"]
        self.assertEqual(solution.pt2(input), "edebcaac", "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")


if __name__ == "__main__":
    unittest.main()
