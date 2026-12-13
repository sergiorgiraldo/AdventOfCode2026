# puzzle prompt: https://adventofcode.com/2026/day/12

import time
from collections import defaultdict, deque
from heapq import heappop, heappush

from ..base.advent import *


class Solution(InputAsLinesSolution):
    _year = 2026
    _day = 12

    _is_debugging = False

    NORTH, EAST, SOUTH, WEST = range(4)
    DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]

    # Parse the room definitions and build shortest-path summaries bottom-up.
    # Nine contractions represent the initial recursive template, eight further recursive expansions, and the final mundane deployment.
    def Parse(self, input):
        lines = iter(line.strip() for line in input if line.strip())

        recursive_templates = {}
        mundane_grids = {}

        for header in lines:
            room_name = header.split('"')[1]

            first_row = next(lines)
            recursive_templates[room_name] = [first_row] + [
                next(lines) for _ in range(len(first_row) - 1)
            ]

            first_row = next(lines)
            mundane_grids[room_name] = [first_row] + [
                next(lines) for _ in range(len(first_row) - 1)
            ]

        return recursive_templates, mundane_grids

    def BuildSummaries(self, input):
        recursive_templates, mundane_grids = self.Parse(input)

        room_width = len(mundane_grids["T"])
        room_summaries = {
            room_name: self.MundaneMode(grid)
            for room_name, grid in mundane_grids.items()
        }

        for _ in range(9):
            room_summaries = {
                room_name: self.RecursiveMode(template, room_summaries, room_width)
                for room_name, template in recursive_templates.items()
            }
            room_width *= len(recursive_templates["T"])

        return room_summaries
    
# In MundaneMode(), I use BFS to calculate shortest distances between boundary doorways.
# In RecursiveMode(), I represent entire rooms as weighted connections between doorways and then use Dijkstra to generate new shortest-path summaries.
# I repeat this contraction nine times, avoiding the need to explicitly construct the expanded labyrinth.
# 
#     Original room                 Weighted summary
#            N                               N
#            |                              /|\
#      ######.######                       / | \
#      #.....#.....#                      /  |  \
#      #.###.#.###.#                     /   |   \
#  W --.............-- E     ---->      W----+----E
#      #.###.#.###.#                     \   |   /
#      #.....#.....#                      \  |  /
#      ######.######                       \ | /
#            |                              \|/
#            S                               S
# Each edge represents the shortest traversable distance between two ddorways ( I am interested in the W-E path)

    def MundaneMode(self, grid):
        grid_size = len(grid)
        doorways = {}

        for offset in range(grid_size):
            for side, position in enumerate(
                (
                    (0, offset),
                    (offset, grid_size - 1),
                    (grid_size - 1, offset),
                    (offset, 0),
                )
            ):
                if grid[position[0]][position[1]] == ".":
                    doorways[side, offset] = position

        shortest_paths = {}

        for start_door, start_position in doorways.items():
            distances = {start_position: 0}
            queue = deque([start_position])

            while queue:
                row, col = queue.popleft()

                for row_step, col_step in self.DIRECTIONS:
                    next_row, next_col = row + row_step, col + col_step

                    if (
                        0 <= next_row < grid_size
                        and 0 <= next_col < grid_size
                        and grid[next_row][next_col] == "."
                        and (next_row, next_col) not in distances
                    ):
                        distances[next_row, next_col] = distances[row, col] + 1
                        queue.append((next_row, next_col))

            for end_door, end_position in doorways.items():
                if start_door < end_door and end_position in distances:
                    shortest_paths[start_door, end_door] = distances[end_position]

        return shortest_paths

    def RecursiveMode(self, template, room_summaries, room_width):
        template_size = len(template)
        graph = defaultdict(list)

        def connect(first_node, second_node, cost):
            graph[first_node].append((second_node, cost))
            graph[second_node].append((first_node, cost))

        for row, template_row in enumerate(template):
            for col, room_name in enumerate(template_row):
                for (first_door, second_door), cost in room_summaries[
                    room_name
                ].items():
                    connect((row, col, *first_door), (row, col, *second_door), cost)

        external_doorways = {}

        for node in graph:
            row, col, side, offset = node

            if (row == 0, col == template_size - 1, row == template_size - 1, col == 0)[
                side
            ]:
                child_index = col if side in (self.NORTH, self.SOUTH) else row
                external_doorways[node] = (side, child_index * room_width + offset)

            if side in (self.EAST, self.SOUTH):
                row_step, col_step = self.DIRECTIONS[side]
                neighbor = (row + row_step, col + col_step, (side + 2) % 4, offset)

                if neighbor in graph:
                    connect(node, neighbor, 1)

        shortest_paths = {}

        for start_node, start_door in external_doorways.items():
            distances = {start_node: 0}
            priority_queue = [(0, start_node)]

            while priority_queue:
                distance, current_node = heappop(priority_queue)

                if distance != distances[current_node]:
                    continue

                if (
                    current_node in external_doorways
                    and start_door < external_doorways[current_node]
                ):
                    shortest_paths[start_door, external_doorways[current_node]] = (
                        distance
                    )

                for neighbor, cost in graph[current_node]:
                    new_distance = distance + cost

                    if new_distance < distances.get(neighbor, float("inf")):
                        distances[neighbor] = new_distance
                        heappush(priority_queue, (new_distance, neighbor))

        return shortest_paths

    # Return the shortest west-to-east route through the fully expanded T room.
    def pt1(self, input):
        self.debug(input)

        room_summaries = self.BuildSummaries(input)

        return min(
            distance
            for (start_door, end_door), distance in room_summaries["T"].items()
            if {start_door[0], end_door[0]} == {self.WEST, self.EAST}
        )

    def pt2(self, input):
        self.debug(input)

        return "NO PART2 IN DAY 12"

    def part_1(self):
        start_time = time.time()

        result = self.pt1(self.input)

        end_time = time.time()

        self.solve("1", result, (end_time - start_time))

    def part_2(self):
        start_time = time.time()

        result = self.pt2(self.input)

        end_time = time.time()

        self.solve("2", result, (end_time - start_time))


if __name__ == "__main__":
    solution = Solution()

    solution.part_1()

    solution.part_2()
