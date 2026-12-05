import sys

lines = sys.stdin.read().splitlines()

total: int = 0

N = 12
for line in lines:
    numbers = list(map(int, line.strip()))
    assert len(numbers) >= N
    position = -1
    for i in range(N):
        i = N - 1 - i
        digit = max(numbers[position + 1 : len(numbers) - i])
        position = numbers.index(digit, position + 1)
        total += digit * (10**i)


print(total)
