import sys


def can_be_built(code: str, candidate: str):

    n = len(candidate)
    for i in range(0, len(code), n):
        snipped = code[i : i + n]
        new_candidate = ""
        assert len(candidate) == n
        for x, y in zip(snipped, candidate, strict=False):
            if x == "?" and y == "?":
                new_candidate += "?"
            elif x == "?" and y != "?":
                new_candidate += y
            elif x != "?" and y == "?":
                new_candidate += x
            elif x == y:
                new_candidate += y
            else:
                assert x != y and x != "?" and y != "?"
                return False
        candidate = new_candidate

    return True


def solve_code(code: str):

    for i in range(1, len(code) + 1):
        candidate = code[:i]
        if can_be_built(code, candidate):
            return i
    return len(code)


result = 0

for code in sys.stdin.read().strip().splitlines():
    result += solve_code(code)

print(result)
