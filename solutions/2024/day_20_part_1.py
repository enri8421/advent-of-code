import collections
import sys

import igraph as ig

lines = sys.stdin.read().splitlines()

sys.setrecursionlimit(10_000)

L = []
for line in lines:
    L.append(list(line.strip()))


n = len(L)
m = len(L[0])

edges = []
G = collections.defaultdict(list)


def get_node_id(i, j):
    return i * m + j


def get_pass_node_id(node_id):
    return node_id + (n * m)


def get_next_node(i, j):
    if i > 0:
        yield (i - 1, j)
    if i < n - 1:
        yield (i + 1, j)
    if j > 0:
        yield (i, j - 1)
    if j < n - 1:
        yield (i, j + 1)


start, end = None, None
for i in range(n):
    for j in range(m):
        value = L[i][j]
        v = get_node_id(i, j)
        v2 = get_pass_node_id(v)
        start = v if value == "S" else start
        end = v if value == "E" else end
        for i1, j1 in get_next_node(i, j):
            other_value = L[i1][j1]
            u = get_node_id(i1, j1)
            u2 = get_pass_node_id(u)
            if (value != "#") and (other_value != "#"):
                edges.append((v, u))
                G[v].append(u)
                G[v2].append(u2)
            if (value == "#") and (other_value != "#"):
                G[v2].append(u2)
            if (value != "#") and (other_value == "#"):
                G[v].append(u2)
            if (value == "#") and (other_value == "#"):
                pass


assert start is not None
assert end is not None

end2 = get_pass_node_id(end)

g = ig.Graph(n=get_node_id(n - 1, m - 1), edges=edges, directed=True)
shortest_path = g.distances(source=start, target=end)[0][0]

visited = [False] * (n * m * 2)


def bfs(curr, steps):
    if steps > shortest_path - 100:
        return 0
    if curr == end2:
        return 1
    visited[curr] = True
    n_of_path = 0
    for next in G[curr]:
        if not visited[next]:
            n_of_path += bfs(next, steps + 1)
    visited[curr] = False
    return n_of_path


print(bfs(start, 0))
