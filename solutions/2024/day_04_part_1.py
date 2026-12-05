import sys

lines = sys.stdin.read().splitlines()
M = [line.strip() for line in lines]


TARGET = "XMAS"

n = len(M)
assert len(M) > 0
m = len(M[0])


def find_at_positions(p: list[tuple[int, int]]):
    for t, (i, j) in zip(TARGET, p, strict=True):
        if (i < 0) or (i >= n):
            return 0
        if (j < 0) or (j >= m):
            return 0
        if t != M[i][j]:
            return 0
    return 1


def find_at_index(i: int, j: int):
    tot = 0
    for di in [-1, 0, 1]:
        for dj in [-1, 0, 1]:
            p = [(i + di * k, j + dj * k) for k in range(len(TARGET))]
            tot += find_at_positions(p)
    return tot


res = 0
for i in range(n):
    for j in range(m):
        res += find_at_index(i, j)


print(res)
