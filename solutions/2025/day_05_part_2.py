import sys

lines = sys.stdin.read().splitlines()
it = iter(lines)

ranges: list[tuple[int, int]] = []
while line := next(it, "").strip():
    if line == "":
        break
    ranges.append(tuple(map(int, line.split("-"))))  # type: ignore


ranges = sorted(ranges)
assert len(ranges) > 1
current_start, current_end = ranges[0]

total: int = 0
for start, end in ranges[1:]:
    if start > current_end:
        total += current_end - current_start + 1
        current_start, current_end = start, end
    else:
        current_end = max(current_end, end)

total += current_end - current_start + 1
print(total)
