import random
import sys
from collections import Counter

RANKS = "23456789TJQKA"
SUITS = "CDHS"


def parse_card(text):
    card = text.upper().replace("10", "T")
    if len(card) != 2 or card[0] not in RANKS or card[1] not in SUITS:
        raise ValueError(f"{text} is not a card. Use something like AS, 10H or 7C.")
    return card


def score_hand(cards):
    """Return (strength, tie breakers, name). Bigger is better."""
    values = [RANKS.index(card[0]) + 2 for card in cards]
    counts = Counter(values)
    # biggest groups first, then highest cards
    order = sorted(counts, key=lambda v: (counts[v], v), reverse=True)
    groups = sorted(counts.values(), reverse=True)

    flush = len({card[1] for card in cards}) == 1
    straight = len(counts) == 5 and max(values) - min(values) == 4
    if sorted(values) == [2, 3, 4, 5, 14]:  # the ace counts as a 1 here
        straight = True
        order = [5, 4, 3, 2, 1]

    if straight and flush:
        name = "royal flush" if order[0] == 14 else "straight flush"
        return 8, order, name
    if groups == [4, 1]:
        return 7, order, "four of a kind"
    if groups == [3, 2]:
        return 6, order, "full house"
    if flush:
        return 5, order, "flush"
    if straight:
        return 4, order, "straight"
    if groups == [3, 1, 1]:
        return 3, order, "three of a kind"
    if groups == [2, 2, 1]:
        return 2, order, "two pair"
    if groups == [2, 1, 1, 1]:
        return 1, order, "one pair"
    return 0, order, "high card"


def main():
    if len(sys.argv) == 1:
        deck = [rank + suit for rank in RANKS for suit in SUITS]
        cards = random.sample(deck, 10)
    else:
        try:
            cards = [parse_card(arg) for arg in sys.argv[1:]]
        except ValueError as error:
            sys.exit(str(error))
        if len(cards) != 10:
            sys.exit("Enter 10 cards, 5 for each player.")
        if len(set(cards)) != 10:
            sys.exit("The same card was entered twice.")

    hands = [cards[:5], cards[5:]]
    scores = [score_hand(hand) for hand in hands]
    for number, (hand, score) in enumerate(zip(hands, scores), start=1):
        print(f"Player {number}: {' '.join(hand)}  ({score[2]})")

    if scores[0][:2] == scores[1][:2]:
        print("It's a tie!")
    else:
        winner = 1 if scores[0][:2] > scores[1][:2] else 2
        print(f"Player {winner} wins!")


if __name__ == "__main__":
    main()
