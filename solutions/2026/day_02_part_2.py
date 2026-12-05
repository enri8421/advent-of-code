import collections
import sys

POSITIONS = "roygbv"
N = len(POSITIONS)
mapping = {e: i for i, e in enumerate(POSITIONS)}

instructions = collections.Counter(sys.stdin.read().strip())

distance_so_far = instructions["r"] * N
current_location = N

for position in reversed(POSITIONS[1:]):
    if (position_count := instructions[position]) == 0:
        continue

    location = mapping[position]
    step = N - current_location + location
    current_location = location
    distance_so_far += step + (position_count - 1) * N


print(distance_so_far)
