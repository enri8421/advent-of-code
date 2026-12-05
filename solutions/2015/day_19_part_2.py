import sys

lines = sys.stdin.read().splitlines()
it = iter(lines)

while line := next(it).strip():
    if line == "":
        break
target = next(it).strip()

tokens, rn_tokens, y_tokens = 0, 0, 0

curr_string = target[0]
for c in target[1:]:
    if c.capitalize() == c:
        if curr_string == "Y":
            y_tokens += 1
        if curr_string == "Rn":
            rn_tokens += 1
        tokens += 1
        curr_string = ""
    curr_string += c


if target[-1].capitalize() != target[-1]:
    if curr_string == "Y":
        y_tokens += 1
    if curr_string == "Rn":
        rn_tokens += 1
    tokens += 1

print(rn_tokens + tokens - (3 * rn_tokens + 2 * y_tokens))
