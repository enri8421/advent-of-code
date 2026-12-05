import sys

data = sys.stdin.read()
rocks = list(map(int, data.strip().split(" ")))


def blink(rocks: list[int]) -> list[int]:
    new_rocks = []

    for rock in rocks:
        if rock == 0:
            new_rocks.append(1)
            continue
        string_rock = str(rock)
        if len(string_rock) % 2 == 0:
            s = len(string_rock) // 2
            new_rocks.append(int(string_rock[:s]))
            new_rocks.append(int(string_rock[s:]))
        else:
            new_rocks.append(rock * 2024)
    return new_rocks


for _ in range(25):
    rocks = blink(rocks)

print(len(rocks))
