import sys


def num(s):
    if not (s.isascii() and s.isdigit()):
        raise ValueError
    return int(s)


def nums(arg, count):
    parts = arg.split()
    if len(parts) != count:
        raise ValueError
    return [num(p) for p in parts]


def check_range(a, b, n):
    if not (1 <= a <= b <= n):
        raise ValueError


def main():
    data = sys.stdin.buffer.read().decode("utf-8", "surrogateescape")
    data = data.replace("\r\n", "\n")
    inp = data.split("\n")
    if inp[-1] == "":
        inp.pop()

    out = []
    lines = []
    prev = None  # the other state for undo/redo
    pos = 0
    while pos < len(inp):
        line = inp[pos]
        pos += 1
        cmd = line[:1]
        arg = line[2:]
        text = []
        try:
            if len(line) > 1 and line[1] != " ":
                raise ValueError
            if cmd == "A":
                while pos < len(inp) and inp[pos] != ".":
                    text.append(inp[pos])
                    pos += 1
                pos += 1  # skip the terminator
                (n,) = nums(arg, 1)
                if n > len(lines):
                    raise ValueError
                new = lines[:n] + text + lines[n:]
                prev, lines = lines, new
            elif cmd == "D":
                a, b = nums(arg, 2)
                check_range(a, b, len(lines))
                new = lines[:a - 1] + lines[b:]
                prev, lines = lines, new
            elif cmd == "M":
                a, b, t = nums(arg, 3)
                check_range(a, b, len(lines))
                if t > len(lines) or a <= t < b:
                    raise ValueError
                block = lines[a - 1:b]
                if t < a:
                    new = lines[:t] + block + lines[t:a - 1] + lines[b:]
                else:
                    new = lines[:a - 1] + lines[b:t] + block + lines[t:]
                prev, lines = lines, new
            elif cmd == "S":
                first, _, rest = arg.strip(" ").partition(" ")
                n = num(first)
                check_range(n, n, len(lines))
                parts = rest.strip(" ").split("/")
                if len(parts) != 4 or parts[0] or parts[3]:
                    raise ValueError
                old, repl = parts[1], parts[2]
                if old not in lines[n - 1]:
                    raise ValueError
                new = lines[:]
                new[n - 1] = new[n - 1].replace(old, repl, 1)
                prev, lines = lines, new
            elif cmd == "P":
                a, b = nums(arg, 2)
                check_range(a, b, len(lines))
                for i in range(a, b + 1):
                    out.append(f"{i} {lines[i - 1]}")
            elif cmd == "F":
                pat = arg.strip("/")
                for i, s in enumerate(lines, 1):
                    if pat in s:
                        out.append(f"{i} {s}")
            elif cmd == "U":
                if arg.strip() or prev is None:
                    raise ValueError
                prev, lines = lines, prev
            elif cmd == "Q":
                if arg.strip():
                    raise ValueError
                break
            else:
                raise ValueError
        except ValueError:
            out.append("?")

    if out:
        result = "\n".join(out) + "\n"
        sys.stdout.buffer.write(result.encode("utf-8", "surrogateescape"))
        sys.stdout.buffer.flush()


main()
