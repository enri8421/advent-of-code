import re
import sys

data = sys.stdin.read()


operations = re.findall(r"mul\([1-9][0-9]{0,2},[1-9][0-9]{0,2}\)", data)

res = 0
for op in operations:
    x, y = op[4:-1].split(",")
    res += int(x) * int(y)

print(res)
