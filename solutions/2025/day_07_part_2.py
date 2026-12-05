import sys

lines = sys.stdin.read().splitlines()

rows: list[str] = []
for line in lines:
    rows.append(line.strip())

rays: list[int] = [0] * len(rows[0])

for row in rows:
    for idx, cell in enumerate(row):
        if cell == "S":
            rays[idx] = 1
        if (cell == "^") and rays[idx]:
            ray = rays[idx]
            rays[idx] = 0
            rays[idx - 1] += ray
            rays[idx + 1] += ray

print(sum(rays))
