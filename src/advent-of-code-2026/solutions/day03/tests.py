import unittest

from ..day03.solution import Solution

solution = Solution()


class Tests(unittest.TestCase):
    def test_part1(self):
        input = ["#...#", ".....", ".....", ".....", "#...#"]
        self.assertEqual(solution.pt1(input), 1, "Oops")

        input = ["#..#", ".##.", ".##.", "#..#"]
        self.assertEqual(solution.pt1(input), 2, "Oops")

        input = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]
        self.assertEqual(solution.pt1(input), 5, "Oops")

    def test_part2(self):
        input = [
            "....#..",
            ".......",
            "#......",
            ".......",
            "......#",
            ".......",
            "..#....",
        ]
        self.assertEqual(solution.pt2(input), 1, "Oops")

    def test_part2(self):
        input = [
            "....#..",
            ".......",
            "#......",
            ".......",
            "......#",
            ".......",
            "..#....",
        ]
        self.assertEqual(solution.pt2(input), 1, "Oops")

        input = [
            "..#....",
            "....#..",
            ".#....#",
            "...#...",
            "#....#.",
            "..#....",
            "....#..",
        ]
        self.assertEqual(solution.pt2(input), 6, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")


if __name__ == "__main__":
    unittest.main()
