import collections
import sys

lines = sys.stdin.read().splitlines()

xs = []
y_count = collections.defaultdict(int)

for line in lines:
    x, y = line.removesuffix("\n").split("   ")
    xs.append(int(x))
    y_count[int(y)] += 1


res = sum(y_count[x] * x for x in xs)
print(res)
