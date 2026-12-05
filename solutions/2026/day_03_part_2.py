import itertools
import sys

M = sys.stdin.read().strip().splitlines()

assert (len(M) > 0) and (len(M[0]) > 0)
n, m = len(M), len(M[0])


P = {complex(j, i) for i, row in enumerate(M) for j, c in enumerate(row) if c == "#"}

result = 0
for p1, p2 in itertools.combinations(P, 2):  # p1, p2: a diagonal of the square
    d = p2 - p1  # vector of diagonal
    c = p1 + d / 2  # center

    p3 = c + d * 1j / 2
    p4 = c - d * 1j / 2
    if (p3 in P) and (p4 in P):
        result += 1


print(result // 2)
