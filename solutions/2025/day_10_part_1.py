import sys

import networkx as nx

lines = sys.stdin.read().splitlines()


def _get_all_nodes(h: int):
    for i in range(2**h):
        s = bin(i)[2:]
        if len(s) < h:
            s = "0" * (h - len(s)) + s
        yield s.replace("0", ".").replace("1", "#")


def _swap(v: str):
    return "#" if v == "." else "."


def _get_edges(button: str, nodes: list[str]):
    lights = list(map(int, button.split(",")))
    for node in nodes:
        node_list = list(node)
        for light in lights:
            node_list[light] = _swap(node_list[light])
        yield (node, "".join(node_list))


def _solve_problem(target_node: str, buttons: list[str]):
    h = len(target_node)
    start_node = "." * h
    nodes = list(_get_all_nodes(h))
    edges = set().union(*(_get_edges(button, nodes) for button in buttons))
    G = nx.DiGraph()
    G.add_nodes_from(nodes)
    G.add_edges_from(edges)
    sp = nx.shortest_path_length(G, source=start_node, target=target_node)
    return int(sp)


total: int = 0
for line in lines:
    splitted = line.split(" ")
    target_node = splitted[0].replace("[", "").replace("]", "")
    buttons = [x.replace("(", "").replace(")", "") for x in splitted[1:-1]]

    total += _solve_problem(target_node, buttons)

print(total)
