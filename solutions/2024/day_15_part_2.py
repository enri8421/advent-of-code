import sys

lines = sys.stdin.read().splitlines()


M = []
A = ""
robot = None
parsing_map = True
for i, line in enumerate(lines):
    if line == "":
        parsing_map = False
    elif parsing_map:
        row = []
        for val in line.strip():
            if val == "#":
                row += ["#", "#"]
            elif val == "O":
                row += ["[", "]"]
            elif val == ".":
                row += [".", "."]
            elif val == "@":
                row += ["@", "."]
                robot = (i, len(row) - 2)
            else:
                raise AssertionError
        M.append(row)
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


def get_other(pos, val):
    i, j = pos
    if val == "[":
        j += 1
    if val == "]":
        j -= 1
    assert i >= 0
    assert i < n
    assert j >= 0
    assert j < m
    return (i, j)


def __find_moves(pos, a):
    new_pos = get_new_position(pos, a)
    new_i, new_j = new_pos
    new_val = M[new_i][new_j]
    moves = [(pos, a)]
    if new_val in "[]@":
        moves += _find_moves(new_pos, a)
    return moves


def _find_moves(pos, a):
    i, j = pos
    val = M[i][j]
    assert val != "."
    assert val != "#"
    moves = __find_moves(pos, a)
    if (val in "[]") and (a in "v^"):
        moves += __find_moves(get_other(pos, val), a)
    return moves


def _can_be_executed(moves):
    for pos, a in moves:
        i, j = get_new_position(pos, a)
        if M[i][j] == "#":
            return False
    return True


def _execute(moves):
    assert len(moves) > 0
    already_executed = set()
    new_pos = None
    for move in reversed(moves):
        if (move) in already_executed:
            continue
        pos, a = move
        i, j = pos
        val = M[i][j]
        new_i, new_j = get_new_position(pos, a)
        assert M[new_i][new_j] == "."
        M[new_i][new_j] = val
        M[i][j] = "."
        already_executed.add(move)
        new_pos = (new_i, new_j)
    assert new_pos is not None
    return new_pos


for a in A:
    moves = _find_moves(robot, a)
    if _can_be_executed(moves):
        robot = _execute(moves)

res = 0

for i, row in enumerate(M):
    for j, val in enumerate(row):
        if val == "[":
            res += 100 * i + j


print(res)
