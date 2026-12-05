import sys

lines = sys.stdin.read().splitlines()
it = iter(lines)

replacements: list[tuple[str, str]] = []
while line := next(it).strip():
    if line == "":
        break
    replacements.append(tuple(line.split(" => ")))  # type: ignore


string = next(it).strip()

deviations: set[str] = set()

for f, t in replacements:
    for i in range(len(string) - len(f) + 1):
        if string[i : i + len(f)] == f:
            deviations.add(string[:i] + t + string[i + len(f) :])

print(len(deviations))
