import sys

lines = sys.stdin.read().splitlines()


M = []
A = ""
parsing_map = True
for line in lines:
    if line == "":
        parsing_map = False
    elif parsing_map:
        M.append(list(line.strip()))
    else:
        A += line.strip()


n = len(M)
assert n > 0
m = len(M[0])

robot = None
for i, row in enumerate(M):
    for j, val in enumerate(row):
        if val == "@":
            robot = (i, j)
            break
assert robot is not None


def get_new_position(pos, a):
    i, j = pos
    if a == "<":
        j = j - 1
    if a == ">":
        j = j + 1
    if a == "v":
        i = i + 1
    if a == "^":
        i = i - 1
    assert i >= 0
    assert i < n
    assert j >= 0
    assert j < m
    return (i, j)


def _try_move(pos, a):
    i, j = pos
    val = M[i][j]
    assert val != "."
    new_i, new_j = get_new_position(pos, a)
    new_val = M[new_i][new_j]
    if new_val == "#":
        return False, pos
    if new_val != ".":
        can_move, _ = _try_move((new_i, new_j), a)
        if not can_move:
            return False, pos
    new_val_up = M[new_i][new_j]
    assert new_val_up == "."
    M[new_i][new_j] = val
    M[i][j] = "."
    return True, (new_i, new_j)


for a in A:
    _, robot = _try_move(robot, a)

res = 0

for i, row in enumerate(M):
    for j, val in enumerate(row):
        if val == "O":
            res += 100 * i + j


print(res)
