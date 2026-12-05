import collections
import itertools
import sys

lines = sys.stdin.read().splitlines()

n1 = ord("z") - ord("a") + 1
n = n1 * n1


def name_to_id(name):
    return (ord(name[0]) - ord("a")) * n1 + (ord(name[1]) - ord("a"))


def id_to_name(v):
    v1, v2 = v // n1, v % n1
    return chr(v1 + ord("a")) + chr(v2 + ord("a"))


G = collections.defaultdict(set)


for line in lines:
    u_s, v_s = line.strip().split("-")
    u = name_to_id(u_s)
    v = name_to_id(v_s)
    G[u].add(v)
    G[v].add(u)


def _sorted(u, v1, v2):
    return tuple(sorted([u, v1, v2]))


group_count = collections.defaultdict(int)

for u, vs in G.items():
    for group in (_sorted(u, *p) for p in itertools.combinations(vs, 2)):
        group_count[group] += 1
res = 0
for group, count in group_count.items():
    if count != 3:
        continue
    if all(id_to_name(m)[0] != "t" for m in group):
        continue
    res += 1

print(res)
