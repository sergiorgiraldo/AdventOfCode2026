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

    # In the first pass, the length increases 1; the second, increases by 3 (1+2); the third, increases by 6 (1+2+3)
    # and so on, this is the trinagular number:1,3,6,10,15, .... (from day 7, 2021)
    #
    # The total number of appended characters after n steps is the triangular number:
    #
    #  T(n) = (n(n+1))/2
    #
    # For a target position i and seed length L, calculate its relative position beyond the seed:
    #
    #  p = i - L
    #
    # The step that generates this character is the smallest integer n satisfying:
    #
    #  T(n) >= p
    #
    # This gives the quadratic inequality:
    #
    #  (n(n + 1))/2 >= p
    #
    # If n is large (it is!), we can approximate n(n + 1) ~ n^n, so:
    #  n^n / 2 ~ p
    #  n^n ~ 2p
    #  n ~ sqrt(2p)
    #
    # I subtract 1 just to be conservative and I do the loop in FindPosition, as I am using an approximation
    #
    # Then at step n, characters from positions [n, 2n-1] are copied in reverse order.
    def GetHardPassword(self, input):
        seed, start, length = self.Parse(input)
        length_seed = len(seed)
        start += 100_000_000_000_000

        password = ""

        for curr in range(start, start + length):
            position = curr
            while position > length_seed:
                position = self.FindPosition(position, length_seed)
            password += seed[position - 1]  # python uses 0-based indexing :)

        return password

    # based on the triangular number, I identify the step where the block was generated.
    # then return the character's source position within the reversed block.
    #
    # e.g
    # take seed ABCDE
    # step 0 - ABCDE/ 1 - ABCDEA/2 - ABCDEABA/3 - ABCDEABAEDC
    # suppose I want char at pos 10, then the offset beyond the seed it is at 10 - 5 = 5
    # triangular number for it is 6 (n = 3), it tells the 10th character was generated on step 3.
    # step 3 copies from positions 3,4,5.
    # so I sum the length original (seed) + added length (triangle). from it I subtract the position to know which is the character
    # then I add the step, because n is the first original position copied during step n.
    # 6 + 5 - 10 + 3 = 4 (D in pos 4 ABCDE)(D in pos 10 ABCDEABAEDC)
    #
    # return triangle + len_seed - position + n
    # return n + triangle - position + len_seed
    # return n + triangle - (position - len_seed)
    # return n + triangle - offset
    def FindPosition(self, position, length_seed):
        offset = position - length_seed

        n = floor(isqrt(offset * 2)) - 1  # estimate

        while n * (n + 1) // 2 < offset:  # find exact
            n += 1

        triangle_number = n * (n + 1) // 2

        return n + triangle_number - offset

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
