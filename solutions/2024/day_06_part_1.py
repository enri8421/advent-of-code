import sys

lines = sys.stdin.read().splitlines()

obstacles = set()

pos = None
for i, line in enumerate(lines):
    line = line.strip()
    for j, loc in enumerate(line):
        if loc == "#":
            obstacles.add((i, j))
            continue
        elif loc != ".":
            pos = (i, j)
            if loc == "<":
                dir = (0, -1)
            elif loc == "^":
                dir = (-1, 0)
            elif loc == ">":
                dir = (0, 1)
            elif loc == "v":
                dir = (1, 0)
assert pos is not None


def in_boundary(x):
    x1, x2 = x
    if (x1 < 0) or (x1 > i):
        return False
    return not ((x2 < 0) or (x2 > j))


def v_add(x, y):
    """x + k*y"""
    return (x[0] + y[0], x[1] + y[1])


def flip(dir):
    if dir == (-1, 0):
        return (0, 1)
    if dir == (0, 1):
        return (1, 0)
    if dir == (1, 0):
        return (0, -1)
    if dir == (0, -1):
        return (-1, 0)
    raise AssertionError


visited = []

while in_boundary(pos):
    visited.append(pos)
    next_pos = v_add(pos, dir)
    if next_pos in obstacles:
        dir = flip(dir)
    else:
        pos = next_pos


print(len(set(visited)))
