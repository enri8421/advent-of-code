import sys

lines = sys.stdin.read().splitlines()

SWAPS = {
    "fgc": "z12",
    "z12": "fgc",
    "mtj": "z29",
    "z29": "mtj",
    "vvm": "dgr",
    "dgr": "vvm",
    "dtv": "z37",
    "z37": "dtv",
}


class Gate:
    def __init__(self, x1: str, x2: str, op: str, y: str):
        self.x1 = x1
        self.x2 = x2
        self.op = op
        self.y = y
        self.used = False

    def __repr__(self) -> str:
        return f"{self.x1} {self.op} {self.x2} -> {self.y}"


parse_operation = False
gates: list[Gate] = []

for line in lines:
    content = line.strip()
    if content == "":
        parse_operation = True
    elif parse_operation:
        node1, op, node2, _, node3 = content.split(" ")
        node3 = SWAPS.get(node3, node3)
        gates.append(Gate(node1, node2, op, node3))


def find_gate(x1: str, x2: str, op: str):
    for gate in gates:
        if gate.used:
            continue
        if gate.op != op:
            continue
        if (gate.x1 == x1) and (gate.x2 == x2):
            gate.used = True
            return gate
        if (gate.x1 == x2) and (gate.x2 == x1):
            gate.used = True
            return gate
    raise AssertionError(f"not found any operation with x1={x1}, x2={x2} and op={op}")


z = find_gate("y00", "x00", "XOR")
assert z.y == "z00"
p = find_gate("y00", "x00", "AND")

for i in range(1, 45):
    x_name = f"x{i:02}"
    y_name = f"y{i:02}"
    r = find_gate(x_name, y_name, "XOR")
    z = find_gate(p.y, r.y, "XOR")
    assert z.y == f"z{i:02}", f"should be z{i:02}, but is {z.y}"
    l = find_gate(x_name, y_name, "AND")
    f = find_gate(p.y, r.y, "AND")
    p = find_gate(l.y, f.y, "OR")

assert p.y == "z45"
assert all(gate.used for gate in gates)

print(",".join(sorted(SWAPS.keys())))
