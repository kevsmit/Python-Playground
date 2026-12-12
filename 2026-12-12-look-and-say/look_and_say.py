import sys


def next_term(s):
    out = []
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        out.append(str(j - i) + s[i])
        i = j
    return "".join(out)


def main():
    args = sys.argv[1:]
    count = 10
    start = "1"
    if args:
        count = int(args[0])
    if len(args) > 1:
        start = args[1]
        if not start.isdigit():
            print("start should only be digits")
            return

    term = start
    prev_len = None
    for n in range(1, count + 1):
        if len(term) <= 60:
            shown = term
        else:
            shown = term[:57] + "..."
        growth = ""
        if prev_len:
            growth = f"  (x{len(term) / prev_len:.2f})"
        print(f"{n:>3}: {shown}  [{len(term)} digits]{growth}")
        prev_len = len(term)
        term = next_term(term)


if __name__ == "__main__":
    main()
