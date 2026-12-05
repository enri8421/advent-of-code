import re
import sys

data = sys.stdin.read()

ROW, COL = map(int, re.findall(r"\d+", data))

diag = 3

n = 20151125

while True:
    stop = False
    for row in reversed(range(1, diag)):
        col = diag - row

        n = (n * 252533) % 33554393

        if (row == ROW) and (col == COL):
            stop = True
            break

    if stop:
        break
    diag += 1

print(n)
