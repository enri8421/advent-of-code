import math
import sys

lines = sys.stdin.read().splitlines()

rows: list[str] = []
for line in lines:
    rows.append(line)


n, m = len(rows), len(rows[0])

total: int = 0
members: list[int] = []
for j in reversed(range(m)):
    s = "".join(rows[i][j] for i in range(n))
    if s[-1] in ("+", "*"):
        members.append(int(s[:-1].strip()))

        if s[-1] == "+":
            total += sum(members, 0)
        else:
            total += math.prod(members)

        members = []
    else:
        s = s.strip()
        if s != "":
            members.append(int(s.strip()))

print(total)
