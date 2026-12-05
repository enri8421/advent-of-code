import sys

lines = sys.stdin.read().splitlines()


stripes = lines[0].strip().split(", ")

targets = [line.strip() for line in lines[2:]]


def resolve(target: str) -> int:
    memory = [0] * (len(target) + 1)
    memory[-1] = 1

    for position in reversed(range(len(target))):
        sub_target = target[position:]
        response = 0
        for stripe in stripes:
            if not sub_target.startswith(stripe):
                continue
            response += memory[position + len(stripe)]
        memory[position] = response

    return memory[0]


res = 0
for target in targets:
    res += resolve(target)


print(res)
