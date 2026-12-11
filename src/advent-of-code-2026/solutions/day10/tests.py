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
        self.assertEqual(solution.pt1(input), 36, "Oops")

    def test_part2(self):
        solution._is_debugging = True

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
        solution.debug("Path AOC : DDRRRRDDLLDRDRRR", trailing_newline=True)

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
        self.assertEqual(solution.pt2(input), 21, "Oops")
        solution.debug("Path AOC : RRRRDLLLLDDDDRRUURRDD", trailing_newline=True)

        input = [
            [
                "#########################",
                "#@..#...#@....#.#@......#",
                "#.#.#.#.#.#####.#.#.#####",
                "#.#...#.#.#.....#.#.....#",
                "#.#######.#.###.#.#####.#",
                "#...#...#.#...#.#.#...#.#",
                "#.#.#.###.###.#.#.###.#.#",
                "#.#....S#.....#S#...#..S#",
                "#########################",
            ]
        ]
        self.assertEqual(solution.pt2(input), 34, "Oops")
        solution.debug(
            "Path AOC : RRRLDLLDDDDRRDDRRRRUULLLUURRRRDDDD", trailing_newline=True
        )

        solution._is_debugging = False

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")


if __name__ == "__main__":
    unittest.main()
