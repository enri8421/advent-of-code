import sys

data = sys.stdin.read()
rocks = list(map(int, data.strip().split(" ")))

cache = {}


def blink(rock: int, iteration: int) -> int:
    if (rock, iteration) in cache:
        return cache[(rock, iteration)]

    if iteration == 75:
        return 1

    string_rock = str(rock)
    if rock == 0:
        res = blink(1, iteration + 1)
    elif len(string_rock) % 2 != 0:
        res = blink(rock * 2024, iteration + 1)
    else:
        s = len(string_rock) // 2
        rock1, rock2 = int(string_rock[:s]), int(string_rock[s:])
        res = blink(rock1, iteration + 1) + blink(rock2, iteration + 1)
    cache[(rock, iteration)] = res
    return res


res = 0
for rock in rocks:
    res += blink(rock, 0)

print(res)
