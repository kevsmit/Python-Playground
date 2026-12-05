import re
import sys

VOWELS = "aeiou"


def word_to_pig(word):
    lower = word.lower()
    if lower[0] in VOWELS:
        out = lower + "way"
    else:
        i = 0
        while i < len(lower) and lower[i] not in VOWELS:
            # treat "qu" as one sound, like in "queen"
            if lower[i] == "q" and i + 1 < len(lower) and lower[i + 1] == "u":
                i += 2
                break
            # y counts as a vowel if it's not the first letter
            if lower[i] == "y" and i > 0:
                break
            i += 1
        out = lower[i:] + lower[:i] + "ay"

    if word.isupper() and len(word) > 1:
        return out.upper()
    if word[0].isupper():
        return out.capitalize()
    return out


def translate(text):
    return re.sub(r"[A-Za-z]+", lambda m: word_to_pig(m.group()), text)


def main():
    if len(sys.argv) > 1:
        print(translate(" ".join(sys.argv[1:])))
        return

    print("Type a sentence (blank line to quit)")
    while True:
        line = input("> ")
        if not line.strip():
            break
        print(translate(line))


if __name__ == "__main__":
    main()
