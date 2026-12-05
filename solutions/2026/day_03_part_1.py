import sys

M = sys.stdin.read().strip().splitlines()

assert (len(M) > 0) and (len(M[0]) > 0)
n, m = len(M), len(M[0])

result = 0

for i in range(n):
    for j in range(m):
        max_l = min(n - i, m - j)
        for l in range(1, max_l):
            corners = (
                M[i][j],
                M[i + l][j],
                M[i][j + l],
                M[i + l][j + l],
            )
            if all(corner == "#" for corner in corners):
                result += 1


print(result)
