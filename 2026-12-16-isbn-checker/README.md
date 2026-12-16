# ISBN Checker

Checks if a book's ISBN number is real by doing the check digit math. Works with both the old 10 digit ones and the newer 13 digit ones, and tells you what the other version of the number would be.

Dashes and spaces are fine, it ignores them.

## Run

Check one or more numbers:

    python isbn_checker.py 0-306-40615-2 978-0-306-40615-7

Or run it with nothing and it'll ask you:

    python isbn_checker.py
