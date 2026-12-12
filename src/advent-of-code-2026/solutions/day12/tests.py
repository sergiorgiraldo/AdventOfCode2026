import unittest

from ..day12.solution import Solution

solution = Solution()


class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
            'Room "T":',
            "",
            "92tt9",
            "2929t",
            "TTt2T",
            "ttt29",
            "99t9t",
            "",
            "##.##",
            "##..#",
            "..#..",
            "#...#",
            "##.##",
            "",
            "",
            'Room "t":',
            "",
            "t9tt9",
            "9t2tt",
            "t9t9t",
            "tt22t",
            "9tt29",
            "",
            "##.##",
            "##..#",
            "..#..",
            "#..##",
            "##.##",
            "",
            "",
            'Room "9":',
            "",
            "92229",
            "ttt9t",
            "t2ttt",
            "t9t29",
            "9tt9t",
            "",
            "##.##",
            "###.#",
            "..#..",
            "#.###",
            "##.##",
            "",
            "",
            'Room "2":',
            "",
            "92299",
            "222t2",
            "222t2",
            "9t222",
            "29229",
            "",
            "##.##",
            "#..##",
            "..#..",
            "##..#",
            "##.##",
        ]
        self.assertEqual(solution.pt1(input), 19472200, "Oops")

    def test_part2(self):
        input = ""
        self.assertEqual(solution.pt2(input), "NO PART2 IN DAY 12", "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")


if __name__ == "__main__":
    unittest.main()
