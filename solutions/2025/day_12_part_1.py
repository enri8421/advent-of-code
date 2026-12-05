import sys

lines = sys.stdin.read().splitlines()
it = iter(lines)

gift_sizes: list[int] = []
# reading gifts
for _ in range(6):
    next(it)
    size = 0
    for _ in range(3):
        size += sum(s == "#" for s in next(it).strip())
    gift_sizes.append(size)
    next(it)

total = 0
while problem_string := next(it, ""):
    grid_size_string, problems_string = problem_string.strip().split(": ")
    w, h = tuple(map(int, grid_size_string.split("x")))
    gifts_n = list(map(int, problems_string.split(" ")))
    gift_area = sum(n * gift_sizes[i] for i, n in enumerate(gifts_n))
    if gift_area <= w * h:
        total += 1

print(total)
