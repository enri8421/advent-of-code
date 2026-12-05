import sys

data = sys.stdin.read()

d = eval(data.strip())


def recursive_sum(json) -> int:
    if isinstance(json, str):
        return 0
    if isinstance(json, int):
        return json
    if isinstance(json, list):
        return sum(recursive_sum(entry) for entry in json)
    if isinstance(json, dict):
        return sum(recursive_sum(entry) for entry in json.values())
    raise AssertionError


print(recursive_sum(d))
