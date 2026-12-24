lines = []
previous = None


def check(condition):
    if not condition:
        raise ValueError


def parse_range(args):
    first, last = map(int, args.split()[:2])
    check(1 <= first <= last <= len(lines))
    return first, last


def show(number):
    print(number, lines[number - 1])


def change(new_lines):
    global lines, previous
    lines, previous = new_lines, lines


def append(args):
    text = list(iter(input, "."))
    after = int(args)
    check(0 <= after <= len(lines))
    change(lines[:after] + text + lines[after:])


def delete(args):
    first, last = parse_range(args)
    change(lines[:first - 1] + lines[last:])


def move(args):
    first, last = parse_range(args)
    target = int(args.split()[2])
    check(0 <= target < first or last <= target <= len(lines))
    block = lines[first - 1:last][::-1]
    if target < first:
        change(lines[:target] + block + lines[target:first - 1] + lines[last:])
    else:
        change(lines[:first - 1] + lines[last:target] + block + lines[target:])


def substitute(args):
    number, pattern = args.split(" ", 1)
    number = int(number)
    _, old, new, _ = pattern.split("/")
    check(1 <= number <= len(lines) and old in lines[number - 1])
    changed = lines[number - 1].replace(old, new, 1)
    change(lines[:number - 1] + [changed] + lines[number:])


def print_lines(args):
    first, last = parse_range(args)
    for number in range(first, last + 1):
        show(number)


def find(args):
    text = args.strip("/")
    for number, line in enumerate(lines, 1):
        if text in line:
            show(number)


def undo(args):
    check(previous is not None)
    change(previous)


COMMANDS = {"A": append, "D": delete, "M": move, "S": substitute,
            "P": print_lines, "F": find, "U": undo}

for command in iter(input, "Q"):
    try:
        COMMANDS[command[:1]](command[2:])
    except (KeyError, ValueError):
        print("?")
