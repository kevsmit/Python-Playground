import random
import sys


def pick_pairs(names, avoid=None, tries=1000):
    # avoid is a set of (giver, receiver) pairs that aren't allowed
    avoid = avoid or set()
    for _ in range(tries):
        receivers = names[:]
        random.shuffle(receivers)
        ok = True
        for giver, receiver in zip(names, receivers):
            if giver == receiver or (giver, receiver) in avoid:
                ok = False
                break
        if ok:
            return list(zip(names, receivers))
    return None


def read_names(path):
    names = []
    avoid = set()
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            # "Kevin: Sarah" means Kevin and Sarah shouldn't get each other
            if ":" in line:
                person, other = [p.strip() for p in line.split(":", 1)]
                names.append(person)
                avoid.add((person, other))
                avoid.add((other, person))
            else:
                names.append(line)
    return names, avoid


def main():
    if len(sys.argv) == 2 and sys.argv[1].endswith(".txt"):
        names, avoid = read_names(sys.argv[1])
    else:
        names, avoid = sys.argv[1:], set()

    if len(names) < 2:
        print("Need at least 2 people.")
        print("Usage: python secret_santa.py Alice Bob Carol")
        print("   or: python secret_santa.py names.txt")
        return

    if len(set(names)) != len(names):
        print("Looks like someone is listed twice.")
        return

    pairs = pick_pairs(names, avoid)
    if pairs is None:
        print("Couldn't find a draw that works with those rules.")
        return

    for giver, receiver in pairs:
        print(f"{giver} -> {receiver}")


if __name__ == "__main__":
    main()
