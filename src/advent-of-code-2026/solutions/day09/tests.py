import unittest

from ..day09.solution import Solution

solution = Solution()


class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
            "F-7", 
            "|#|", 
            "L-J"
        ]
        self.assertEqual(solution.pt1(input), 50104, "Oops")

        input = [
            "..........",
            ".|.F..|...",
            "..|....-..",
            "...L.F-..J",
            "L...#...-.",
            ".....-...|",
            "..7#L..|..",
            "|.........",
            "..||..-.-.",
            "..........",
        ]
        self.assertEqual(solution.pt1(input), 1853455, "Oops")

    def test_part2(self):
        input = [
            "F-7#F7", 
            "L.....", 
            "F..JF.", 
            "L..7..", 
            "F.....", 
            "L-J#LJ"
        ]
        self.assertEqual(solution.pt2(input), 662985, "Oops")

        input = [
            "F7F-7F7F-7",
            "|||FJ||L7|",
            "||||FJL-J|",
            "|LJLJF---J",
            "L--7#L---7",
            "F--JF-7F7|",
            "|F7#L7||||",
            "|||F7|LJLJ",
            "|||||L---7",
            "LJLJL----J"
        ]
        self.assertEqual(solution.pt2(input), 2663193, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")


if __name__ == "__main__":
    unittest.main()
