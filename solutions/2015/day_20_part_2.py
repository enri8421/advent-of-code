import sys

data = sys.stdin.read()

INPUT = int(data)

N = 1_000_000

N_ELVES = 1_000_000

gifts = [0] * (N + 1)

for elf in range(1, N_ELVES + 1):
    for k in range(1, 50 + 1):
        h = elf * k
        if h > N:
            break
        gifts[h] += elf * 11


i = next(i for i, gift in enumerate(gifts) if gift > INPUT)


print(i)
