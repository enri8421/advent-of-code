import re
import sys

import numpy as np

lines = sys.stdin.read().splitlines()

max_x = 101
max_y = 103


R = []
for line in lines:
    matched = re.findall(r"[-+]?\d+", line.strip())
    p1, p2, v1, v2 = list(map(int, matched))
    R.append((p1, p2, v1, v2))


def explore(M, visited, i, j) -> int:
    if M[i, j] == 0:
        return 0
    if visited[i, j] != 0:
        return 0

    visited[i, j] = 1
    n, m = visited.shape
    res = M[i, j]
    if i > 0:
        res += explore(M, visited, i - 1, j)
    if i < n - 1:
        res += explore(M, visited, i + 1, j)
    if j > 0:
        res += explore(M, visited, i, j - 1)
    if j < m - 1:
        res += explore(M, visited, i, j + 1)
    return res


def largest_connected_component(M):
    visited = np.zeros_like(M)

    n, m = visited.shape
    res = 0
    for i in range(n):
        for j in range(m):
            res = max(res, explore(M, visited, i, j))
    return res


graph = []
for i in range(10_000):
    count = np.zeros((max_y, max_x))

    for p1, p2, v1, v2 in R:
        p1f = (p1 + i * v1) % max_x
        p2f = (p2 + i * v2) % max_y
        count[p2f, p1f] += 1

    conn = largest_connected_component(count)
    graph.append((i, conn))


# the tree appears at the time with the largest connected blob of robots
print(max(graph, key=lambda g: g[1])[0])
