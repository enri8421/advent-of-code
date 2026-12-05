import collections
import sys

lines = sys.stdin.read().splitlines()
it = iter(lines)

successors = collections.defaultdict(set)

for line in it:
    if line == "":
        break
    x, y = line.strip().split("|")
    successors[x].add(y)


res = 0
for line in it:
    pages = line.strip().split(",")
    assert len(pages) % 2 == 1
    for idx, page in enumerate(pages):
        if successors[page] & set(pages[:idx]):
            break
    else:
        middle = len(pages) // 2
        res += int(pages[middle])

print(res)
