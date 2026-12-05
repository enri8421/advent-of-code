import collections
import sys

data = sys.stdin.read()

text = data.strip()
counter = collections.Counter(text)
print(counter.get("(", 0) - counter.get(")", 0))
