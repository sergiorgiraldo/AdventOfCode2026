# puzzle prompt: https://adventofcode.com/2026/day/3

import time
from itertools import count

from ..base.advent import *


class Solution(InputAsLinesSolution):
    _year = 2026
    _day = 3

    _is_debugging = False

    def Parse(self, input):
        return [[c == "#" for c in line] for line in input]

    # we need to find the corners of squares, since they are grid-aligned, i can rely on (x,y) and the offset
    # notice the offset are equal because it is a square
    #               offset
    #          <__________>
    #
    #  A (x,y) #__________# B (x+offset,y)
    #          |          |
    #          |          | offset
    #          |          |
    #          #__________#
    #          D          C
    #     (x,y+offset)    (x+offset,y+offset)

    def pt1(self, input):
        self.debug(input)

        grid = self.Parse(input)

        res = 0

        for y in range(len(grid) - 1):
            for x in range(len(grid[y]) - 1):
                if not grid[y][x]:
                    continue

                for offset in count(1):
                    try:
                        res += (
                            grid[y][x + offset]
                            and grid[y + offset][x + offset]
                            and grid[y + offset][x]
                        )
                    except IndexError:
                        break
        return res

    # now we can rotate squares. like part1, i dont need 4 points, i can find the square calculating 2 offsets, one for the size (s), other for
    # the rotation (r).
    #
    #                     A
    #                 (x+r, y)
    #                     #
    #                 / \
    #                 /   \
    #                 /     \
    #                 /       #
    #             /         B
    #             /       (x+s,y+r)
    #             /
    #             /
    # D #        /
    # (x,y+s-r)
    #     \     /
    #     \   /
    #     \ /
    #     #
    #     C
    # (x+s-r,y+s)

    # after rotation it would be like this

    # (x,y)                         (x+s,y)
    #   +_____________________________+
    #   |        A #                  |
    #   |           \                 |
    #   |             \               |
    #   |               \             |
    #   |                 # B         |
    #   |                /            |
    #   |              /              |
    #   |            /                |
    #   |  D #-----/                     |
    #   |       \                     |
    #   |         # C                 |
    #   +_____________________________+
    # (x,y+s)                     (x+s,y+s)
    #
    # the four corners always lie on the four sides of the same s × s bounding box.

    # s must be greater than 0 (it is the size of the square) and less than size of the grid
    # r must between 0 (no rotation) and s -1 (it is not s because we would land in the same initial corner)
    def pt2(self, input):
        self.debug(input)

        grid = self.Parse(input)

        res = 0

        for y in range(len(grid) - 1):
            for x in range(len(grid[y]) - 1):
                for size in count(1):
                    try:
                        for rotation in range(size):
                            res += (
                                grid[y][x + rotation]
                                and grid[y + rotation][x + size]
                                and grid[y + size][x + size - rotation]
                                and grid[y + size - rotation][x]
                            )
                    except IndexError:
                        break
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
