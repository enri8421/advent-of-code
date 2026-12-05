import re
import sys


def shift(c, n):
    return chr((ord(c) - ord("a") + n) % 26 + ord("a"))


result = 0
for room in sys.stdin.read().splitlines():
    (*name, sector_id, checksum, _) = re.split(r"[-\[\]]", room)

    candidate = " ".join("".join(shift(c, int(sector_id)) for c in s) for s in name)
    if "north" in candidate:
        print(sector_id)
        break
