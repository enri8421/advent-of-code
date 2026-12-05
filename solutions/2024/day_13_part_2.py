import re
import sys

lines = sys.stdin.read().splitlines()


def solve(A, B, T):
    coef = B[0] / B[1]

    a = A[0] - A[1] * coef
    t = T[0] - T[1] * coef

    x = round(t / a, 3)
    if int(x) != x:
        return None

    y = (T[1] - A[1] * x) / B[1]

    return x * 3 + y


def _get_tuple(info: str) -> tuple[int, ...]:
    return tuple(map(int, re.findall("[0-9]+", info)))


res = 0
it = iter(lines)
for line in it:
    A = _get_tuple(line.strip())
    B = _get_tuple(next(it).strip())
    T = _get_tuple(next(it).strip())
    next(it, None)
    T = (T[0] + 10000000000000, T[1] + 10000000000000)
    cost = solve(A, B, T)
    if cost is not None:
        res += cost

print(int(res))
