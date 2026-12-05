import re
import sys

lines = sys.stdin.read().splitlines()

max_x = 101
max_y = 103

mid_x = max_x // 2
mid_y = max_y // 2
q1, q2, q3, q4 = 0, 0, 0, 0


def add(a, p1, p2):
    v = a[p2][p1]
    if v == ".":
        a[p2][p1] = "1"
    else:
        a[p2][p1] = str(int(v) + 1)


for line in lines:
    matched = re.findall(r"[-+]?\d+", line.strip())
    p1, p2, v1, v2 = list(map(int, matched))

    p1 = (p1 + v1 * 100) % max_x
    p2 = (p2 + v2 * 100) % max_y

    if p1 < mid_x:
        if p2 < mid_y:
            q1 += 1
        elif p2 > mid_y:
            q2 += 1
    if p1 > mid_x:
        if p2 < mid_y:
            q3 += 1
        elif p2 > mid_y:
            q4 += 1


print(q1 * q2 * q3 * q4)
