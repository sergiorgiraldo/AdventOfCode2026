# puzzle prompt: https://adventofcode.com/2026/day/11

import time

from ..base.advent import *


class Solution(InputAsLinesSolution):
    _year = 2026
    _day = 11
    _is_debugging = False

    def Parse(self, input):
        software = []

        for line in input:
            tokens = line.split()
            is_addition = tokens[2] == "acc"
            operand = int(tokens[4] if is_addition else tokens[2])
            operator, threshold = (
                (tokens[7], int(tokens[8])) if len(tokens) > 5 else (None, 0)
            )
            software.append((is_addition, operand, operator, threshold))

        return software

    def GetPiLocation(self, input):
        accumulator = 2026  # magic number from the puzzle
        software = self.Parse(input)

        for is_addition, operand, operator, threshold in software:
            if (operator == "<" and accumulator >= threshold) or (
                operator == ">" and accumulator <= threshold
            ):
                continue
            accumulator = (
                accumulator + operand if is_addition else operand - accumulator
            )

        return accumulator

    # union overlapping or adjacent inclusive integer intervals
    def Merge(self, intervals):
        merged_intervals = []

        for lower, upper in sorted(intervals):
            if merged_intervals and lower <= merged_intervals[-1][1] + 1:
                previous_lower, previous_upper = merged_intervals[-1]
                merged_intervals[-1] = (previous_lower, max(previous_upper, upper))
            else:
                merged_intervals.append((lower, upper))

        return merged_intervals

    # I need to find all inputs that could produce 2026. Rather than trying arbitrary starting IDs, start with the interval [(2026, 2026)]
    # and undo instructions from last to first.
    #
    # before reversing an instruction, ``possible_values`` is the union of all accumulator values immediately *after* that
    # instruction from which the remaining program finishes at 2026.
    # After reversing it, the intervals describe possible values immediately *before* the instruction.
    # For each output interval [a, b], consider two possible paths:
    #
    # 1. Instruction executed. Invert its arithmetic to recover the input interval. For ``acc = acc + X``, the inverse is [a-X, b-X].
    #     For ``acc = X - acc``, it is [X-b, X-a], with endpoints reversed because subtraction flips their order. Intersect this inverse
    #     with the condition's *true* region, since the instruction only executes there. For ``acc < Y`` that region ends at Y-1; for
    #     ``acc > Y`` it begins at Y+1. Without a condition, all inputs are eligible.
    # 2. Instruction skipped. This is possible only for conditional instructions. The accumulator stays unchanged, so the input
    #     interval equals the output interval intersected with the condition's *false* region. Thus ``acc < Y`` contributes values
    #     >= Y, and ``acc > Y`` contributes values <= Y.
    #
    # Both paths may contribute predecessors to the same output interval. For example, reversing ``acc = acc + 10 if acc < 100`` for output
    # 105 gives predecessor 95 (executed) and 105 (skipped). Neither can be discarded.
    # Merge overlapping or adjacent intervals after each instruction keeps the representation compact and prevents duplicate
    # predecessors from being counted twice. Once all instructions have been reversed, each remaining integer is a valid starting location.
    # The inclusive interval [a, b] contains b-a+1 such integers.
    def FindOtherLocations(self, input):
        SEARCH_BOUND = (
            10**18
        )  # just big (funny, I started with 10**9, it was good for day 10, and got no answer)

        software = self.Parse(input)
        possible_values = [(2026, 2026)]  # magic number from the puzzle

        for is_addition, operand, operator, threshold in reversed(software):
            condition_lower = -SEARCH_BOUND
            condition_upper = SEARCH_BOUND
            if operator == "<":
                condition_upper = threshold - 1
            elif operator == ">":
                condition_lower = threshold + 1

            predecessor_intervals = []
            for output_lower, output_upper in possible_values:
                # Preimage when the instruction executes.
                if is_addition:
                    input_lower = output_lower - operand
                    input_upper = output_upper - operand
                else:
                    input_lower = operand - output_upper
                    input_upper = operand - output_lower

                valid_lower = max(input_lower, condition_lower)
                valid_upper = min(input_upper, condition_upper)
                if valid_lower <= valid_upper:
                    predecessor_intervals.append((valid_lower, valid_upper))

                # Preimage when a conditional instruction is skipped.
                if operator == "<" and max(output_lower, threshold) <= output_upper:
                    predecessor_intervals.append(
                        (max(output_lower, threshold), output_upper)
                    )
                elif operator == ">" and output_lower <= min(output_upper, threshold):
                    predecessor_intervals.append(
                        (output_lower, min(output_upper, threshold))
                    )

            possible_values = self.Merge(predecessor_intervals)

        return sum(upper - lower + 1 for lower, upper in possible_values)

    def pt1(self, input):
        self.debug(input)

        return self.GetPiLocation(input)

    def pt2(self, input):
        self.debug(input)

        return self.FindOtherLocations(input)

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
