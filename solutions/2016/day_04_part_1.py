import collections
import re
import sys

result = 0
for room in sys.stdin.read().splitlines():
    (*name, sector_id, checksum, _) = re.split(r"[-\[\]]", room)

    occurencies = collections.Counter("".join(name)).most_common()
    candidates = [s for _, s in sorted(((-c, s) for s, c in occurencies))[:5]]

    result += ("".join(candidates) == checksum) * int(sector_id)

print(result)
