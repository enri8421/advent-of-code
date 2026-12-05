import sys

lines = sys.stdin.read().splitlines()

total: int = 0

for line in lines:
    numbers = list(map(int, line.strip()))
    assert len(numbers) >= 2
    first_digit = max(numbers[:-1])
    position = numbers.index(first_digit)
    second_digit = max(numbers[position + 1 :])
    total += first_digit * 10 + second_digit

print(total)
