import sys

lines = sys.stdin.read().splitlines()

G: dict[str, list[str]] = {}
in_degree: dict[str, int] = {}

for line in lines:
    u, vs = line.split(": ")
    G[u] = vs.split(" ")
    in_degree[u] = in_degree.get(u, 0)
    for v in G[u]:
        in_degree[v] = in_degree.get(v, 0) + 1


queue = [v for v, c in in_degree.items() if c == 0]
assert len(queue) > 0
topo_order: list[str] = []
while queue:
    u = queue.pop(0)
    assert u not in topo_order
    topo_order.append(u)
    for v in G.get(u, []):
        in_degree[v] -= 1
        if in_degree[v] == 0:
            queue.append(v)


def _number_of_paths(s: str, t: str):
    path_to_out: dict[str, int] = dict.fromkeys(in_degree, 0)
    path_to_out[t] = 1
    for u in reversed(topo_order):
        for v in G.get(u, []):
            path_to_out[u] += path_to_out[v]
        if u == s:
            return path_to_out[s]
    raise AssertionError


c1 = _number_of_paths("fft", "dac")
c2 = _number_of_paths("dac", "fft")


if c1 == 0:  # svr --> dac --> fft --> out
    n = _number_of_paths("svr", "dac") * c2 * _number_of_paths("fft", "out")
else:
    n = _number_of_paths("svr", "fft") * c1 * _number_of_paths("dac", "out")

print(n)
