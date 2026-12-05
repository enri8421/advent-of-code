import sys

lines = sys.stdin.read().splitlines()


def get_next(n: int):
    n = (n ^ (n * 64)) % 16777216
    n = (n ^ (n // 32)) % 16777216
    n = (n ^ (n * 2048)) % 16777216
    return n


def get_2000_next(n: int):
    history = ()
    curr_price = n % 10
    prices = {}
    for _ in range(2_000):
        n = get_next(n)
        prince = n % 10
        diff = prince - curr_price
        if len(history) < 4:
            history = (*history, diff)
        else:
            history = (*history[1:], diff)
            if history not in prices:
                prices[history] = prince
        curr_price = prince
    return prices


monkeys_prices = []
res = 0
for line in lines:
    monkeys_prices.append(get_2000_next(int(line.strip())))

sequences = set().union(*(prices.keys() for prices in monkeys_prices))


best_global_price = -1
best_global_sequence = None
for sequence in sequences:
    best_global_price = max(
        best_global_price, sum(prices.get(sequence, 0) for prices in monkeys_prices)
    )

print(best_global_price)
