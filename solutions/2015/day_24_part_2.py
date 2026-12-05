import math
import sys

lines = sys.stdin.read().splitlines()

gifts = list(map(int, lines))

N_SPLIT = 4

assert sum(gifts) % N_SPLIT == 0
TARGET = sum(gifts) // N_SPLIT


MEMORY: dict[tuple[int, int], list[tuple[int, ...]]] = {}


def get_splits2(i: int, total: int) -> list[tuple[int, ...]]:
    """Return all possible ways to reach target using package from gift[i:]"""
    if (i, total) in MEMORY:
        return MEMORY[(i, total)]
    if i == len(gifts):
        return [()] if total == TARGET else []

    gi = gifts[i]
    response = list(get_splits2(i + 1, total))
    response += [(*e, gi) for e in get_splits2(i + 1, total + gi)]
    MEMORY[(i, total)] = response
    return response


def criteria(group: tuple[int, ...]):
    assert sum(group) == TARGET
    return len(group), math.prod(group)


groups = sorted(get_splits2(0, 0), key=criteria)
print(math.prod(groups[0]))

# NOTE: We should check that two other groups exists such that they are disjoint and they
# form the total set
