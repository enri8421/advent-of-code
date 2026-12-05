import collections
import sys

lines = sys.stdin.read().splitlines()
inventory = list(map(int, lines))
counter = collections.Counter(inventory)
i1, i2, i3 = [item for item, _ in counter.most_common()][-3:]

print(i1 * i2 * i3)
