import unittest

from ..day10.solution import Solution

solution = Solution()


class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
            [
                "###################",
                "#@#...#@....#@....#",
                "#.#.#.#.###.#.#####",
                "#...#.#.#.#.#.#...#",
                "#.#####.#.#.#.#.#.#",
                "#....S#...#S#...#S#",
                "###################",
            ]
        ]
        self.assertEqual(solution.pt1(input), 28, "Oops")

    def test_part2(self):
        input = [
            [
                "#########################",
                "#@..#.#@....#@..#.#@....#",
                "#.###.#.#####.#.#.#####.#",
                "#.....#.#...#.#.#.#.#...#",
                "#####.#.#.###.###.#.#.###",
                "#....S#....S#....S#....S#",
                "#########################",
            ]
        ]
        self.assertEqual(solution.pt2(input), 16, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")


if __name__ == "__main__":
    unittest.main()
