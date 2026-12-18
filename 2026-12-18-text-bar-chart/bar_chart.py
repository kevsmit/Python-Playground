import sys


def read_pairs(lines):
    data = []
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "," in line:
            label, value = line.rsplit(",", 1)
        else:
            parts = line.split()
            if len(parts) < 2:
                print("skipping:", line)
                continue
            label, value = " ".join(parts[:-1]), parts[-1]
        try:
            data.append((label.strip(), float(value)))
        except ValueError:
            print("skipping:", line)
    return data


def draw(data, width=40):
    if not data:
        print("nothing to chart")
        return
    biggest = max(v for _, v in data)
    label_width = max(len(label) for label, _ in data)
    for label, value in data:
        if biggest > 0:
            length = round(value / biggest * width)
        else:
            length = 0
        bar = "#" * max(length, 0)
        shown = int(value) if value == int(value) else round(value, 2)
        print(f"{label.rjust(label_width)} | {bar} {shown}")


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            lines = f.readlines()
    else:
        print("Type label and number on each line (ex: apples 12). Blank line to finish.")
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if not line.strip():
                break
            lines.append(line)
    print()
    draw(read_pairs(lines))


if __name__ == "__main__":
    main()
