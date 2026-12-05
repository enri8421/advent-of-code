import sys

lines = sys.stdin.read().splitlines()
it = iter(lines)

ranges: list[tuple[int, int]] = []
while line := next(it, "").strip():
    if line == "":
        break
    ranges.append(tuple(map(int, line.split("-"))))  # type: ignore


count: int = 0
while line := next(it, "").strip():
    number = int(line.strip())
    for a, b in ranges:
        if (a <= number) and (number <= b):
            count += 1
            break

print(count)
