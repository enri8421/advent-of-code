import sys

lines = sys.stdin.read().splitlines()

xs, ys = [], []
for line in lines:
    x, y = line.removesuffix("\n").split("   ")
    xs.append(int(x))
    ys.append(int(y))


xs = sorted(xs)
ys = sorted(ys)

res = sum(abs(v[0] - v[1]) for v in zip(xs, ys, strict=True))
print(res)
