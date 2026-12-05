import math
import sys

import numpy as np
import unionfind

lines = sys.stdin.read().splitlines()

P = np.genfromtxt(lines, delimiter=",")

P2: np.ndarray = np.sum(P * P, axis=1, keepdims=True)
D = P2 + P2.T - 2 * P @ P.T
i, j = np.triu_indices(D.shape[0], k=1)
order = np.argsort(D[i, j])

uf = unionfind.unionfind(D.shape[0])

for o in order[:1000]:
    uf.unite(int(i[o]), int(j[o]))

sizes = sorted((len(g) for g in uf.groups()), reverse=True)
print(math.prod(sizes[:3]))
