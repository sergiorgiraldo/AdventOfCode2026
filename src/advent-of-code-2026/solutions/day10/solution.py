# puzzle prompt: https://adventofcode.com/2026/day/10

import time
from collections import defaultdict

from ..base.advent import *

class Solution(InputAsBlockSolution):
    _year = 2026
    _day = 10

    _is_debugging = False

    # this puzzle works nicely with complex numbers
    def Parse(self, input):
        labyrinths = []

        for block in input:
            labyrinth = {
                row + column * 1j: char
                for row, line in enumerate(block)
                for column, char in enumerate(line)
                if char != "#"
            }

            directions = {
                name: {
                    point: (
                        point + delta if point + delta in labyrinth else point
                    )
                    for point in labyrinth
                }
                for name, delta in {
                    "R": 1j,
                    "L": -1j,
                    "U": -1,
                    "D": 1
                }.items()
            }

            labyrinths.append((labyrinth, directions))

        return labyrinths

    # BFS
    def Traverse(self, shelters, directions):
        positions = {shelter: 0 for shelter in shelters}
        candidates = list(positions)

        for candidate in candidates:
            for direction in directions.values():
                if (new_position := direction[candidate]) not in positions:
                    positions[new_position] = positions[candidate] + 1
                    candidates.append(new_position)

        return positions

    # A*
    def FindPath(self, start, directions, shelters):
        estimated_cost = max(shelters[position] for position in start)

        best_cost = defaultdict(lambda: 10**9, {start: 0})
        cost_buckets = defaultdict(list, {estimated_cost: [(0, start)]})

        previous = {}

        while True:
            while not cost_buckets[estimated_cost]:
                estimated_cost += 1

            path_cost, current_state = cost_buckets[estimated_cost].pop()

            if path_cost != best_cost[current_state]:
                continue

            if estimated_cost == path_cost:
                path = []
                state = current_state

                while state != start:
                    state, direction_name = previous[state]
                    path.append(direction_name)

                path.reverse()
                return path_cost, "".join(path)

            next_cost = path_cost + 1

            for move, direction in directions.items():
                next_state = tuple(
                    direction[position] for position in current_state
                )

                if next_cost < best_cost[next_state]:
                    best_cost[next_state] = next_cost
                    previous[next_state] = (current_state, move)

                    heuristic_cost = max(
                        shelters[position] for position in next_state
                    )

                    total_cost = next_cost + heuristic_cost
                    cost_buckets[total_cost].append(
                        (next_cost, next_state)
                    )

    def MoveToShelter(self, input):
        res = 1

        labyrinths = self.Parse(input)

        for labyrinth, directions in labyrinths:
            candidates = self.Traverse(
                [point for point, char in labyrinth.items() if char == "S"], directions
            )

            robots = tuple(point for point, char in labyrinth.items() if char == "@")

            res *= sum(candidates[point] for point in robots)

        return res

    def UseBroadcasting(self, input):
        res = 1

        labyrinths = self.Parse(input)

        for labyrinth, directions in labyrinths:
            candidates = self.Traverse(
                [point for point, char in labyrinth.items() if char == "S"],
                directions
            )

            robots = tuple(
                point for point, char in labyrinth.items() if char == "@"
            )

            cost, path = self.FindPath(robots, directions, candidates)

            self.debug(f"Path Mine: {path}") #Enable debug to compare my optimal path with path from AOC

            res *= cost

        return res

    def pt1(self, input):
        self.debug(input)

        return self.MoveToShelter(input)

    def pt2(self, input):
        self.debug(input)

        return self.UseBroadcasting(input)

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
