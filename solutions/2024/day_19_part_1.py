import sys

lines = sys.stdin.read().splitlines()


stripes = lines[0].strip().split(", ")

targets = [line.strip() for line in lines[2:]]


def resolve(target: str) -> bool:
    memory = {}

    def is_possible(position: int) -> bool:
        if position in memory:
            return memory[position]
        assert len(target) >= position
        sub_target = target[position:]
        if sub_target == "":
            assert len(target) == position
            return True

        response = False
        for stripe in stripes:
            if not sub_target.startswith(stripe):
                continue
            if is_possible(position + len(stripe)):
                response = True
                break
        memory[position] = response
        return response

    return is_possible(0)


res = 0
for target in targets:
    res += bool(resolve(target))


print(res)
