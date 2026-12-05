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


def in_boundary(x):
    x1, x2 = x
    if (x1 < 0) or (x1 > i):
        return False
    return not ((x2 < 0) or (x2 > j))


def v_add(x, k, y):
    """x + k*y"""
    return (x[0] + k * y[0], x[1] + k * y[1])


res_locations = set()
for locations in antennas.values():
    for x, y in itertools.combinations(locations, 2):
        v = v_add(y, -1, x)
        k = 0
        while True:
            l = v_add(x, -k, v)
            if in_boundary(l):
                res_locations.add(l)
            else:
                break
            k += 1
        k = 0
        while True:
            l = v_add(y, k, v)
            if in_boundary(l):
                res_locations.add(l)
            else:
                break
            k += 1


print(len(res_locations))
