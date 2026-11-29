import sys

ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven",
        "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen",
        "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty",
        "seventy", "eighty", "ninety"]
BIG = ["", "thousand", "million", "billion", "trillion"]


def under_thousand(n):
    parts = []
    if n >= 100:
        parts.append(ONES[n // 100] + " hundred")
        n %= 100
    if n >= 20:
        word = TENS[n // 10]
        if n % 10:
            word += "-" + ONES[n % 10]
        parts.append(word)
    elif n > 0:
        parts.append(ONES[n])
    return " ".join(parts)


def to_words(n):
    if n == 0:
        return "zero"
    if n < 0:
        return "negative " + to_words(-n)
    chunks = []
    i = 0
    while n > 0:
        if i >= len(BIG):
            raise ValueError("number too big")
        n, chunk = divmod(n, 1000)
        if chunk:
            words = under_thousand(chunk)
            if BIG[i]:
                words += " " + BIG[i]
            chunks.append(words)
        i += 1
    return " ".join(reversed(chunks))


def main():
    if len(sys.argv) < 2:
        print("usage: python words.py NUMBER [NUMBER ...]")
        return
    for arg in sys.argv[1:]:
        try:
            print(f"{arg}: {to_words(int(arg.replace(',', '')))}")
        except ValueError as e:
            print(f"{arg}: can't convert ({e})")


if __name__ == "__main__":
    main()
