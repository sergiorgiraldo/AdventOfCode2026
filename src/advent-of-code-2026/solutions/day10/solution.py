# puzzle prompt: https://adventofcode.com/2026/day/10

import time
from collections import defaultdict 

from ..base.advent import *

class Solution(InputAsBlockSolution):
    _year = 2026
    _day = 10
    
    _is_debugging = False

    # this puzzles work nicely with complex numbers
    def Parse(self, input):        
        labyrinths = []

        for block in input:
            labyrinth = {
                row + column*1j: char
                for row, line in enumerate(block)
                for column, char in enumerate(line)
                if char != "#"
            }

            directions = [
                {
                    point: point + direction if point + direction in labyrinth else point
                    for point in labyrinth
                }
                for direction in (-1, 1, -1j, 1j)
            ]

            labyrinths.append((labyrinth, directions))

        return labyrinths

    # BFS
    def Traverse(self, starts, directions):
        dist = {s: 0 for s in starts}
        candidates = list(dist)

        for candidate in candidates:
            for direction in directions:
                if (v := direction[candidate]) not in dist:
                    dist[v] = dist[candidate] + 1
                    candidates.append(v)
        return dist

    # A*
    def FindPath(self, start, moves, dist):
        f = max(dist[p] for p in start)
        best = defaultdict(lambda: 10**9, {start: 0})
        buckets = defaultdict(list, {f: [(0, start)]})
        while True:
            while not buckets[f]:
                f += 1
            g, s = buckets[f].pop()
            if g == best[s]:
                if f == g:
                    return g
                ng = g + 1
                for mv in moves:
                    ns = tuple(mv[p] for p in s)
                    if ng < best[ns]:
                        best[ns] = ng
                        h = max(dist[p] for p in ns)
                        buckets[ng + h].append((ng, ns))

    def MoveToShelter(self, input):
        res = 1

        labyrinths = self.Parse(input)

        for labyrinth, directions in labyrinths:        
            candidates = self.Traverse([point for point, char in labyrinth.items() if char == 'S'], directions)
            
            robots = tuple(point for point, char in labyrinth.items() if char == '@')

            res *= sum(candidates[point] for point in robots)

        return res

    def UseBroadcasting(self, input):
        res = 1

        labyrinths = self.Parse(input)

        for labyrinth, directions in labyrinths:        
            candidates = self.Traverse([point for point, char in labyrinth.items() if char == 'S'], directions)
            
            robots = tuple(point for point, char in labyrinth.items() if char == '@')

            res *= self.FindPath(robots, directions, candidates)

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

if __name__ == '__main__':
    solution = Solution()

    solution.part_1()
    
    solution.part_2()