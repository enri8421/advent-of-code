import sys

data = sys.stdin.read()

total: int = 0
for range_str in data.strip().split(","):
    a, b = list(map(int, range_str.split("-")))
    for i in range(a, b + 1):
        string_i = str(i)
        total += i * (string_i[: len(string_i) // 2] == string_i[len(string_i) // 2 :])
print(total)
