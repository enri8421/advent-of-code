import sys

import numpy as np

lines = sys.stdin.read().splitlines()

n = 71
M = np.zeros((n, n))
positions = []

for line in lines:
    x, y = line.strip().split(",")
    M[int(y), int(x)] = 1
    positions.append((int(y), int(x)))


class DisJointSets:
    def __init__(self, N):
        self._parents = list(range(N))
        self._ranks = [1 for _ in range(N)]

    def find(self, u):
        while u != self._parents[u]:
            self._parents[u] = self._parents[self._parents[u]]
            u = self._parents[u]
        return u

    def connected(self, u, v):
        return self.find(u) == self.find(v)

    def union(self, u, v):
        root_u, root_v = self.find(u), self.find(v)
        if root_u == root_v:
            return
        if self._ranks[root_u] > self._ranks[root_v]:
            self._parents[root_v] = root_u
        elif self._ranks[root_v] > self._ranks[root_u]:
            self._parents[root_u] = root_v
        else:
            self._parents[root_u] = root_v
            self._ranks[root_v] += 1
        return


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


uf = DisJointSets(n * n)
for i in range(n):
    for j in range(n):
        if M[i, j] == 1:
            continue
        for i1, j1 in get_n(i, j):
            uf.union(get_node_id(i, j), get_node_id(i1, j1))

start = get_node_id(0, 0)
end = get_node_id(n - 1, n - 1)

assert not uf.connected(start, end)

for i, j in reversed(positions):
    M[i, j] = 0
    for i1, j1 in get_n(i, j):
        uf.union(get_node_id(i, j), get_node_id(i1, j1))
    if uf.connected(start, end):
        break

print(f"{j},{i}")
