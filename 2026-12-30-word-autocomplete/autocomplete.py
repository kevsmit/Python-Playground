"""Suggest words that start with whatever you type, using a trie."""
import argparse
import re

SAMPLE = """
apple apple apple application apply april banana band bandana bank
cat catch category cater code coffee cold color python pytest puzzle
program program progress project print
"""


class Trie:
    def __init__(self):
        self.children = {}
        self.count = 0  # how many times a word ended here

    def add(self, word):
        node = self
        for letter in word:
            node = node.children.setdefault(letter, Trie())
        node.count += 1

    def find(self, prefix):
        """Return the node at the end of prefix, or None."""
        node = self
        for letter in prefix:
            node = node.children.get(letter)
            if node is None:
                return None
        return node

    def words(self, prefix=""):
        """Yield (word, count) for every word below this node."""
        if self.count:
            yield prefix, self.count
        for letter, child in self.children.items():
            yield from child.words(prefix + letter)

    def suggest(self, prefix, limit=5):
        node = self.find(prefix)
        if node is None:
            return []
        # Most common first, then alphabetical.
        found = sorted(node.words(prefix), key=lambda pair: (-pair[1], pair[0]))
        return [word for word, _ in found[:limit]]


def build(text):
    trie = Trie()
    for word in re.findall(r"[a-z]+", text.lower()):
        trie.add(word)
    return trie


def show(trie, prefix, limit):
    matches = trie.suggest(prefix.lower(), limit)
    print(", ".join(matches) if matches else "No matches.")


def main():
    parser = argparse.ArgumentParser(description="Suggest words from a prefix.")
    parser.add_argument("prefix", nargs="?", help="start of a word")
    parser.add_argument("--file", help="text file to learn words from")
    parser.add_argument("--limit", type=int, default=5, help="most words to show")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("limit must be at least 1")

    text = SAMPLE
    if args.file:
        try:
            with open(args.file, encoding="utf-8", errors="replace") as f:
                text = f.read()
        except OSError as error:
            parser.error(f"can't read file: {error}")
    trie = build(text)

    if args.prefix:
        show(trie, args.prefix, args.limit)
        return

    print("Type the start of a word, or press Enter to quit.")
    try:
        while prefix := input("> ").strip():
            show(trie, prefix, args.limit)
    except (EOFError, KeyboardInterrupt):
        print()


if __name__ == "__main__":
    main()
