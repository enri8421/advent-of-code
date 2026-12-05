import sys

import numpy as np
import shapely

lines = sys.stdin.read().splitlines()

P = np.genfromtxt(lines, delimiter=",", dtype=np.int64)

poly = shapely.geometry.Polygon(P)
shapely.prepare(poly)


x = P[:, 0][:, None]
y = P[:, 1][:, None]
D = (np.abs(x - x.T) + 1) * (np.abs(y - y.T) + 1)

i, j = np.triu_indices(D.shape[0], k=1)
for o in reversed(np.argsort(D[i, j])):
    x1, y1 = P[i[o]]
    x2, y2 = P[j[o]]

    rectangle = shapely.geometry.Polygon([(x1, y1), (x1, y2), (x2, y2), (x2, y1)])
    if poly.covers(rectangle):
        break
else:
    raise AssertionError

print(int(D[i[o], j[o]]))
