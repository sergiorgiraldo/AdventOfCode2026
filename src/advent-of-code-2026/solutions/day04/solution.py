# puzzle prompt: https://adventofcode.com/2026/day/4

import itertools
import time
from collections import defaultdict
from functools import reduce
from operator import or_

from ..base.advent import *


class Solution(InputAsLinesSolution):
    _year = 2026
    _day = 4

    _is_debugging = False
    COLORS = "roygbv"

    def IsValid(self, instructions, barcode):
        return all(
            color == "?" or color == i
            for i, color in zip(itertools.cycle(instructions), barcode)
        )

    def GetSequences(self, barcode, length):
        candidates = [self.COLORS if b == "?" else b for b in barcode[:length]]
        for candidate in itertools.product(*candidates):
            if self.IsValid(candidate, barcode):
                return True

        return False

    # brute force is good enough
    def GetBarcodes(self, input):
        res = 0

        for barcode in input:
            for length in range(1, len(barcode) + 1):
                if self.GetSequences(barcode, length):
                    res += length
                    break

        return res

    def GetSingleBarcode(self, input):
        res = 0

        full_barcode = "".join(input)

        # build the required positions in the barcode (all non-?)
        color_counts = defaultdict(list)
        for count, color in enumerate(full_barcode):
            if color != "?":
                color_counts[color].append(count)

        for length in range(1, len(full_barcode) + 1):
            # if all the modulos are distinct from each other, it's a possible barcode
            color_patterns = [
                {count % length for count in counts} for counts in color_counts.values()
            ]

            if all(
                not pat1 & pat2
                for pat1, pat2 in itertools.combinations(color_patterns, 2)
            ):
                res = length
                break

        return res

    def pt1(self, input):
        self.debug(input)

        return self.GetBarcodes(input)

    def pt2(self, input):
        self.debug(input)

        return self.GetSingleBarcode(input)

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
