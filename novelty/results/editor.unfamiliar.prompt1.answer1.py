import sys


def parse_nums(text, count):
    parts = text.split()
    if len(parts) != count:
        raise ValueError
    for p in parts:
        if not (p.isascii() and p.isdigit()):
            raise ValueError
    return [int(p) for p in parts]


def check_range(a, b, size):
    if not (1 <= a <= b <= size):
        raise ValueError


def main():
    for stream in (sys.stdin, sys.stdout):
        stream.reconfigure(encoding="utf-8", errors="surrogateescape")

    source = (l[:-1] if l.endswith("\n") else l for l in sys.stdin)
    lines = []
    previous = None  # the other state for undo; None if nothing changed yet
    out = []

    for cmd in source:
        if cmd == "Q":
            break
        op = cmd[:1]
        args = cmd[2:]

        text = []
        if op == "A":
            # Always consume the text, even if the command is invalid
            for t in source:
                if t == ".":
                    break
                text.append(t)

        try:
            new = None
            size = len(lines)
            if op == "A":
                (n,) = parse_nums(args, 1)
                if n > size:
                    raise ValueError
                new = lines[:n] + text + lines[n:]
            elif op == "D":
                a, b = parse_nums(args, 2)
                check_range(a, b, size)
                new = lines[:a - 1] + lines[b:]
            elif op == "M":
                a, b, t = parse_nums(args, 3)
                check_range(a, b, size)
                block = lines[a - 1:b][::-1]
                if t <= a - 1:
                    new = lines[:t] + block + lines[t:a - 1] + lines[b:]
                elif b <= t <= size:
                    new = lines[:a - 1] + lines[b:t] + block + lines[t:]
                else:
                    raise ValueError
            elif op == "S":
                parts = args.split("/")
                if len(parts) != 4 or parts[3].strip():
                    raise ValueError
                (n,) = parse_nums(parts[0], 1)
                check_range(n, n, size)
                old, repl = parts[1], parts[2]
                line = lines[n - 1]
                pos = line.find(old)
                if pos < 0:
                    raise ValueError
                new = lines[:]
                new[n - 1] = line[:pos] + repl + line[pos + len(old):]
            elif op == "P":
                a, b = parse_nums(args, 2)
                check_range(a, b, size)
                for i in range(a, b + 1):
                    out.append(f"{i} {lines[i - 1]}")
            elif op == "F":
                needle = args.strip("/")
                for i, line in enumerate(lines, 1):
                    if needle in line:
                        out.append(f"{i} {line}")
            elif op == "U":
                if previous is None:
                    raise ValueError
                lines, previous = previous, lines
            else:
                raise ValueError

            if new is not None:
                previous = lines
                lines = new
        except ValueError:
            out.append("?")

    if out:
        sys.stdout.write("\n".join(out) + "\n")


main()
