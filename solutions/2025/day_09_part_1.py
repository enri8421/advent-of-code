import sys

import numpy as np

lines = sys.stdin.read().splitlines()

P = np.genfromtxt(lines, delimiter=",")

x = P[:, 0][:, None]
y = P[:, 1][:, None]
D = np.abs(x - x.T + 1) * np.abs(y - y.T + 1)

print(int(D.max()))
