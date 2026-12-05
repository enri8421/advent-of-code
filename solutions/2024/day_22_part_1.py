import sys

lines = sys.stdin.read().splitlines()


def get_next(n: int):
    n = (n ^ (n * 64)) % 16777216
    n = (n ^ (n // 32)) % 16777216
    n = (n ^ (n * 2048)) % 16777216
    return n


def get_2000_next(n: int):
    for _ in range(2_000):
        n = get_next(n)
    return n


res = 0
for line in lines:
    res += get_2000_next(int(line.strip()))

print(res)
