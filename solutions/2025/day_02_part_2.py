import sys

data = sys.stdin.read()


def divisorGenerator(n):
    for i in range(1, n // 2 + 1):
        if n % i == 0:
            yield i


total: int = 0
for range_str in data.strip().split(","):
    a, b = list(map(int, range_str.split("-")))
    for i in range(a, b + 1):
        string_i = str(i)
        for divisor in divisorGenerator(len(string_i)):
            pieces = {string_i[j : j + divisor] for j in range(0, len(string_i), divisor)}
            if len(pieces) == 1:
                total += i
                break


print(total)
