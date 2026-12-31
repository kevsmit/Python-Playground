"""Work out math expressions like 2 + 3 * (4 - 1) without using eval()."""

import operator
import re
import sys

# symbol: (precedence, function)
OPERATORS = {
    "+": (1, operator.add),
    "-": (1, operator.sub),
    "*": (2, operator.mul),
    "/": (2, operator.truediv),
    "%": (2, operator.mod),
    "neg": (3, operator.neg),
    "^": (4, operator.pow),
}
RIGHT_TO_LEFT = {"^", "neg"}
MAX_POWER = 1000

TOKEN = re.compile(r"\s*(\d+\.?\d*|\.\d+|[-+*/%^()])")


def tokenize(text):
    """Split the text into numbers, operators and brackets."""
    text = text.strip()
    tokens = []
    pos = 0
    while pos < len(text):
        match = TOKEN.match(text, pos)
        if not match:
            raise ValueError(f"I don't understand '{text[pos:].strip()[0]}'")
        tokens.append(match.group(1))
        pos = match.end()
    return tokens


def to_postfix(tokens):
    """Reorder the tokens so 2 + 3 becomes 2 3 + (shunting-yard algorithm)."""
    output = []
    stack = []
    want_number = True  # True when a number should come next

    for token in tokens:
        if token[0].isdigit() or token[0] == ".":
            if not want_number:
                raise ValueError(f"missing an operator before {token}")
            output.append(float(token) if "." in token else int(token))
            want_number = False
        elif token == "(":
            if not want_number:
                raise ValueError("missing an operator before (")
            stack.append(token)
        elif token == ")":
            if want_number:
                raise ValueError("missing a number before )")
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            if not stack:
                raise ValueError("there is an extra )")
            stack.pop()
        elif want_number:
            if token != "-":
                raise ValueError(f"missing a number before {token}")
            stack.append("neg")
        else:
            level = OPERATORS[token][0]
            while stack and stack[-1] != "(":
                top = OPERATORS[stack[-1]][0]
                if top > level or (top == level and token not in RIGHT_TO_LEFT):
                    output.append(stack.pop())
                else:
                    break
            stack.append(token)
            want_number = True

    if want_number:
        raise ValueError("the expression is not finished")
    while stack:
        token = stack.pop()
        if token == "(":
            raise ValueError("there is a ( that never closes")
        output.append(token)
    return output


def solve_postfix(postfix):
    """Work through the reordered tokens using a stack."""
    stack = []
    for token in postfix:
        if not isinstance(token, str):
            stack.append(token)
        elif token == "neg":
            stack.append(-stack.pop())
        else:
            right = stack.pop()
            left = stack.pop()
            if token == "^":
                if abs(right) > MAX_POWER or abs(left) > 10**9:
                    raise ValueError("that power is too big")
                if left < 0 and right != int(right):
                    raise ValueError("can't take a root of a negative number")
            stack.append(OPERATORS[token][1](left, right))
    return stack[0]


def calculate(text):
    return solve_postfix(to_postfix(tokenize(text)))


def show(text):
    """Print the answer or a short error. Returns True if it worked."""
    try:
        answer = calculate(text)
        if isinstance(answer, float):
            answer = f"{answer:.10g}"  # hides things like 0.30000000000000004
        print(f"= {answer}")
        return True
    except ZeroDivisionError:
        print("Error: can't divide by zero")
    except OverflowError:
        print("Error: that number is too big")
    except ValueError as error:
        print(f"Error: {error}")
    return False


def main():
    if len(sys.argv) > 1:
        sys.exit(0 if show(" ".join(sys.argv[1:])) else 1)

    print("Type some math, or q to quit.")
    while True:
        try:
            text = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if text.lower() in ("q", "quit", "exit"):
            break
        if text:
            show(text)


if __name__ == "__main__":
    main()
