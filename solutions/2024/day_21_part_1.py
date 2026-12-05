import collections
import sys
import typing

lines = sys.stdin.read().splitlines()

ROBOT_STATES = {(0, 1), (0, 2), (1, 0), (1, 1), (1, 2)}
KEYPAD_STATES = {
    (0, 0),
    (0, 1),
    (0, 2),
    (1, 0),
    (1, 1),
    (1, 2),
    (2, 0),
    (2, 1),
    (2, 2),
    (3, 1),
    (3, 2),
}

STATES = set()
for state1 in ROBOT_STATES:
    for state2 in ROBOT_STATES:
        for state3 in KEYPAD_STATES:
            STATES.add((state1, state2, state3))


def move(i: int, j: int, action: str):
    if action == "<":
        return i, j - 1
    if action == ">":
        return i, j + 1
    if action == "v":
        return i + 1, j
    if action == "^":
        return i - 1, j
    raise AssertionError


def numeric_output(i: int, j: int):
    match (i, j):
        case 0, 0:
            return "7"
        case 0, 1:
            return "8"
        case 0, 2:
            return "9"
        case 1, 0:
            return "4"
        case 1, 1:
            return "5"
        case 1, 2:
            return "6"
        case 2, 0:
            return "1"
        case 2, 1:
            return "2"
        case 2, 2:
            return "3"
        case 3, 1:
            return "0"
        case 3, 2:
            return "A"
    raise AssertionError


def move_output(i: int, j: int):
    match (i, j):
        case 0, 1:
            return "^"
        case 0, 2:
            return "A"
        case 1, 0:
            return "<"
        case 1, 1:
            return "v"
        case 1, 2:
            return ">"
    raise AssertionError


def get_next_state(
    state: tuple[tuple[int, int], tuple[int, int], tuple[int, int]],
    action: typing.Literal["<", ">", "v", "^", "A"],
):
    state1, state2, state3 = state
    output = None
    if action == "A":
        action = move_output(*state1)
        if action == "A":
            action = move_output(*state2)
            if action == "A":
                output = numeric_output(*state3)
            else:
                state3 = move(*state3, action)
        else:
            state2 = move(*state2, action)
    else:
        state1 = move(*state1, action)
    new_state = (state1, state2, state3)
    if new_state not in STATES:
        return None, None
    return new_state, output


G = collections.defaultdict(set)
output_state = {}

for state in STATES:
    for action in ["<", ">", "v", "^", "A"]:
        next_state, output = get_next_state(state, action)
        if next_state is None:
            pass
        elif output is not None:
            assert state not in output_state
            output_state[output] = state
            assert next_state == state
        else:
            G[state].add(next_state)


def bfs(source, target):
    q = collections.deque()

    dist = {}
    dist[source] = 0
    q.append(source)

    while q:
        node = q.popleft()
        for neighbor in G[node]:
            if neighbor == target:
                return dist[node] + 1
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                q.append(neighbor)
    raise AssertionError


def _find_distance(code: str):
    previous_number = "A"
    distance = 0
    for number in code:
        previous_state = output_state[previous_number]
        state = output_state[number]
        distance += bfs(previous_state, state) + 1
        previous_number = number
    return distance


res = 0
for line in lines:
    code = line.strip()
    number = int(code[:-1])
    res += _find_distance(code) * number

print(res)
