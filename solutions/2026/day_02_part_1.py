import sys

POSITIONS = "roygbv"
N = len(POSITIONS)
mapping = {e: i for i, e in enumerate(POSITIONS)}


current_location = 0
distance_so_far = 0

for position in sys.stdin.read().strip():
    location = mapping[position]

    if location > current_location:
        step = location - current_location
    else:
        step = N - current_location + location

    distance_so_far += step
    current_location = location


print(distance_so_far)
