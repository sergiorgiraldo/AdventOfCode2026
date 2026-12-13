from fractions import Fraction as Fr

# X Matrix
#      xa  xb  xd  xc  xe  xf  xs  xg  xh | RHS
#     ------------------------------------|------
# R1    1   0   0   0   0   0   0   0   0 | 10606
# R2   -1   1   0   0   0   0   0   0   0 |    17
# R3    0   0   0   0   1   0   0   0   0 | 10379
# R4    0   0   0   0   0   1   0   0   0 |  9960
# R5    0  -1   2   0  -1   0   0   0   0 |     0
# R6    0   0  -1   1   0   0   0   0   0 |   -91
# R7    0   0   0  -1   0  -1   2   0   0 |     0
# R8    0   0   0   0   0   0   0   1  -1 |     0

# Y Matrix
#      ya  yb  yd  yc  ye  yf  ys  yg  yh | RHS
#     ------------------------------------|------
# R1    1   0   0   0   0   0   0   0   0 | 13707
# R2   -1   1   0   0   0   0   0   0   0 |  -161
# R3    0   0   0   0   1   0   0   0   0 | 13888
# R4    0   0   0   0   0   1   0   0   0 | 13817
# R5    0  -1   2   0  -1   0   0   0   0 |     0
# R6    0   0  -1   1   0   0   0   0   0 |    60
# R7    0   0   0  -1   0  -1   2   0   0 |     0
# R8    0   0   0   0   0   0   0   1  -1 |     0

# Known values
xa, ya = 10606, 13707
xe, ye = 10379, 13888
xf, yf = 9960, 13817

# Unknown order: xb, yb, xd, yd, xc, yc, xshovel, yshovel
# Each row: coefficients for the 8 unknowns, then the constant on the right
# Equation form: coeffs · x = rhs
rows = [
    # xb = xa + 17
    [1, 0, 0, 0, 0, 0, 0, 0,  xa + 17],
    # yb = ya - 161
    [0, 1, 0, 0, 0, 0, 0, 0,  ya - 161],
    # xd = (xe + xb)/2  ->  xd - xb/2 = xe/2
    [-Fr(1,2), 0, 1, 0, 0, 0, 0, 0,  Fr(xe, 2)],
    # yd = (ye + yb)/2  ->  yd - yb/2 = ye/2
    [0, -Fr(1,2), 0, 1, 0, 0, 0, 0,  Fr(ye, 2)],
    # xc = xd - 91
    [0, 0, -1, 0, 1, 0, 0, 0,  -91],
    # yc = yd + 60
    [0, 0, 0, -1, 0, 1, 0, 0,  60],
    # xshovel = (xf + xc)/2  ->  xshovel - xc/2 = xf/2
    [0, 0, 0, 0, -Fr(1,2), 0, 1, 0,  Fr(xf, 2)],
    # yshovel = (yf + yc)/2  ->  yshovel - yc/2 = yf/2
    [0, 0, 0, 0, 0, -Fr(1,2), 0, 1,  Fr(yf, 2)],
]

def gauss_solve(rows):
    """Gaussian elimination with exact fractions. Square, nonsingular syshoveltems only."""
    n = len(rows)
    M = [[Fr(v) for v in r] for r in rows]
    for col in range(n):
        # Find a pivot row
        pivot = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[pivot] = M[pivot], M[col]
        # Normalize pivot row
        p = M[col][col]
        M[col] = [v / p for v in M[col]]
        # Eliminate this column from all other rows
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [a - f * b for a, b in zip(M[r], M[col])]
    return [M[i][n] for i in range(n)]

names = ["xb", "yb", "xd", "yd", "xc", "yc", "xshovel", "yshovel"]
solution = gauss_solve(rows)
for name, val in zip(names, solution):
    print(f"{name} = {float(val):.4f}" if val.denominator != 1 else f"{name} = {val}")