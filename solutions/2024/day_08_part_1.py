import collections
import itertools
import sys

lines = sys.stdin.read().splitlines()

antennas = collections.defaultdict(list)


for i, line in enumerate(lines):
    line = line.strip()
    for j, freq in enumerate(line):
        if freq != ".":
            antennas[freq].append((i, j))

max_i, max_j = len(lines) - 1, len(lines[-1].strip()) - 1

res_locations = set()
for locations in antennas.values():
    for x, y in itertools.combinations(locations, 2):
        v = (y[0] - x[0], y[1] - x[1])
        res_locations.add((x[0] - v[0], x[1] - v[1]))
        res_locations.add((y[0] + v[0], y[1] + v[1]))


res = 0
for x1, x2 in res_locations:
    if (x1 < 0) or (x1 > max_i):
        continue
    if (x2 < 0) or (x2 > max_j):
        continue
    res += 1


print(res)
