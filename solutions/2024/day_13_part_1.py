import re
import sys

lines = sys.stdin.read().splitlines()


def vec_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def min_none(v1, v2):
    if v1 is None:
        return v2
    if v2 is None:
        return v1
    return min(v1, v2)


def solve(A, B, T):

    memory = {}

    def find(curr, spent):
        if curr == T:
            return spent
        if curr[0] > T[0]:
            return None
        if curr[1] > T[1]:
            return None

        if curr in memory:
            return memory[curr]

        cost_a = find(vec_add(curr, A), spent + 3)
        cost_b = find(vec_add(curr, B), spent + 1)

        cost = min_none(cost_a, cost_b)
        memory[curr] = cost
        return cost

    return find((0, 0), 0)


def _get_tuple(info: str) -> tuple[int, ...]:
    return tuple(map(int, re.findall("[0-9]+", info)))


res = 0
it = iter(lines)
for line in it:
    A = _get_tuple(line.strip())
    B = _get_tuple(next(it).strip())
    T = _get_tuple(next(it).strip())
    next(it, None)

    cost = solve(A, B, T)
    if cost is not None:
        res += cost

print(res)
