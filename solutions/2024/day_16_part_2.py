import sys

import igraph as ig

lines = sys.stdin.read().splitlines()

L = []
for line in lines:
    L.append(line.strip())

n = len(L)
m = len(L[0])


def get_node_id(i, j, d):
    assert i >= 0
    assert i < n
    assert j >= 0
    assert j < m
    return (i * m + j) * 4 + d


def get_next_node(i, j, d):
    if d == 0:
        if i > 0:
            return (i - 1, j), L[i - 1][j]
        else:
            return None, "#"
    if d == 1:
        if j < m - 1:
            return (i, j + 1), L[i][j + 1]
        else:
            return None, "#"
    if d == 2:
        if i < n - 1:
            return (i + 1, j), L[i + 1][j]
        else:
            return None, "#"
    if d == 3:
        if j > 0:
            return (i, j - 1), L[i][j - 1]
        else:
            return None, "#"
    raise AssertionError


edges = []

weights = []
start_loc, end_loc = None, None
for i in range(n):
    for j in range(m):
        val = L[i][j]
        if val == "#":
            continue
        elif val == "S":
            start_loc = (i, j)
        elif val == "E":
            end_loc = (i, j)
        for d in [0, 1, 2, 3]:
            node = get_node_id(i, j, d)
            neighbor1 = get_node_id(i, j, (d + 1) % 4)
            edges.append((node, neighbor1))
            weights.append(1000)
            neighbor2 = get_node_id(i, j, (d - 1) % 4)
            edges.append((node, neighbor2))
            weights.append(1000)

            n_idx, n_val = get_next_node(i, j, d)
            if n_val != "#":
                assert n_idx is not None
                neighbor3 = get_node_id(*n_idx, d)
                edges.append((node, neighbor3))
                weights.append(1)
assert start_loc is not None
assert end_loc is not None

source_id = get_node_id(*start_loc, 1)
end_ids = [get_node_id(*end_loc, d) for d in [0, 1, 2, 3]]

g = ig.Graph(
    n=get_node_id(n - 1, m - 1, 3), edges=edges, edge_attrs={"weight": weights}, directed=True
)

shortest_paths = g.distances(source=source_id, target=end_ids, weights=g.es["weight"])[0]


minimum_path = min(shortest_paths)

node_in_shortest_paths = set()
for end_id, min_path_length in zip(end_ids, shortest_paths, strict=True):
    if min_path_length != minimum_path:
        continue
    node_in_shortest_paths.update(
        *g.get_all_shortest_paths(source_id, to=end_id, weights=g.es["weight"])
    )


pos_n_shortest_path = {node_id // 4 for node_id in node_in_shortest_paths}
pos_n_shortest_path2 = {
    (((node_id // 4) // m), ((node_id // 4) % m)) for node_id in node_in_shortest_paths
}


print(len(pos_n_shortest_path))
