import sys

import numpy as np

lines = sys.stdin.read().splitlines()

maps = []
current_map = []

for line in lines:
    content = line.strip()
    if content == "":
        maps.append(current_map)
        current_map = []
        continue
    current_row = [int(x == "#") for x in content]
    current_map.append(current_row)
maps.append(current_map)


M = np.array(maps)

is_key = M[:, 0].sum(axis=1) <= M[:, -1].sum(axis=1)
L = M[~is_key].sum(axis=1) - 1
K = M[is_key].sum(axis=1) - 1

res = 0
for k in K:
    for l in L:
        res += np.all(k + l <= 5)
print(res)
