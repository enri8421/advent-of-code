import sys

import igraph as ig
import numpy as np

lines = sys.stdin.read().splitlines()

n = 71
M = np.zeros((n, n))

for idx, line in enumerate(lines):
    if idx == 1024:
        break
    x, y = line.strip().split(",")
    M[int(y), int(x)] = 1


def get_next_node(i, j):
    if i > 0:
        yield (i - 1, j)
    if i < n - 1:
        yield (i + 1, j)
    if j > 0:
        yield (i, j - 1)
    if j < n - 1:
        yield (i, j + 1)


def get_n(i, j):
    for i1, j1 in get_next_node(i, j):
        if M[i1, j1] == 0:
            yield (i1, j1)


def get_node_id(i, j):
    return i * n + j


edges = []
for i in range(n):
    for j in range(n):
        if M[i, j] == 1:
            continue
        for i1, j1 in get_n(i, j):
            edges.append((get_node_id(i, j), get_node_id(i1, j1)))

g = ig.Graph(n=get_node_id(n - 1, n - 1), edges=edges, directed=True)

shortest_paths = g.distances(source=get_node_id(0, 0), target=get_node_id(n - 1, n - 1))[0][0]
print(shortest_paths)
