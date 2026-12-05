import enum
import re
import sys
import typing


class ButtonType(enum.IntEnum):
    APPEND = enum.auto()
    MUL = enum.auto()
    DIV = enum.auto()
    REPLACE = enum.auto()
    OCT = enum.auto()
    BKSP = enum.auto()


type Button = (
    tuple[typing.Literal[ButtonType.APPEND], int]
    | tuple[typing.Literal[ButtonType.MUL], int]
    | tuple[typing.Literal[ButtonType.DIV], int]
    | tuple[typing.Literal[ButtonType.REPLACE], int, int]
    | tuple[typing.Literal[ButtonType.OCT]]
    | tuple[typing.Literal[ButtonType.BKSP]]
)


def parse(encoded: str) -> Button:
    print(encoded)
    if m := re.fullmatch(r"\[(\d+)\]", encoded):
        return (ButtonType.APPEND, int(m[1]))
    if m := re.fullmatch(r"\[\*(\d+)\]", encoded):
        return (ButtonType.MUL, int(m[1]))
    if m := re.fullmatch(r"\[/(\d+)\]", encoded):
        return (ButtonType.DIV, int(m[1]))
    if m := re.fullmatch(r"\[(\d+)->(\d+)\]", encoded):
        return (ButtonType.REPLACE, int(m[1]), int(m[2]))
    if m := re.fullmatch(r"\[(\d+)->(\d+)\]", encoded):
        return (ButtonType.REPLACE, int(m[1]), int(m[2]))
    if encoded == "[oct]":
        return (ButtonType.OCT,)
    if encoded == "[bksp]":
        return (ButtonType.BKSP,)
    raise ValueError("Invalid Encoding")


def transition(button: Button, value: int) -> int:
    match button:
        case (ButtonType.APPEND, x):
            return int(f"{value}{x}")
        case (ButtonType.MUL, x):
            return value * x
        case (ButtonType.DIV, x):
            return value // x
        case (ButtonType.REPLACE, x, y):
            return int(f"{value}".replace(str(x), str(y)))
        case (ButtonType.OCT,):
            return int(oct(value)[2:])
        case (ButtonType.BKSP,):
            return value // 10
    raise ValueError("Invalid Button")


def safe_transition(button: Button, value: int):
    if (new_value := transition(button, value)) >= 10_000:
        return value
    return new_value


buttons = [parse(encoded) for encoded in sys.stdin.read().strip().split(" ")]

values = {0}
while True:
    new_values = {safe_transition(button, value) for value in values for button in buttons}
    if new_values <= values:
        break
    values |= new_values

print(sum(values))
