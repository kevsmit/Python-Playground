"""Print a month calendar without using the calendar module."""

import argparse
from datetime import date

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]


def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def days_in_month(year, month):
    if month == 2:
        return 29 if is_leap(year) else 28
    if month in (4, 6, 9, 11):
        return 30
    return 31


def first_weekday(year, month):
    # Zeller-style formula. Returns 0 = Sunday ... 6 = Saturday.
    t = [0, 3, 2, 5, 0, 3, 5, 1, 4, 6, 2, 4]
    y = year - 1 if month < 3 else year
    return (y + y // 4 - y // 100 + y // 400 + t[month - 1] + 1) % 7


def build_month(year, month, highlight=None):
    lines = [f"{MONTHS[month - 1]} {year}".center(20), "Su Mo Tu We Th Fr Sa"]
    cells = ["  "] * first_weekday(year, month)
    for day in range(1, days_in_month(year, month) + 1):
        text = f"{day:2}"
        if day == highlight:
            text = "**"
        cells.append(text)
    for i in range(0, len(cells), 7):
        lines.append(" ".join(cells[i:i + 7]))
    return "\n".join(lines)


def main():
    today = date.today()
    parser = argparse.ArgumentParser(description="Print a month calendar.")
    parser.add_argument("month", nargs="?", type=int, default=today.month)
    parser.add_argument("year", nargs="?", type=int, default=today.year)
    args = parser.parse_args()

    if not 1 <= args.month <= 12:
        parser.error("month must be 1-12")

    mark = today.day if (args.year, args.month) == (today.year, today.month) else None
    print(build_month(args.year, args.month, mark))


if __name__ == "__main__":
    main()
