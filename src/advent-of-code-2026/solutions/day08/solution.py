# puzzle prompt: https://adventofcode.com/2026/day/8

import time
from math import floor, isqrt

from ..base.advent import *


class Solution(InputAsLinesSolution):
    _year = 2026
    _day = 8

    _is_debugging = False

    def Parse(self, input):
        seed = input[0].split(": ")[1].strip()
        start = int(input[1].split(": ")[1])
        length = int(input[2].split(": ")[1])

        return seed, start, length

    # brute-force works well here
    def GetEasyPassword(self, input):
        seed, start, length = self.Parse(input)
        start -= 1  # python uses 0-based indexing :)
        password = seed
        offset = 1

        while len(password) < start + length:
            password += password[offset - 1 : 2 * offset - 1][::-1]
            offset += 1

        return password[start : start + length]

    """ 
    In the first pass, the length increases 1; the second, increases by 3 (1+2); the third, increases by 6 (1+2+3)
    and so on, this is the trinagular number:1,3,6,10,15, ....

    The total number of appended characters after n steps is the triangular number:

        T(n) = n(n+1)/2

    For a target position i and seed length L, calculate its relative position beyond the seed:

        p = i - L

    The step that generated this character is the smallest integer n satisfying:

        T(n) >= p

    This gives the quadratic inequality gives:

        (n(n + 1))/2 >= p

    If n is large (it is!), we can approximate n(n + 1) ~ n^n, so:
    n^n / 2 ~ p
    n^n ~ 2p
    n ~ sqrt(2p)

    I subtract 0.5 and 1 just to be conservative and I do the loop in findPattern, as I am using an approximation

    Then at step n, characters from positions [n, 2n-1] are copied in reverse order.
    """
    def GetHardPassword(self, input):
        seed, start, length = self.Parse(input)
        length_seed = len(seed)
        start += 100_000_000_000_000

        password = ""

        for i in range(start, start + length):
            j = i
            while j > length_seed:
                j = self.FindPattern(j, length_seed)
            password += seed[j - 1]

        return password

    def FindPattern(self, i, length_seed):
        offset = i - length_seed
        n = floor(isqrt(offset * 2) - 0.5) - 1

        while n * (n + 1) // 2 < offset:
            n += 1

        triangle_number = n * (n + 1) // 2

        return n + (triangle_number - offset)

    def pt1(self, input):
        self.debug(input)

        return self.GetEasyPassword(input)

    def pt2(self, input):
        self.debug(input)

        return self.GetHardPassword(input)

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
