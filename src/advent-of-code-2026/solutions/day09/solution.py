# puzzle prompt: https://adventofcode.com/2026/day/9

import time

import scipy

from ..base.advent import *


class Solution(InputAsLinesSolution):
    _year = 2026
    _day = 9

    _is_debugging = False

    def Parse(self, input):
        board = {
            (x, y): char for y, row in enumerate(input) for x, char in enumerate(row)
        }

        return board

    # i didnt make anything fancy, it is mostly observation of the patterns arising from J, 7, L, F
    def AnalyzeBoard(self, board, x, y):
        # Neighbor cannot connect toward the current tile.
        left_blocked = board.get((x - 1, y), "#") in "#J7|"
        right_blocked = board.get((x + 1, y), "#") in "#LF|"
        up_blocked = board.get((x, y - 1), "#") in "#JL-"
        down_blocked = board.get((x, y + 1), "#") in "#7F-"

        # Neighbor definitely connects toward the current tile.
        left_connected = board.get((x - 1, y), "#") in "LF-"
        right_connected = board.get((x + 1, y), "#") in "J7-"
        up_connected = board.get((x, y - 1), "#") in "7F|"
        down_connected = board.get((x, y + 1), "#") in "JL|"

        # Neighbor could connect toward the current tile.
        left_possible = board.get((x - 1, y), "#") in ".LF-"
        right_possible = board.get((x + 1, y), "#") in ".J7-"
        up_possible = board.get((x, y - 1), "#") in ".7F|"
        down_possible = board.get((x, y + 1), "#") in ".JL|"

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

    def GetNewConnector(self, board, x, y, d=None):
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
        ) = self.AnalyzeBoard(board, x, y)

        if d:
            if (
                (x - 1, y) in board
                and not left_blocked
                and not left_connected
                and d.connected((x, y), (x - 1, y))
            ):
                left_blocked = True

            if (
                (x + 1, y) in board
                and not right_blocked
                and not right_connected
                and d.connected((x, y), (x + 1, y))
            ):
                right_blocked = True

            if (
                (x, y - 1) in board
                and not up_blocked
                and not up_connected
                and d.connected((x, y), (x, y - 1))
            ):
                up_blocked = True

            if (
                (x, y + 1) in board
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
        if left_blocked and right_blocked and down_connected and up_possible:
            connector = "|"
        if up_blocked and down_blocked and left_connected and right_possible:
            connector = "-"
        if up_blocked and down_blocked and right_connected and left_possible:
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

    def GetTimeToPrint(self, board):
        duration = sum(
            (1 + y + x * 1000)
            * {".": 0, "#": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}[char]
            for (x, y), char in board.items()
        )

        return duration

    def FixBoard(self, input):
        board = self.Parse(input)

        while True:
            current_board = board.copy()

            for x, y in board:
                if board[(x, y)] != ".":
                    continue

                if connector := self.GetNewConnector(board, x, y):
                    board[(x, y)] = connector

            if board == current_board:
                break

        return board

    # cheating with a DisjpointSet, useful to track which board tiles are already connected,
    # so I can avoid creating connections that would close a loop prematurely
    # e.g this piece in GetNewConnector
    # if (
    #   (x - 1, y) in board
    #       and not left_blocked
    #       and not left_connected
    #       and d.connected((x, y), (x - 1, y))):
    #   left_blocked = True
    # this checks whether the current tile and its left neighbor are already connected through another path.
    # if they are, connecting them directly would create a cycle, therefore I treat that direction as blocked.
    # same logic applies to the other three directions.
    #
    # https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.DisjointSet.html
    def BuildLoop(self, input):
        board = self.Parse(input)

        d = scipy.cluster.hierarchy.DisjointSet(board.keys())

        # Merge existing connectors.
        for (x, y), char in board.items():
            if char in "J7-" and (x - 1, y) in board:
                d.merge((x, y), (x - 1, y))

            if char in "LF-" and (x + 1, y) in board:
                d.merge((x, y), (x + 1, y))

            if char in "JL|" and (x, y - 1) in board:
                d.merge((x, y), (x, y - 1))

            if char in "7F|" and (x, y + 1) in board:
                d.merge((x, y), (x, y + 1))

        fixable = True

        while fixable:
            fixable = False

            for x, y in board:
                if board[(x, y)] != ".":
                    continue

                if connector := self.GetNewConnector(board, x, y, d):
                    fixable = True

                    board[(x, y)] = connector

                    if connector in "J7-" and (x - 1, y) in board:
                        d.merge((x, y), (x - 1, y))

                    if connector in "LF-" and (x + 1, y) in board:
                        d.merge((x, y), (x + 1, y))

                    if connector in "JL|" and (x, y - 1) in board:
                        d.merge((x, y), (x, y - 1))

                    if connector in "7F|" and (x, y + 1) in board:
                        d.merge((x, y), (x, y + 1))

        return board

    def pt1(self, input):
        self.debug(input)

        new_board = self.FixBoard(input)

        duration = self.GetTimeToPrint(new_board)

        return duration

    def pt2(self, input):
        self.debug(input)

        new_board = self.BuildLoop(input)

        duration = self.GetTimeToPrint(new_board)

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
