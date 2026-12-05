import sys

lines = sys.stdin.read().splitlines()
M = [line.strip() for line in lines]


n = len(M)
assert len(M) > 0
m = len(M[0])


def find_at_positions(p: list[tuple[int, int]]):
    for t, (i, j) in zip("MAS", p, strict=True):
        if (i < 0) or (i >= n):
            return False
        if (j < 0) or (j >= m):
            return False
        if t != M[i][j]:
            return False
    return True


def find_at_index(i: int, j: int):

    p1 = [(i - 1, j - 1), (i, j), (i + 1, j + 1)]
    p2 = [(i - 1, j + 1), (i, j), (i + 1, j - 1)]
    p3 = list(reversed(p1))
    p4 = list(reversed(p2))

    f1 = find_at_positions(p1)
    f2 = find_at_positions(p2)
    f3 = find_at_positions(p3)
    f4 = find_at_positions(p4)

    f = (f2 or f4) and (f1 or f3)
    return bool(f)


res = 0
for i in range(n):
    for j in range(m):
        res += find_at_index(i, j)


print(res)
