import sys
from collections import deque


def next_moves(a, b, size_a, size_b):
    to_b = min(a, size_b - b)
    to_a = min(b, size_a - a)
    return [
        ("Fill jug A", (size_a, b)),
        ("Fill jug B", (a, size_b)),
        ("Empty jug A", (0, b)),
        ("Empty jug B", (a, 0)),
        ("Pour A into B", (a - to_b, b + to_b)),
        ("Pour B into A", (a + to_a, b - to_a)),
    ]


def solve(size_a, size_b, target):
    """Return the shortest list of (move, jugs), or None if it can't be done."""
    start = (0, 0)
    came_from = {start: None}
    queue = deque([start])

    while queue:
        jugs = queue.popleft()
        if target in jugs:
            steps = []
            while came_from[jugs] is not None:
                move, previous = came_from[jugs]
                steps.append((move, jugs))
                jugs = previous
            return steps[::-1]

        for move, new_jugs in next_moves(*jugs, size_a, size_b):
            if new_jugs not in came_from:
                came_from[new_jugs] = (move, jugs)
                queue.append(new_jugs)

    return None


def main():
    args = sys.argv[1:] or ["3", "5", "4"]
    try:
        size_a, size_b, target = [int(arg) for arg in args]
    except ValueError:
        sys.exit("Usage: python water_jugs.py SIZE_A SIZE_B TARGET")
    if size_a < 1 or size_b < 1 or target < 1:
        sys.exit("All numbers must be 1 or more.")

    print(f"Jug A holds {size_a}, jug B holds {size_b}. Goal: measure {target}.\n")
    steps = solve(size_a, size_b, target)
    if steps is None:
        print("That can't be done with these jugs.")
        return

    for number, (move, (a, b)) in enumerate(steps, 1):
        print(f"{number}. {move:<14} A={a}  B={b}")
    print(f"\nDone in {len(steps)} steps.")


if __name__ == "__main__":
    main()
