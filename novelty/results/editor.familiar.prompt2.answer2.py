import sys


class EditError(Exception):
    pass


def num(s):
    if not (s.isascii() and s.isdigit()):
        raise EditError
    try:
        return int(s)
    except ValueError:
        raise EditError


def nums(arg, count):
    parts = arg.split()
    if len(parts) != count:
        raise EditError
    return [num(p) for p in parts]


def check_range(a, b, size):
    if not (1 <= a <= b <= size):
        raise EditError


def main():
    data = sys.stdin.buffer.read().decode("utf-8", "surrogateescape")
    inp = data.split("\n")
    if inp and inp[-1] == "":
        inp.pop()
    inp = [s[:-1] if s.endswith("\r") else s for s in inp]

    out = []
    lines = []
    prev = None  # state to restore on undo; None if nothing changed yet
    pos = 0

    while pos < len(inp):
        cmd, _, arg = inp[pos].partition(" ")
        pos += 1
        try:
            new = None
            if cmd == "A":
                text = []
                while pos < len(inp):
                    s = inp[pos]
                    pos += 1
                    if s == ".":
                        break
                    text.append(s)
                (n,) = nums(arg, 1)
                if n > len(lines):
                    raise EditError
                new = lines[:n] + text + lines[n:]
            elif cmd == "D":
                a, b = nums(arg, 2)
                check_range(a, b, len(lines))
                new = lines[:a - 1] + lines[b:]
            elif cmd == "M":
                a, b, t = nums(arg, 3)
                check_range(a, b, len(lines))
                block = lines[a - 1:b]
                if t < a:
                    new = lines[:t] + block + lines[t:a - 1] + lines[b:]
                elif b <= t <= len(lines):
                    new = lines[:a - 1] + lines[b:t] + block + lines[t:]
                else:
                    raise EditError
            elif cmd == "S":
                parts = arg.strip().split(None, 1)
                if len(parts) != 2:
                    raise EditError
                n = num(parts[0])
                check_range(n, n, len(lines))
                pieces = parts[1].split("/")
                if len(pieces) != 4 or pieces[0] or pieces[3]:
                    raise EditError
                old, repl = pieces[1], pieces[2]
                if old not in lines[n - 1]:
                    raise EditError
                new = lines[:]
                new[n - 1] = new[n - 1].replace(old, repl, 1)
            elif cmd == "P":
                a, b = nums(arg, 2)
                check_range(a, b, len(lines))
                for i in range(a, b + 1):
                    out.append(f"{i} {lines[i - 1]}")
            elif cmd == "F":
                text = arg.strip("/")
                for i, s in enumerate(lines, 1):
                    if text in s:
                        out.append(f"{i} {s}")
            elif cmd == "U":
                if arg.strip() or prev is None:
                    raise EditError
                new = prev
            elif cmd == "Q":
                if arg.strip():
                    raise EditError
                break
            else:
                raise EditError
            if new is not None:
                prev, lines = lines, new
        except EditError:
            out.append("?")

    if out:
        result = "\n".join(out) + "\n"
        sys.stdout.buffer.write(result.encode("utf-8", "surrogateescape"))
        sys.stdout.buffer.flush()


main()
