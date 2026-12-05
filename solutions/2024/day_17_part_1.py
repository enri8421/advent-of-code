import re
import sys

lines = sys.stdin.read().splitlines()


A = int(re.findall(r"\d+", lines[0].strip())[0])
B = int(re.findall(r"\d+", lines[1].strip())[0])
C = int(re.findall(r"\d+", lines[2].strip())[0])

code = list(map(int, re.findall(r"\d+", lines[4].strip())))

p = 0

OUT = []


def get_combo_operand(operand):
    if operand <= 3:
        return operand
    if operand == 4:
        return A
    if operand == 5:
        return B
    if operand == 6:
        return C
    raise AssertionError


def execute(opcode, operand, p):
    global A, B, C
    if opcode == 0:
        A = A // (2 ** get_combo_operand(operand))
    elif opcode == 1:
        B = B ^ operand
    elif opcode == 2:
        B = get_combo_operand(operand) % 8
    elif opcode == 3:
        if A != 0:
            return operand
    elif opcode == 4:
        B = B ^ C
    elif opcode == 5:
        OUT.append(get_combo_operand(operand) % 8)
    elif opcode == 6:
        B = A // (2 ** get_combo_operand(operand))
    elif opcode == 7:
        C = A // (2 ** get_combo_operand(operand))
    else:
        raise AssertionError
    return p + 2


while True:
    if p >= len(code) - 1:
        break
    p = execute(code[p], code[p + 1], p)


print(",".join(map(str, OUT)))
