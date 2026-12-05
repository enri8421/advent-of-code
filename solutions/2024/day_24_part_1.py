import collections
import graphlib
import sys

lines = sys.stdin.read().splitlines()

parse_values = True
values = {}
operations = {}
G = collections.defaultdict(list)

for line in lines:
    content = line.strip()
    if content == "":
        parse_values = False
    elif parse_values:
        node, value = content.split(": ")
        values[node] = int(value)
    else:
        node1, op, node2, _, node3 = content.split(" ")
        G[node3] += [node1, node2]
        operations[node3] = (node1, op, node2)


res = 0
sorter = graphlib.TopologicalSorter(G)
for node in sorter.static_order():
    if node in values:
        continue
    node1, op, node2 = operations[node]
    if op == "AND":
        result = int(values[node1] * values[node2])
    elif op == "OR":
        result = int((values[node1] + values[node2]) >= 1)
    elif op == "XOR":
        result = int(values[node1] != values[node2])
    else:
        raise AssertionError
    values[node] = result
    if node[0] == "z":
        res += (2 ** int(node[1:])) * result

print(res)
