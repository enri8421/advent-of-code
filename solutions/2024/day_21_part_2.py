import itertools
import sys

lines = sys.stdin.read().splitlines()


def get_dim1_moves(delta):
    if delta == 0:
        return ""
    c = "v" if delta > 0 else "^"  # (1 - 0) --> source = 0, target = 1
    return c * abs(delta)


def get_dim2_moves(delta):
    if delta == 0:
        return ""
    c = ">" if delta > 0 else "<"  # (1 - 0) --> source = 0, target = 1
    return c * abs(delta)


KEYPAD = {
    "7": (0, 0),
    "8": (0, 1),
    "9": (0, 2),
    "4": (1, 0),
    "5": (1, 1),
    "6": (1, 2),
    "1": (2, 0),
    "2": (2, 1),
    "3": (2, 2),
    "0": (3, 1),
    "A": (3, 2),
}


def get_number_commands(source, target):
    source_cor = KEYPAD[source]
    target_cor = KEYPAD[target]
    delta_dim1 = target_cor[0] - source_cor[0]
    delta_dim2 = target_cor[1] - source_cor[1]
    if delta_dim1 == 0:
        return get_dim2_moves(delta_dim2) + "A"
    if delta_dim2 == 0:
        return get_dim1_moves(delta_dim1) + "A"

    dim1_move = get_dim1_moves(delta_dim1)
    dim2_move = get_dim2_moves(delta_dim2)
    if delta_dim2 < 0:
        best_option = dim2_move + dim1_move
        second_option = dim1_move + dim2_move
    else:
        best_option = dim1_move + dim2_move
        second_option = dim2_move + dim1_move

    if (source in {"A", "0"}) and (target in {"1", "4", "7"}):
        best_option = second_option
    if (target in {"A", "0"}) and (source in {"1", "4", "7"}):
        best_option = second_option
    return best_option + "A"


def _reverse(cs):
    reversed_cs = ""
    for c in cs:
        if c == "<":
            reversed_cs += ">"
        elif c == ">":
            reversed_cs += "<"
        elif c == "v":
            reversed_cs += "^"
        elif c == "^":
            reversed_cs += "v"
        else:
            raise AssertionError
    return "".join(reversed(reversed_cs))


def get_robot_commands(source, target):
    if source == target:
        return ""
    if source == "A":
        if target == "^":
            return "<"
        if target == ">":
            return "v"
        if target == "v":
            return "<v"
        if target == "<":
            return "v<<"
    if source == "^":
        if target == ">":
            return "v>"
        if target == "v":
            return "v"
        if target == "<":
            return "v<"
    if source == ">":
        if target == "v":
            return "<"
        if target == "<":
            return "<<"
    if source == "v" and target == "<":
        return "<"
    return _reverse(get_robot_commands(target, source))


PAD = {"^", "A", "<", "v", ">"}
movements = list(itertools.product(PAD, PAD))
CACHE = [dict.fromkeys(movements, 1)]


def build_cache(n: int):
    for robot_id in range(1, n + 1):
        CACHE.append({})
        for start, end in movements:
            commands = "A" + get_robot_commands(start, end) + "A"
            length_commands = sum(
                CACHE[robot_id - 1][moves] for moves in itertools.pairwise(commands)
            )
            CACHE[robot_id][(start, end)] = length_commands


build_cache(25)


def _find_distance(code: str):
    current_number = "A"
    res = 0
    for number in code:
        current_command = "A"
        for command in get_number_commands(current_number, number):
            res += CACHE[-1][(current_command, command)]
            current_command = command
        current_number = number
    return res


res = 0
for line in lines:
    code = line.strip()
    number = int(code[:-1])
    res += _find_distance(code) * number

print(res)
