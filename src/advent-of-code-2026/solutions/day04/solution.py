# puzzle prompt: https://adventofcode.com/2026/day/4

import time

from ..base.advent import *


class Solution(InputAsLinesSolution):
    _year = 2026
    _day = 4

    _is_debugging = False

    # validate a candidate instruction length by checking whether every known color
    # is compatible with its corresponding repeating position, i.e., every barcode position sharing the same
    # remainder must have the same known color
    def GetMinimumInstructions(self, barcode):
        for length in range(1, len(barcode) + 1):
            instructions = {}

            for position, color in enumerate(barcode):
                if color == "?":
                    continue

                repeating_position = position % length

                if repeating_position in instructions:
                    if instructions[repeating_position] != color:
                        break
                else:
                    instructions[repeating_position] = color

            else:
                return length

    def pt1(self, input):
        self.debug(input)

        return sum(self.GetMinimumInstructions(barcode) for barcode in input)

    def pt2(self, input):
        self.debug(input)

        full_barcode = "".join(input)

        return self.GetMinimumInstructions(full_barcode)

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
