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
        yield (i - 1, j), garden[i - 1][j], ("n", i - 1, j)
    else:
        yield (i - 1, j), "-", ("n", i - 1, j)
    if i < n - 1:
        yield (i + 1, j), garden[i + 1][j], ("s", i + 1, j)
    else:
        yield (i + 1, j), "-", ("s", i + 1, j)

    if j > 0:
        yield (i, j - 1), garden[i][j - 1], ("w", j - 1, i)
    else:
        yield (i, j - 1), "-", ("w", j - 1, i)
    if j < m - 1:
        yield (i, j + 1), garden[i][j + 1], ("e", j + 1, i)
    else:
        yield (i, j + 1), "-", ("e", j + 1, i)


perimeter = collections.defaultdict(list)

component = {}
curr_area_idx = 1
for i in range(n):
    for j in range(m):
        curr = garden[i][j]
        same_neigh = []
        for index, value, dir in get_neighbor(i, j):
            if value == curr:
                same_neigh.append(index)
            else:
                perimeter[(i, j)].append(dir)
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
    perimeters = sorted(p for m in members for p in perimeter[m])

    p = 0
    curr_d, curr_i, curr_j = None, None, 0
    for d, i, j in perimeters:
        if d != curr_d:
            p += 1
            curr_d, curr_i, curr_j = d, i, j
        elif i != curr_i:
            p += 1
            curr_i, curr_j = i, j
        elif curr_j + 1 != j:
            p += 1
        curr_j = j

    res += p * len(members)


print(res)
