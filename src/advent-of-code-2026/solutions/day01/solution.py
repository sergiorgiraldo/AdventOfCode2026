# puzzle prompt: https://adventofcode.com/2026/day/1

import time
from collections import Counter

from ..base.advent import *


class Solution(InputAsLinesSolution):
    _year = 2026
    _day = 1

    _is_debugging = False

    def __init__(self):
        super().__init__(to_int=True)

    def GetThreeCommons(self, input):
        most_common = [id for id, _ in Counter(input).most_common(3)]
        return most_common[0] * most_common[1] * most_common[2]

    def GetThreeRares(self, input):
        most_rare = [id for id, _ in Counter(input).most_common()[:-4:-1]]
        return most_rare[0] * most_rare[1] * most_rare[2]

    def pt1(self, input):
        self.debug(input)

        res = self.GetThreeCommons(input)

        return res

    def pt2(self, input):
        self.debug(input)

        res = self.GetThreeRares(input)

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
