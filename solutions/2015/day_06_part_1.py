import enum
import sys

import numpy as np

lines = sys.stdin.read().splitlines()


class Action(enum.Enum):
    ON = "turn on"
    OFF = "turn off"
    TOGGLE = "toggle"


L = np.zeros((1_000, 1_000), dtype=np.int32)


def _update(L: np.ndarray, action: Action, x0: int, y0: int, x1: int, y1: int):
    slice = L[min(x0, x1) : max(x0, x1) + 1, min(y0, y1) : max(y0, y1) + 1]
    match action:
        case Action.ON:
            slice = np.zeros_like(slice) + 1
        case Action.OFF:
            slice = np.zeros_like(slice)
        case Action.TOGGLE:
            slice = 1 - slice
    L[min(x0, x1) : max(x0, x1) + 1, min(y0, y1) : max(y0, y1) + 1] = slice
    return L


for line in lines:
    action = next(a for a in Action if line.startswith(a.value))
    line = line.removeprefix(action.value + " ").replace(" through ", ",")
    L = _update(L, action, *list(map(int, line.split(","))))


print(L.sum())
