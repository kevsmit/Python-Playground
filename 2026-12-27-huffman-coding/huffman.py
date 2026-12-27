import heapq
import sys
from collections import Counter


def build_codes(text):
    counts = Counter(text)
    if len(counts) == 1:
        return {text[0]: "0"}

    # the number in the middle breaks ties so heapq never compares the dicts
    heap = [(n, i, {ch: ""}) for i, (ch, n) in enumerate(counts.items())]
    heapq.heapify(heap)
    next_id = len(heap)

    while len(heap) > 1:
        n1, _, left = heapq.heappop(heap)
        n2, _, right = heapq.heappop(heap)
        merged = {ch: "0" + code for ch, code in left.items()}
        merged.update({ch: "1" + code for ch, code in right.items()})
        heapq.heappush(heap, (n1 + n2, next_id, merged))
        next_id += 1

    return heap[0][2] if heap else {}


def encode(text, codes):
    return "".join(codes[ch] for ch in text)


def decode(bits, codes):
    lookup = {code: ch for ch, code in codes.items()}
    result = []
    current = ""
    for bit in bits:
        current += bit
        if current in lookup:
            result.append(lookup[current])
            current = ""
    return "".join(result)


def main():
    text = " ".join(sys.argv[1:]) or input("Text to encode: ")
    if not text:
        print("Nothing to encode.")
        return

    codes = build_codes(text)
    bits = encode(text, codes)
    counts = Counter(text)

    print("Char  Count  Code")
    for ch, code in sorted(codes.items(), key=lambda item: (len(item[1]), item[1])):
        print(f"{ch!r:<5} {counts[ch]:>5}  {code}")

    before = len(text.encode("utf-8")) * 8
    print(f"\nEncoded: {bits}")
    print(f"Decoded: {decode(bits, codes)}")
    print(f"Size: {before} bits -> {len(bits)} bits (not counting the code table)")


if __name__ == "__main__":
    main()
