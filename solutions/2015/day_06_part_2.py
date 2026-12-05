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
            slice = slice + 1
        case Action.OFF:
            slice = np.maximum(slice - 1, 0)
        case Action.TOGGLE:
            slice = slice + 2
    L[min(x0, x1) : max(x0, x1) + 1, min(y0, y1) : max(y0, y1) + 1] = slice
    return L


for line in lines:
    action = next(a for a in Action if line.startswith(a.value))
    line = line.removeprefix(action.value + " ").replace(" through ", ",")
    L = _update(L, action, *list(map(int, line.split(","))))


print(L.sum())
