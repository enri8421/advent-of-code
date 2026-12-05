import sys

data = sys.stdin.read()

INPUT = int(data) // 10

N = 1_000_000

spf = [0] * (N + 1)
cnt = [0] * (N + 1)
primes: list[int] = []


for i in range(2, N + 1):
    if spf[i] == 0:
        spf[i] = i
        cnt[i] = 1
        primes.append(i)

    for p in primes:
        x = i * p
        if x > N:
            break

        spf[x] = p
        if p == spf[i]:
            cnt[x] = cnt[i] + 1
            break
        else:
            cnt[x] = 1


g = [0] * (N + 1)
g[1] = 1

for i in range(2, N + 1):
    p, a = spf[i], cnt[i]
    pa = p**a
    g[i] = g[i // p] + pa * g[i // pa]
    if g[i] >= INPUT:
        break
else:
    raise AssertionError

print(i)
