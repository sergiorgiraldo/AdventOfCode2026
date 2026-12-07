# puzzle prompt: https://adventofcode.com/2026/day/6

import time
from collections import defaultdict, deque
from math import isqrt

import matplotlib.pyplot as plt
import networkx as nx

from ..base.advent import *


class Solution(InputAsLinesSolution):
    _year = 2026
    _day = 6

    _is_debugging = False

    def Parse(self, input):
        grid = {}

        for line in input:
            id, lights = line.split("-", 1)
            grid[id] = lights.split(",")

        return grid

    # part1 is straightforward with networkx
    def FindCenter(self, input):
        grid = self.Parse(input)

        G = nx.Graph()

        for id, lights in grid.items():
            G.add_edges_from((id, light) for light in lights)

        return nx.center(G)[0]

    # for two adjacent corners separated by grid_width edges:
    # d1=x+y
    # d2=(grid_width−x)+y

    # Subtracting these equations gives:
    # x=(d1−d2+grid_width)/2

    # And consequently:
    # y=d1−x

    # So two BFS traversals from adjacent corners are sufficient to reconstruct the entire grid, without manually following the wires.
    # The Manhattan distances from these two corners allow you to calculate the relative coordinates of every node
    # Try all eight possible orientations (four rotations, with and without reflection), translating each to align node 1 with its specified coordinates.
    # Once nodes 2 and 3 also match their specified coordinates, apply the same transformation to node 2026.

    def Traverse(self, start_node, graph):
        distances = {start_node: 0}
        queue = deque([start_node])

        while queue:
            current_node = queue.popleft()

            for neighbour in graph[current_node]:
                if neighbour not in distances:
                    distances[neighbour] = distances[current_node] + 1
                    queue.append(neighbour)

        return distances

    def FindOrientation(self, puzzle_input, anchors, target):
        graph = defaultdict(set)

        # Build an undirected graph of connected lights.
        for light_id, neighbors in self.Parse(puzzle_input).items():
            light_id = int(light_id)

            for neighbor_id in map(int, neighbors):
                graph[light_id].add(neighbor_id)
                graph[neighbor_id].add(light_id)

        grid_size = isqrt(len(graph))
        grid_width = grid_size - 1

        # Corner lights have exactly two connections.
        corners = [light_id for light_id in graph if len(graph[light_id]) == 2]

        # Use the actual puzzle anchors, unit test has different values
        if anchors is None:
            anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
        if target is None:
            target = 2026

        # Choose two adjacent corners to establish local coordinates.
        first_corner = corners[0]
        distances_from_first = self.Traverse(first_corner, graph)

        second_corner = next(
            corner for corner in corners if distances_from_first[corner] == grid_width
        )
        distances_from_second = self.Traverse(second_corner, graph)

        # Recover each light's position from its distances to both corners.
        local_coordinates = {}

        for light_id in graph:
            distance_first = distances_from_first[light_id]
            distance_second = distances_from_second[light_id]

            x = (distance_first - distance_second + grid_width) // 2
            y = distance_first - x

            local_coordinates[light_id] = (x, y)

        # Four rotations and four reflections of the square grid.
        orientations = [
            lambda x, y: (x, y),
            lambda x, y: (-y, x),
            lambda x, y: (-x, -y),
            lambda x, y: (y, -x),
            lambda x, y: (-x, y),
            lambda x, y: (-y, -x),
            lambda x, y: (x, -y),
            lambda x, y: (y, x),
        ]

        for transform in orientations:
            # Use light 1 to calculate the translation offset.
            anchor_x, anchor_y = transform(*local_coordinates[1])

            offset_x = anchors[1][0] - anchor_x
            offset_y = anchors[1][1] - anchor_y

            # Verify that all three anchor lights match.
            if all(
                (
                    transform(*local_coordinates[light_id])[0] + offset_x,
                    transform(*local_coordinates[light_id])[1] + offset_y,
                ) == expected_position
                for light_id, expected_position in anchors.items()
            ):
                # Apply the matching orientation to light 2026.
                target_x, target_y = transform(*local_coordinates[target])

                return f"{target_x + offset_x},{target_y + offset_y}"

        raise ValueError("No matching orientation found")

    def pt1(self, input):
        self.debug(input)

        return self.FindCenter(input)

    def pt2(self, input, anchor_positions=None, target_light=2026):
        self.debug(input)
        return self.FindOrientation(input, anchor_positions, target_light)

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
