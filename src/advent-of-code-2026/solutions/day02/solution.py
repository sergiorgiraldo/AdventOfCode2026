# puzzle prompt: https://adventofcode.com/2026/day/2

import time
from collections import Counter
from itertools import pairwise

from ..base.advent import *


class Solution(InputAsStringSolution):
    _year = 2026
    _day = 2

    _is_debugging = False

    WAYPOINTS = "roygbv"
    STEPS = 6

    def GetDistance(self, curr, next):
        return (
            self.STEPS
            - (self.WAYPOINTS.index(curr) - self.WAYPOINTS.index(next)) % self.STEPS
        )

    def pt1(self, input):
        self.debug(input)

        start = "r"

        return sum(
            self.GetDistance(curr, next) for curr, next in pairwise(start + input)
        )

    def pt2(self, input):
        self.debug(input)

        counts = Counter(input)
        curr = "r"
        res = 0

        # at every point, use whichever color makes the robot travel the farthest from its current color.
        # since the colors cycle on 6, once I am on a given color, i consume all of them and multiply count by 6
        while counts:
            if counts[curr]:
                res += self.STEPS * counts.pop(curr)
                continue

            # for each remaining color, finds the one with max distance from current color
            optimal = max(
                (color for color in self.WAYPOINTS if counts[color]),
                key=lambda next: self.GetDistance(curr, next),
            )

            res += self.GetDistance(curr, optimal)
            counts[optimal] -= 1
            curr = optimal

            if not counts[optimal]:
                del counts[optimal]

        return res

    def part_1(self):
        start_time = time.time()

        res = self.pt1(self.input)

        end_time = time.time()

        self.solve("1", res, (end_time - start_time))

    def part_2(self):
        start_time = time.time()

        res = self.pt2(self.input)

        end_time = time.time()

        self.solve("2", res, (end_time - start_time))


if __name__ == "__main__":
    solution = Solution()

    solution.part_1()

    solution.part_2()
