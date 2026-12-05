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


def _sorted(*us):
    return tuple(sorted(us))


def powerset(iterable):
    "powerset([1,2,3]) --> () (1,) (2,) (3,) (1,2) (1,3) (2,3) (1,2,3)"
    s = list(iterable)
    return itertools.chain.from_iterable(itertools.combinations(s, r) for r in range(len(s) + 1))


group_count = collections.defaultdict(int)

for u, vs in G.items():
    for group in (_sorted(u, *p) for p in powerset(vs)):
        group_count[group] += 1


max_size = 0
best_group = None
for group, count in group_count.items():
    size = len(group)
    if count != size:
        continue
    if size > max_size:
        best_group = group
        max_size = size


assert best_group is not None
print(",".join(id_to_name(m) for m in best_group))
