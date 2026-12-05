# puzzle prompt: https://adventofcode.com/2026/day/5

import time

from ..base.advent import *


class Solution(InputAsStringSolution):
    _year = 2026
    _day = 5

    _is_debugging = False

    def Parse(self, input):
        return [button.strip("[]") for button in input.split()]

    def Press(self, button):
        if button == "oct":
            return lambda display: int(format(display, "o"))

        if button == "bksp":
            return lambda display: display // 10

        if button.startswith("*"):
            return lambda display: display * int(button[1:])

        if button.startswith("/"):
            return lambda display: display // int(button[1:])

        if "->" in button:
            a, b = button.split("->")
            return lambda display: int(str(display).replace(a, b))

        return lambda display: int(str(display) + button)

    # plain BFS
    # suppose [2] [3] [*2]
    # start with 0, apply each button and get
    # [2]  -> 2 then apply the 3 buttons again: [2]->22,[3]->23,[*2]->4 ...
    # [3]  -> 3 then apply the 3 buttons again: [2]->32,[3]->33,[*2]->6 ...
    # [*2] -> 0 ...
    # the magic of BFS, you dont need to permutate all buttons
    # in the example above I already tested [2][3] and [3][2], respectively 23 and 32
    def OperateMicrowaveWisely(self, input):
        buttons = [self.Press(button) for button in self.Parse(input)]

        found = {0}
        pivot = {0}

        for _ in range(3):
            pivot = {button(value) for value in pivot for button in buttons} - found

            found.update(pivot)

        return sum(found)

    def OperateMicrowaveWildly(self, input):
        buttons = [self.Press(button) for button in self.Parse(input)]

        found = {0}
        pivot = {0}

        while pivot:
            pivot = {
                result
                for value in pivot
                for button in buttons
                if (result := button(value)) <= 9999
            } - found

            found.update(pivot)

        return sum(found)

    def pt1(self, input):
        self.debug(input)

        return self.OperateMicrowaveWisely(input)

    def pt2(self, input):
        self.debug(input)

        return self.OperateMicrowaveWildly(input)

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
