import collections
import graphlib
import sys

lines = sys.stdin.read().splitlines()
it = iter(lines)

successors = collections.defaultdict(set)
predecessors = collections.defaultdict(set)

for line in it:
    if line == "":
        break
    x, y = line.strip().split("|")
    successors[x].add(y)
    predecessors[y].add(x)


def _fix_order(pages: list[str]):
    topological_sorter = graphlib.TopologicalSorter()
    for page in pages:
        local_pred = list(successors[page] & set(pages))
        topological_sorter.add(page, *local_pred)
    return [*topological_sorter.static_order()]


res = 0
for line in it:
    pages = line.strip().split(",")
    assert len(pages) % 2 == 1
    for idx, page in enumerate(pages):
        if successors[page] & set(pages[:idx]):
            fixed = _fix_order(pages)
            middle = len(pages) // 2
            res += int(fixed[middle])
            break

print(res)
