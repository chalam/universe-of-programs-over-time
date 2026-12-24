import sys


def num(s):
    if not (s.isascii() and s.isdigit()):
        raise ValueError
    s = s.lstrip("0") or "0"
    if len(s) > 18:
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
    inp = data.split("\n")
    if inp and inp[-1] == "":
        inp.pop()
    inp = [s[:-1] if s.endswith("\r") else s for s in inp]

    out = []
    lines = []
    prev = None  # the other state for undo/redo
    pos = 0
    while pos < len(inp):
        line = inp[pos]
        pos += 1
        cmd = line[:1]
        well_formed = len(line) == 1 or line[1:2] == " "
        arg = line[2:]

        text = []
        if cmd == "A" and well_formed:
            while pos < len(inp) and inp[pos] != ".":
                text.append(inp[pos])
                pos += 1
            pos += 1  # skip the terminating "."

        try:
            if not well_formed:
                raise ValueError
            n = len(lines)
            new = None
            if cmd == "A":
                (k,) = nums(arg, 1)
                if k > n:
                    raise ValueError
                new = lines[:k] + text + lines[k:]
            elif cmd == "D":
                a, b = nums(arg, 2)
                check_range(a, b, n)
                new = lines[:a - 1] + lines[b:]
            elif cmd == "M":
                a, b, t = nums(arg, 3)
                check_range(a, b, n)
                block = lines[a - 1:b]
                if t < a:
                    new = lines[:t] + block + lines[t:a - 1] + lines[b:]
                elif b <= t <= n:
                    new = lines[:a - 1] + lines[b:t] + block + lines[t:]
                else:
                    raise ValueError
            elif cmd == "S":
                first, _, rest = arg.lstrip(" ").partition(" ")
                k = num(first)
                check_range(k, k, n)
                parts = rest.lstrip(" ").split("/")
                if len(parts) != 4 or parts[0] or parts[3]:
                    raise ValueError
                old, repl = parts[1], parts[2]
                if old not in lines[k - 1]:
                    raise ValueError
                new = lines[:]
                new[k - 1] = lines[k - 1].replace(old, repl, 1)
            elif cmd == "P":
                a, b = nums(arg, 2)
                check_range(a, b, n)
                for i in range(a, b + 1):
                    out.append("%d %s" % (i, lines[i - 1]))
            elif cmd == "F":
                pat = arg.strip("/")
                for i, s in enumerate(lines, 1):
                    if pat in s:
                        out.append("%d %s" % (i, s))
            elif cmd == "U":
                nums(arg, 0)
                if prev is None:
                    raise ValueError
                new = prev
            elif cmd == "Q":
                nums(arg, 0)
                break
            else:
                raise ValueError
            if new is not None:
                prev, lines = lines, new
        except ValueError:
            out.append("?")

    if out:
        result = "\n".join(out) + "\n"
        sys.stdout.buffer.write(result.encode("utf-8", "surrogateescape"))
        sys.stdout.buffer.flush()


main()
