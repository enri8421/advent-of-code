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


def detected_loop(pos, dir, obstacles):
    visited = set()
    while in_boundary(pos):
        key = (pos, dir)
        if key in visited:
            return True
        visited.add((pos, dir))
        next_pos = v_add(pos, dir)
        if next_pos in obstacles:
            dir = flip(dir)
        else:
            pos = next_pos
    return False


res = 0
for x1 in range(len(lines)):
    for x2 in range(len(lines) + 1):
        new_obs = (x1, x2)
        if new_obs in obstacles:
            continue
        if new_obs == (pos):
            continue
        res += bool(detected_loop(pos, dir, obstacles | {new_obs}))


print(res)
