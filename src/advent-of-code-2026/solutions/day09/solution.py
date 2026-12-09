import time

import scipy

from ..base.advent import *


class Solution(InputAsLinesSolution):
    _year = 2026
    _day = 9

    _is_debugging = False

    def Parse(self, input):
        grid = {
            (x, y): char for y, row in enumerate(input) for x, char in enumerate(row)
        }

        return grid

    def AnalyzeGrid(self, grid, x, y):
        # Neighbor cannot connect toward the current tile.
        left_blocked = grid.get((x - 1, y), "#") in "#J7|"
        right_blocked = grid.get((x + 1, y), "#") in "#LF|"
        up_blocked = grid.get((x, y - 1), "#") in "#JL-"
        down_blocked = grid.get((x, y + 1), "#") in "#7F-"

        # Neighbor definitely connects toward the current tile.
        left_connected = grid.get((x - 1, y), "#") in "LF-"
        right_connected = grid.get((x + 1, y), "#") in "J7-"
        up_connected = grid.get((x, y - 1), "#") in "7F|"
        down_connected = grid.get((x, y + 1), "#") in "JL|"

        # Neighbor could connect toward the current tile.
        left_possible = grid.get((x - 1, y), "#") in ".LF-"
        right_possible = grid.get((x + 1, y), "#") in ".J7-"
        up_possible = grid.get((x, y - 1), "#") in ".7F|"
        down_possible = grid.get((x, y + 1), "#") in ".JL|"

        return (
            left_blocked,
            right_blocked,
            up_blocked,
            down_blocked,
            left_connected,
            right_connected,
            up_connected,
            down_connected,
            left_possible,
            right_possible,
            up_possible,
            down_possible,
        )

    def GetNewConnector(self, grid, x, y, d=None):
        (
            left_blocked,
            right_blocked,
            up_blocked,
            down_blocked,
            left_connected,
            right_connected,
            up_connected,
            down_connected,
            left_possible,
            right_possible,
            up_possible,
            down_possible,
        ) = self.AnalyzeGrid(grid, x, y)

        if d is not None:
            if (
                (x - 1, y) in grid
                and not left_blocked
                and not left_connected
                and d.connected((x, y), (x - 1, y))
            ):
                left_blocked = True

            if (
                (x + 1, y) in grid
                and not right_blocked
                and not right_connected
                and d.connected((x, y), (x + 1, y))
            ):
                right_blocked = True

            if (
                (x, y - 1) in grid
                and not up_blocked
                and not up_connected
                and d.connected((x, y), (x, y - 1))
            ):
                up_blocked = True

            if (
                (x, y + 1) in grid
                and not down_blocked
                and not down_connected
                and d.connected((x, y), (x, y + 1))
            ):
                down_blocked = True

        connector = None

        if left_blocked and right_blocked:
            connector = "|"
        if up_blocked and down_blocked:
            connector = "-"

        if left_blocked and up_blocked and right_possible and down_possible:
            connector = "F"
        if right_blocked and up_blocked and left_possible and down_possible:
            connector = "7"
        if left_blocked and down_blocked and right_possible and up_possible:
            connector = "L"
        if right_blocked and down_blocked and left_possible and up_possible:
            connector = "J"

        if left_blocked and right_blocked and up_connected and down_possible:
            connector = "|"
        if left_blocked and right_blocked and up_possible and down_connected:
            connector = "|"
        if up_blocked and down_blocked and left_connected and right_possible:
            connector = "-"
        if up_blocked and down_blocked and left_possible and right_connected:
            connector = "-"

        if right_connected and down_connected:
            connector = "F"
        if left_connected and down_connected:
            connector = "7"
        if right_connected and up_connected:
            connector = "L"
        if left_connected and up_connected:
            connector = "J"

        if up_connected and down_connected:
            connector = "|"
        if left_connected and right_connected:
            connector = "-"

        return connector

    def GetTimeToPrint(self, grid):
        duration = sum(
            (1 + y + x * 1000)
            * {".": 0, "#": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}[char]
            for (x, y), char in grid.items()
        )

        return duration

    def FixGrid(self, input):
        grid = self.Parse(input)

        while True:
            current_grid = grid.copy()

            for x, y in grid:
                if grid[(x, y)] != ".":
                    continue

                connector = self.GetNewConnector(grid, x, y)

                if connector:
                    grid[(x, y)] = connector

            if grid == current_grid:
                break

        return grid

    # cheating with a DisjpointSet, useful to track which pipe tiles are already connected,
    # so I can avoid creating connections that would close a loop prematurely
    # e.g in
    # if (
    #   (x - 1, y) in grid
    #       and not left_blocked
    #       and not left_connected
    #       and d.connected((x, y), (x - 1, y))):
    #   left_blocked = True
    # this checks whether the current tile and its left neighbor are already connected through another path.
    # if they are, connecting them directly would create a cycle, therefore I treat that direction as blocked.
    # same logic applies to the other three directions.
    def BuildLoop(self, input):
        grid = self.Parse(input)

        d = scipy.cluster.hierarchy.DisjointSet(grid.keys())

        # Merge existing connectors.
        for (x, y), char in grid.items():
            if char in "J7-" and (x - 1, y) in grid:
                d.merge((x, y), (x - 1, y))

            if char in "LF-" and (x + 1, y) in grid:
                d.merge((x, y), (x + 1, y))

            if char in "JL|" and (x, y - 1) in grid:
                d.merge((x, y), (x, y - 1))

            if char in "7F|" and (x, y + 1) in grid:
                d.merge((x, y), (x, y + 1))

        fixable = True

        while fixable:
            fixable = False

            for x, y in grid:
                if grid[(x, y)] != ".":
                    continue

                connector = self.GetNewConnector(grid, x, y, d)

                if connector:
                    fixable = True

                    grid[(x, y)] = connector

                    if connector in "J7-" and (x - 1, y) in grid:
                        d.merge((x, y), (x - 1, y))

                    if connector in "LF-" and (x + 1, y) in grid:
                        d.merge((x, y), (x + 1, y))

                    if connector in "JL|" and (x, y - 1) in grid:
                        d.merge((x, y), (x, y - 1))

                    if connector in "7F|" and (x, y + 1) in grid:
                        d.merge((x, y), (x, y + 1))

        return grid

    def pt1(self, input):
        self.debug(input)

        new_grid = self.FixGrid(input)

        duration = self.GetTimeToPrint(new_grid)

        return duration

    def pt2(self, input):
        self.debug(input)

        new_grid = self.BuildLoop(input)

        duration = self.GetTimeToPrint(new_grid)

        return duration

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
