import sys

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

lines = sys.stdin.read().splitlines()

total: int = 0
for line in lines:
    splitted = line.split(" ")
    b = np.array(list(map(int, splitted[-1].replace("{", "").replace("}", "").split(","))))
    buttons_str = [x.replace("(", "").replace(")", "") for x in splitted[1:-1]]
    buttons = [list(map(int, x.split(","))) for x in buttons_str]
    m, n = len(b), len(buttons)

    A = np.zeros((m, n))
    for i, rows in enumerate(buttons):
        A[rows, i] = 1

    rA = np.linalg.matrix_rank(A)
    if rA == n:
        x_f, _, _, _ = np.linalg.lstsq(A, b)
        x = x_f.round(0).astype(np.int32)
        assert np.linalg.norm(x_f - x) < 10e-5
    else:
        # integer program: minimize the number of presses sum(x), with A @ x == b and x >= 0
        res = milp(
            c=np.ones(n),
            constraints=LinearConstraint(A, b, b),
            integrality=np.ones(n),
            bounds=Bounds(0, np.inf),
        )
        assert res.success

        x = np.round(res.x).astype(np.int32)

    assert np.linalg.norm(A @ x - b) < 10e-5
    total += int(x.sum())

print(total)
