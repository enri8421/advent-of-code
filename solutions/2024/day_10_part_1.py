import sys

lines = sys.stdin.read().splitlines()

M = []

for line in lines:
    M.append(list(map(int, line.strip())))

n = len(M)
assert n > 0
m = len(M[0])

S = []
for i in range(n):
    s = []
    for j in range(m):
        s.append({(i, j)} if M[i][j] == 9 else set())
    S.append(s)


def get_next(i, j):
    if i > 0:
        yield (i - 1, j)
    if i < n - 1:
        yield (i + 1, j)
    if j > 0:
        yield (i, j - 1)
    if j < m - 1:
        yield (i, j + 1)


for k in [8, 7, 6, 5, 4, 3, 2, 1, 0]:
    new_S = []
    for i in range(n):
        s = []
        for j in range(m):
            r = set()
            if M[i][j] == k:
                for i1, j1 in get_next(i, j):
                    if M[i1][j1] == k + 1:
                        r |= S[i1][j1]
            s.append(r)
        new_S.append(s)

    S = new_S
res = 0

for i in range(n):
    for j in range(m):
        res += len(S[i][j])

print(res)
