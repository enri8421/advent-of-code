import re
import sys

data = sys.stdin.read()


exp_mul = r"mul\([1-9][0-9]{0,2},[1-9][0-9]{0,2}\)"
exp_do = r"do\(\)"
exp_dont = r"don't\(\)"
operations = re.findall(f"{exp_mul}|{exp_do}|{exp_dont}", data)

res = 0
active = True
for op in operations:
    if op == "don't()":
        active = False
    elif op == "do()":
        active = True
    elif active:
        x, y = op[4:-1].split(",")
        res += int(x) * int(y)

print(res)
