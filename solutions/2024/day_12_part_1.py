import collections
import sys

lines = sys.stdin.read().splitlines()


garden = []

for line in lines:
    garden.append(line.strip())

n = len(garden)
assert n > 0
m = len(garden[0])


def get_neighbor(i, j):
    if i > 0:
        yield (i - 1, j), garden[i - 1][j]
    else:
        yield None, "-"
    if i < n - 1:
        yield (i + 1, j), garden[i + 1][j]
    else:
        yield None, "-"

    if j > 0:
        yield (i, j - 1), garden[i][j - 1]
    else:
        yield None, "-"
    if j < m - 1:
        yield (i, j + 1), garden[i][j + 1]
    else:
        yield None, "-"


perimeter = collections.defaultdict(int)

component = {}
curr_area_idx = 1
for i in range(n):
    for j in range(m):
        curr = garden[i][j]
        same_neigh = []
        for index, value in get_neighbor(i, j):
            if value == curr:
                same_neigh.append(index)
            else:
                perimeter[(i, j)] += 1
        r = next((idx for idx in same_neigh if idx in component), None)
        if r is None:
            component[(i, j)] = curr_area_idx
            curr_area_idx += 1
        else:
            area_idx = component[r]
            component[(i, j)] = area_idx
            related_areas = {component[i] for i in same_neigh if i in component} - {area_idx}
            for k, v in component.items():
                if v in related_areas:
                    component[k] = area_idx


res = 0

for area_id in set(component.values()):
    members = {k for k, v in component.items() if v == area_id}
    res += sum(perimeter[m] for m in members) * len(members)


print(res)
