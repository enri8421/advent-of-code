import sys

lines = sys.stdin.read().splitlines()

rows: list[list[str]] = []
for line in lines:
    rows.append([entry for entry in line.split(" ") if entry != ""])


operations = rows[-1]
numbers = rows[:-1]


n = len(numbers)

total: int = 0
for i, o in enumerate(operations):
    result: int = 0 if o == "+" else 1
    for j in range(n):
        number = int(numbers[j][i])
        result = (result + number) if o == "+" else (result * number)
    total += result

print(total)
