import sys

import numpy as np
import scipy.signal

lines = sys.stdin.read().splitlines()

data = []
for line in lines:
    data.append([1 if c == "#" else 0 for c in line])

x = np.array(data, dtype=np.bool)

kernel = np.ones((3, 3))
kernel[1, 1] = 0


for _ in range(100):
    x_ = scipy.signal.convolve2d(x, kernel, mode="same")
    x = np.where(x, (x_ == 2) | (x_ == 3), x_ == 3)

print(x.sum())
