# puzzle prompt: https://adventofcode.com/2026/day/7

import functools
import re
import time

import z3

from ..base.advent import *


class Solution(InputAsLinesSolution):
    _year = 2026
    _day = 7

    _is_debugging = False

    # straightforward using regexes and storing as complex numbers
    def Parse(self, input):
        locations = []

        for line in input:
            if match := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
                locations.append((match[1], "at", int(match[2]) + int(match[3]) * 1j))
            elif match := re.fullmatch(
                r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line
            ):
                locations.append(
                    (match[1], "from", (int(match[2]) + int(match[3]) * 1j, match[4]))
                )
            elif match := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
                locations.append((match[1], "between", (match[2], match[3])))

        return locations

    # using the cache trick used in prev years, we are going to revisit a lot of the positions
    def FindShovel(self, input):
        instructions = {
            name: (instruction, coords)
            for name, instruction, coords in self.Parse(input)
        }

        @functools.cache
        def position(name: str):
            instruction, coords = instructions[name]

            if instruction == "at":
                return coords
            elif instruction == "from":
                return position(coords[1]) + coords[0]
            elif instruction == "between":
                return (position(coords[0]) + position(coords[1])) / 2

        return f"{position("SHOVEL").real:g},{position("SHOVEL").imag:g}"

    # ofc I tried to just change SHOVEL by X but it couldnt find X :(
    # Part 1 can be solved recursively because SHOVEL's dependencies
    # eventually lead to locations with known absolute coordinates.
    #
    # Part 2 is different: X must be inferred from equations that may
    # need to be solved backwards or combined with other equations. (see sample.txt)
    # e.g
    # A is at 100,200
    # A is +10,+20 from X
    # this is A = X + (10,20) so X = A - (10,20) but my FindShovel only does the first and I cannot know when to reverse the equation
    #
    # also some locations also have multiple instructions, which the dictionary-based approach would overwrite
    # e.g. QHHJ is at 14286,15893
    #      QHHJ is between GHPN and WGCP
    #
    # with Z3 every location is a set of unknown coordinates baked into equations
    def FindBarrel(self, input):
        solver = z3.Solver()

        result = lambda S: z3.Reals(f"{S}_x {S}_y")

        # for z3 match is better than regex
        for instruction in input:
            match instruction.split():
                case [pos, "is", "at", coords]:
                    solver.add(
                        *(p == int(q) for p, q in zip(result(pos), coords.split(",")))
                    )
                case [pos, "is", offset, "from", other_pos]:
                    solver.add(
                        *(
                            p == q + int(r)
                            for p, q, r in zip(
                                result(pos), result(other_pos), offset.split(",")
                            )
                        )
                    )
                case [pos, "is", "between", other_pos1, "and", other_pos2]:
                    solver.add(
                        *(
                            p == (q + r) / 2
                            for p, q, r in zip(
                                result(pos), result(other_pos1), result(other_pos2)
                            )
                        )
                    )
                case _:
                    assert False

        assert solver.check() == z3.sat

        model = solver.model()

        return ",".join(model[value].as_string() for value in result("X"))

    def pt1(self, input):
        self.debug(input)

        return self.FindShovel(input)

    def pt2(self, input):
        self.debug(input)

        return self.FindBarrel(input)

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
