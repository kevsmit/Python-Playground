"""Play Nim against the computer. Whoever takes the last stone wins."""
import argparse
import random


def best_move(piles):
    """Return (pile index, stones to take) for the computer."""
    total = 0
    for pile in piles:
        total ^= pile

    # If the XOR is not zero there is always a move that makes it zero,
    # which leaves the other player in a losing spot.
    if total:
        for i, pile in enumerate(piles):
            if pile ^ total < pile:
                return i, pile - (pile ^ total)

    # Losing spot, so just take one from the biggest pile and hope.
    return piles.index(max(piles)), 1


def show(piles):
    print()
    for i, pile in enumerate(piles, 1):
        print(f"Pile {i}: {'o ' * pile}({pile})")


def ask_move(piles):
    while True:
        text = input("Your move (pile stones): ").split()
        try:
            pile, take = map(int, text)
        except ValueError:
            print("Type two numbers, like: 2 3")
            continue
        if not 1 <= pile <= len(piles):
            print("There is no pile with that number.")
        elif not 1 <= take <= piles[pile - 1]:
            print("You can't take that many from that pile.")
        else:
            return pile - 1, take


def play(piles, your_turn=True):
    while any(piles):
        show(piles)
        if your_turn:
            pile, take = ask_move(piles)
        else:
            pile, take = best_move(piles)
            print(f"Computer takes {take} from pile {pile + 1}")
        piles[pile] -= take
        your_turn = not your_turn

    # The turn already switched, so the winner is the one who just moved.
    print("\nComputer wins!" if your_turn else "\nYou win!")


def main():
    parser = argparse.ArgumentParser(description="Play Nim against the computer.")
    parser.add_argument("piles", nargs="*", type=int, help="pile sizes, e.g. 3 4 5")
    parser.add_argument("--second", action="store_true", help="let the computer go first")
    args = parser.parse_args()

    piles = args.piles or [random.randint(1, 7) for _ in range(3)]
    if min(piles) < 1:
        parser.error("piles need at least 1 stone")

    try:
        play(piles, your_turn=not args.second)
    except (EOFError, KeyboardInterrupt):
        print("\nBye!")


if __name__ == "__main__":
    main()
