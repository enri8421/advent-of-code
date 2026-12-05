import sys

lines = sys.stdin.read().splitlines()

i: int = 0

R: dict[str, int] = {"a": 1, "b": 0}

while True:
    if i >= len(lines):
        break
    instr = lines[i]

    if instr.startswith("inc"):
        R[instr[-1]] += 1
    elif instr.startswith("hlf"):
        R[instr[-1]] //= 2
    elif instr.startswith("tpl"):
        R[instr[-1]] *= 3
    elif instr.startswith("jmp"):
        i += int(instr.split(" ")[1])
        continue
    elif instr.startswith("jie"):
        instr_, offset = instr.split(", ")
        if R[instr_[-1]] % 2 == 0:
            i += int(offset)
            continue
    elif instr.startswith("jio"):
        instr_, offset = instr.split(", ")
        if R[instr_[-1]] == 1:
            i += int(offset)
            continue
    else:
        raise AssertionError

    i += 1

print(R["b"])
