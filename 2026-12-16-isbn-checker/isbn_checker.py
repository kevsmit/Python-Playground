"""Check ISBN-10 and ISBN-13 numbers and convert between them."""

import sys


def clean(isbn):
    return isbn.replace("-", "").replace(" ", "").upper()


def valid_isbn10(isbn):
    if len(isbn) != 10 or not isbn[:9].isdigit():
        return False
    if not (isbn[9].isdigit() or isbn[9] == "X"):
        return False
    total = 0
    for i, ch in enumerate(isbn):
        value = 10 if ch == "X" else int(ch)
        total += value * (10 - i)
    return total % 11 == 0


def valid_isbn13(isbn):
    if len(isbn) != 13 or not isbn.isdigit():
        return False
    total = sum(int(d) * (1 if i % 2 == 0 else 3) for i, d in enumerate(isbn))
    return total % 10 == 0


def isbn10_to_13(isbn):
    body = "978" + isbn[:9]
    total = sum(int(d) * (1 if i % 2 == 0 else 3) for i, d in enumerate(body))
    check = (10 - total % 10) % 10
    return body + str(check)


def isbn13_to_10(isbn):
    if not isbn.startswith("978"):
        return None
    body = isbn[3:12]
    total = sum(int(d) * (10 - i) for i, d in enumerate(body))
    check = (11 - total % 11) % 11
    return body + ("X" if check == 10 else str(check))


def check(raw):
    isbn = clean(raw)
    if len(isbn) == 10:
        if valid_isbn10(isbn):
            return f"{raw}: valid ISBN-10 (ISBN-13 is {isbn10_to_13(isbn)})"
        return f"{raw}: not a valid ISBN-10"
    if len(isbn) == 13:
        if valid_isbn13(isbn):
            other = isbn13_to_10(isbn)
            extra = f" (ISBN-10 is {other})" if other else " (no ISBN-10 version)"
            return f"{raw}: valid ISBN-13{extra}"
        return f"{raw}: not a valid ISBN-13"
    return f"{raw}: wrong length, ISBNs have 10 or 13 digits"


def main():
    numbers = sys.argv[1:]
    if not numbers:
        entry = input("Enter an ISBN: ").strip()
        numbers = [entry] if entry else []
    for n in numbers:
        print(check(n))


if __name__ == "__main__":
    main()
