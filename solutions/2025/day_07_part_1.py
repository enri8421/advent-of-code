import sys

lines = sys.stdin.read().splitlines()

rows: list[str] = []
for line in lines:
    rows.append(line.strip())

rays: list[bool] = [False] * len(rows[0])

total: int = 0
for row in rows:
    for idx, cell in enumerate(row):
        if cell == "S":
            rays[idx] = True
        if (cell == "^") and rays[idx]:
            total += 1
            rays[idx] = False
            rays[idx - 1] = True
            rays[idx + 1] = True

print(total)
