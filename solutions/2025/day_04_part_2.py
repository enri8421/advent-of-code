import sys

lines = sys.stdin.read().splitlines()

M = [list(line.strip()) for line in lines]

n, m = len(M), len(M[0])


def in_bound(i: int, max_i: int):
    return (i >= 0) and (i < max_i)


def get_close(i: int, j: int):
    for di in [-1, 0, 1]:
        for dj in [-1, 0, 1]:
            if ((di == 0) + (dj == 0) != 2) and in_bound(i + di, n) and in_bound(j + dj, m):
                yield (i + di, j + dj)


count: int = 0
while True:
    removed = False
    for i in range(n):
        for j in range(m):
            if M[i][j] == "@":
                n_close = sum(M[i1][j1] == "@" for i1, j1 in get_close(i, j))
                if n_close < 4:
                    M[i][j] = "."
                    count += 1
                    removed = True
    if not removed:
        break

print(count)
