import sys


def parse_nums(s, count):
    parts = s.split()
    if len(parts) != count:
        raise ValueError
    for p in parts:
        if not (p.isascii() and p.isdigit()):
            raise ValueError
    return [int(p) for p in parts]


def check_range(a, b, n):
    if not (1 <= a <= b <= n):
        raise ValueError


def main():
    for stream in (sys.stdin, sys.stdout):
        stream.reconfigure(encoding="utf-8", errors="surrogateescape")

    lines = []
    prev = None  # the other state for undo/redo
    out = []

    def read_lines():
        for raw in sys.stdin:
            yield raw[:-1] if raw.endswith("\n") else raw

    source = read_lines()

    for cmd in source:
        if cmd == "Q":
            break
        op = cmd[:1]
        arg = cmd[2:]
        n = len(lines)
        new = None
        try:
            if op == "A":
                # Always consume the text, even if the argument is invalid
                text = []
                for t in source:
                    if t == ".":
                        break
                    text.append(t)
                (pos,) = parse_nums(arg, 1)
                if pos > n:
                    raise ValueError
                new = lines[:pos] + text + lines[pos:]
            elif op == "D":
                a, b = parse_nums(arg, 2)
                check_range(a, b, n)
                new = lines[:a - 1] + lines[b:]
            elif op == "M":
                a, b, t = parse_nums(arg, 3)
                check_range(a, b, n)
                block = lines[a - 1:b][::-1]
                if t <= a - 1:
                    new = lines[:t] + block + lines[t:a - 1] + lines[b:]
                elif b <= t <= n:
                    new = lines[:a - 1] + lines[b:t] + block + lines[t:]
                else:
                    raise ValueError
            elif op == "S":
                parts = arg.split(None, 1)
                if len(parts) != 2:
                    raise ValueError
                (i,) = parse_nums(parts[0], 1)
                check_range(i, i, n)
                pieces = parts[1].split("/")
                if len(pieces) != 4 or pieces[0] or pieces[3]:
                    raise ValueError
                old, repl = pieces[1], pieces[2]
                if old not in lines[i - 1]:
                    raise ValueError
                new = lines[:]
                new[i - 1] = lines[i - 1].replace(old, repl, 1)
            elif op == "P":
                a, b = parse_nums(arg, 2)
                check_range(a, b, n)
                for i in range(a, b + 1):
                    out.append(f"{i} {lines[i - 1]}")
            elif op == "F":
                text = arg.strip("/")
                for i, line in enumerate(lines, 1):
                    if text in line:
                        out.append(f"{i} {line}")
            elif op == "U":
                if prev is None:
                    raise ValueError
                lines, prev = prev, lines
            else:
                raise ValueError
        except ValueError:
            out.append("?")
            new = None
        if new is not None:
            prev = lines
            lines = new

        if len(out) > 10000:
            sys.stdout.write("\n".join(out) + "\n")
            out.clear()

    if out:
        sys.stdout.write("\n".join(out) + "\n")


main()
