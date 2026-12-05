import re
import sys

lines = sys.stdin.read().splitlines()

res = 0
for line in lines:
    numbers = list(map(int, re.findall(r"\d+", line)))
    target = numbers[0]
    possible_values = {numbers[1]}
    for number in numbers[2:]:
        possible_values_plus = {val + number for val in possible_values}
        possible_values_time = {val * number for val in possible_values}
        possible_values = possible_values_plus | possible_values_time
    res += int(target in possible_values) * target
print(res)
