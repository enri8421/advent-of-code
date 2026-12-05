import hashlib
import sys

data = sys.stdin.read()

INPUT: str = data.strip()

seed: int = 1
while True:
    input = f"{INPUT}{seed}"
    output = hashlib.md5(input.encode()).hexdigest()
    if output[:6] == "000000":
        break
    seed += 1

print(seed)
