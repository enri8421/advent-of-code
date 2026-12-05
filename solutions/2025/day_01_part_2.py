import sys

lines = sys.stdin.read().splitlines()

position: int = 50
zero_count: int = 0
for line in lines:
    direction, number = line.strip()[0], int(line.strip()[1:])
    sign = -1 if direction == "L" else 1
    new_position: int = (position + sign * number) % 100

    zero_count += number // 100
    zero_count += (sign == -1) * (new_position > position) * (position != 0) * (new_position != 0)
    zero_count += (sign == 1) * (new_position < position) * (position != 0) * (new_position != 0)
    zero_count += new_position == 0
    position = new_position

print(zero_count)
