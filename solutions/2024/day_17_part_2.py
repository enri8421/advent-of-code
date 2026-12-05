import sys

data = sys.stdin.read()

# g() below is my input program, decompiled by hand (see notes at the bottom)


def g(x):
    return ((x // 2 ** ((x % 8) ^ 1)) ^ (x % 8) ^ 1 ^ 4) % 8


def f(x):
    out = g(x)
    x1 = x // 8
    if x1 == 0:
        return [out]
    else:
        return [out, *f(x1)]


target = list(map(int, data.split("Program:")[1].split()[0].split(",")))

possible_values = {0}
for ref in reversed(target):
    new_possible_values = set()
    for poss_values in possible_values:
        for i in range(poss_values * 8, (poss_values + 1) * 8):
            if g(i) == ref:
                new_possible_values.add(i)
    possible_values = new_possible_values

print(min(possible_values))


# Notes: my program, decompiled by hand
# A = x
# B <- x % 8
#
# B <- (x % 8)^1
#
# C = x// 2**((x % 8)^1)
#
# B = (x// 2**((x % 8)^1)  )  ^  ((x % 8)^1)
#
# A = x  ^  3
#
# B = (x// 2**((x % 8)^1)  )  ^  ((x % 8)^1) ^ 4
#
# OUT (x// 2**((x % 8)^1)  )  ^  ((x % 8)^1) ^ 4       % 8
#
# go batch to start if A > 0!
