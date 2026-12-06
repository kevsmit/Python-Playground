"""Pick the most valuable set of items that fits in a backpack (0/1 knapsack)."""

import sys

SAMPLE = [
    ("water bottle", 3, 10),
    ("tent", 8, 15),
    ("sleeping bag", 5, 12),
    ("snacks", 2, 7),
    ("camera", 2, 6),
    ("book", 1, 2),
    ("jacket", 4, 9),
    ("stove", 4, 8),
]


def best_pack(items, capacity):
    # table[i][w] = best value using the first i items with weight limit w
    n = len(items)
    table = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        _, weight, value = items[i - 1]
        for w in range(capacity + 1):
            table[i][w] = table[i - 1][w]
            if weight <= w:
                table[i][w] = max(table[i][w], table[i - 1][w - weight] + value)

    # walk back through the table to see which items were used
    chosen = []
    w = capacity
    for i in range(n, 0, -1):
        if table[i][w] != table[i - 1][w]:
            chosen.append(items[i - 1])
            w -= items[i - 1][1]
    chosen.reverse()
    return table[n][capacity], chosen


def read_items(path):
    items = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            name, weight, value = [p.strip() for p in line.split(",")]
            items.append((name, int(weight), int(value)))
    return items


def main():
    args = sys.argv[1:]
    if not args:
        print("usage: python backpack.py CAPACITY [items.csv]")
        sys.exit(1)
    capacity = int(args[0])
    items = read_items(args[1]) if len(args) > 1 else SAMPLE

    value, chosen = best_pack(items, capacity)
    print(f"Capacity: {capacity}")
    for name, weight, val in chosen:
        print(f"  {name:<15} weight {weight:>3}  value {val:>3}")
    used = sum(item[1] for item in chosen)
    print(f"Total weight {used}, total value {value}")


if __name__ == "__main__":
    main()
