import collections
import sys

lines = sys.stdin.read().splitlines()

L = []
for line in lines:
    L.append(list(line.strip()))

n = len(L)
m = len(L[0])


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
G = collections.defaultdict(set)
for i in range(n):
    for j in range(m):
        value = L[i][j]
        start = (i, j) if value == "S" else start
        end = (i, j) if value == "E" else end
        for i1, j1 in get_next_node(i, j):
            if (value != "#") and (L[i1][j1] != "#"):
                G[(i, j)].add((i1, j1))

assert start is not None
assert end is not None

dist = 0

main_path = {0: start}
dist = 1
curr_node = start
prev_node = None
while True:
    node = next(iter(G[curr_node] - {prev_node}))
    main_path[dist] = node
    dist += 1
    if node == end:
        break
    prev_node = curr_node
    curr_node = node

res = 0


for d1 in range(dist):
    node1 = main_path[d1]
    for d2 in range(dist):
        node2 = main_path[d2]
        length = abs(node1[0] - node2[0]) + abs(node1[1] - node2[1])
        if length > 20:
            continue
        saved = (dist - 1) - (d1 + length + ((dist - 1) - d2))
        if saved >= 100:
            res += 1


print(res)
