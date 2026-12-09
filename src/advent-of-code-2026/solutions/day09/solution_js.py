# puzzle prompt: https://adventofcode.com/2026/day/9
import time

from ..base.advent import *


class Solution(InputAsLinesSolution):
    _year = 2026
    _day = 9
    _is_debugging = False

    def pt1(self, input):
        grid = [list(line) for line in input]
        h, w = len(grid), len(grid[0])
        final_len = sum(cell != "#" for row in grid for cell in row)
        changed = set()

        def print_map(m):
            self.debug("\n".join("".join(row) for row in m))

        def find_blocked(m, y, x):
            top = y == 0 or m[y - 1][x] in "LJ-#"
            bottom = y == h - 1 or m[y + 1][x] in "F7-#"
            left = x == 0 or m[y][x - 1] in "7J|#"
            right = x == w - 1 or m[y][x + 1] in "FL|#"
            return top, right, bottom, left, sum((top, bottom, left, right))

        def find_conn(m, y, x):
            up = y > 0 and m[y - 1][x] in "F7|"
            down = y < h - 1 and m[y + 1][x] in "LJ|"
            left = x > 0 and m[y][x - 1] in "FL-"
            right = x < w - 1 and m[y][x + 1] in "7J-"
            return up, down, left, right, sum((up, down, left, right))

        def propagate(m):
            modified = False
            for y in range(h):
                for x in range(w):
                    if m[y][x] != ".":
                        continue
                    bt, br, bb, bl, bc = find_blocked(m, y, x)
                    if bc >= 2:
                        if bc > 2:
                            raise ValueError("e")
                        if bt and bb:
                            m[y][x] = "-"
                        if bl and br:
                            m[y][x] = "|"
                        if bt and bl:
                            m[y][x] = "F"
                        if bl and bb:
                            m[y][x] = "L"
                        if bb and br:
                            m[y][x] = "J"
                        if br and bt:
                            m[y][x] = "7"
                    else:
                        cu, cd, cl, cr, cc = find_conn(m, y, x)
                        if cc < 2:
                            continue
                        if cc > 2:
                            raise ValueError("e")
                        if cl and cr:
                            m[y][x] = "-"
                        if cu and cd:
                            m[y][x] = "|"
                        if cr and cd:
                            m[y][x] = "F"
                        if cu and cr:
                            m[y][x] = "L"
                        if cl and cu:
                            m[y][x] = "J"
                        if cd and cl:
                            m[y][x] = "7"
                    changed.add(y * 1000 + x)
                    modified = True
            return modified

        while propagate(grid):
            pass

        def cycle_check(m, y, x):
            stack = [(-1, y, x)]
            i = 0
            while stack:
                i += 1
                if i >= final_len:
                    self.debug("done")
                    return False
                ld, ty, tx = stack.pop()
                if (ty, tx) == (y, x) and ld != -1:
                    return True
                if m[y][x] == ".":  # Original JavaScript condition
                    continue
                changed.discard(ty * 1000 + tx)
                if ld != 2 and m[ty][tx] in "F7|":
                    stack.append((0, ty + 1, tx))
                if ld != 3 and m[ty][tx] in "FL-":
                    stack.append((1, ty, tx + 1))
                if ld != 0 and m[ty][tx] in "LJ|":
                    stack.append((2, ty - 1, tx))
                if ld != 1 and m[ty][tx] in "7J-":
                    stack.append((3, ty, tx - 1))
            return False

        def try_map(y, x, char):
            changed.clear()
            candidate = [row[:] for row in grid]
            candidate[y][x] = char
            try:
                while propagate(candidate):
                    pass
                for pos in list(changed):
                    py, px = divmod(pos, 1000)
                    if cycle_check(candidate, py, px):
                        return None
                return candidate
            except ValueError as exc:
                if str(exc) != "e":
                    raise
                return None

        def p2main():
            nonlocal grid
            modified = False
            for y in range(h):
                for x in range(w):
                    if grid[y][x] != ".":
                        continue
                    bu, br, bd, bl, _ = find_blocked(grid, y, x)
                    cu, cd, cl, cr, _ = find_conn(grid, y, x)
                    options = []
                    if not bu and not bd and not cl and not cr:
                        options.append("|")
                    if not bl and not br and not cu and not cd:
                        options.append("-")
                    if not bu and not br and not cl and not cd:
                        options.append("L")
                    if not br and not bd and not cu and not cl:
                        options.append("F")
                    if not bd and not bl and not cr and not cu:
                        options.append("7")
                    if not bl and not bu and not cd and not cr:
                        options.append("J")
                    maps = [
                        candidate
                        for char in options
                        if (candidate := try_map(y, x, char)) is not None
                    ]
                    if len(maps) == 1:
                        grid = maps[0]
                        modified = True
            return modified

        self.debug("gothere")
        for i in range(1, 50):
            done = p2main()
            self.debug(i)
            print_map(grid)
            if not done:
                break

        multipliers = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
        return sum(
            multipliers.get(grid[y][x], 0) * (1 + y + 1000 * x)
            for y in range(h)
            for x in range(w)
        )

    def pt2(self, input):
        self.debug(input)
        return ""

    def part_1(self):
        start_time = time.time()
        res = self.pt1(self.input)
        end_time = time.time()
        self.solve("1", res, (end_time - start_time))

    def part_2(self):
        start_time = time.time()
        res = self.pt2(self.input)
        end_time = time.time()
        # self.solve('2', res, (end_time - start_time))


if __name__ == "__main__":
    solution = Solution()
    solution.part_1()
    # solution.part_2()
