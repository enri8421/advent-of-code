import sys

lines = sys.stdin.read().splitlines()

position: int = 50
zero_count: int = 0
for line in lines:
    direction, number = line.strip()[0], int(line.strip()[1:])
    sign = -1 if direction == "L" else 1
    position = (position + sign * number) % 100
    zero_count += position == 0

print(zero_count)
