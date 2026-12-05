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

last_a, last_b = None, None
for o in order:
    a, b = int(i[o]), int(j[o])
    if not uf.issame(a, b):
        last_a, last_b = a, b

    uf.unite(a, b)

assert (last_a is not None) and (last_b is not None)
print(int(P[last_a][0] * P[last_b][0]))
