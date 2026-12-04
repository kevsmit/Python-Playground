"""Show the current time (or a given time) as a binary clock."""

import sys
from datetime import datetime


def to_columns(hh, mm, ss):
    # each digit becomes its own column, like the real binary clocks
    digits = f"{hh:02d}{mm:02d}{ss:02d}"
    return [int(d) for d in digits]


def draw(hh, mm, ss):
    cols = to_columns(hh, mm, ss)
    lines = []
    for bit in (8, 4, 2, 1):
        row = []
        for i, d in enumerate(cols):
            row.append("O" if d & bit else ".")
            if i in (1, 3):
                row.append(" ")
        lines.append(f"{bit}  " + " ".join(row))
    lines.append("   " + " ".join(f"{hh:02d}") + "   " + " ".join(f"{mm:02d}")
                 + "   " + " ".join(f"{ss:02d}"))
    return "\n".join(lines)


def main():
    if len(sys.argv) > 1:
        try:
            t = datetime.strptime(sys.argv[1], "%H:%M:%S")
        except ValueError:
            print("Use the format HH:MM:SS, e.g. 13:45:07")
            return
    else:
        t = datetime.now()
    print(draw(t.hour, t.minute, t.second))


if __name__ == "__main__":
    main()
