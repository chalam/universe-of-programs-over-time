import sys


def nums(arg, count):
    parts = arg.split()
    if len(parts) != count:
        raise ValueError
    for p in parts:
        if not (p.isascii() and p.isdigit()):
            raise ValueError
    return [int(p) for p in parts]


def main():
    sys.stdin.reconfigure(encoding="utf-8", errors="surrogateescape")
    sys.stdout.reconfigure(encoding="utf-8", errors="surrogateescape")
    data = sys.stdin.read().split("\n")
    if data and data[-1] == "":
        data.pop()

    out = []
    lines = []
    other = None  # the state U switches to
    pos = 0

    def check_range(a, b):
        if not (1 <= a <= b <= len(lines)):
            raise ValueError

    while pos < len(data):
        cmd = data[pos]
        pos += 1
        if cmd == "Q":
            break
        op = cmd[:1]
        arg = cmd[2:]

        text = []
        if op == "A":
            while pos < len(data) and data[pos] != ".":
                text.append(data[pos])
                pos += 1
            pos += 1  # skip the terminating "."

        try:
            new = None
            if op == "A":
                (n,) = nums(arg, 1)
                if n > len(lines):
                    raise ValueError
                new = lines[:n] + text + lines[n:]
            elif op == "D":
                a, b = nums(arg, 2)
                check_range(a, b)
                new = lines[:a - 1] + lines[b:]
            elif op == "M":
                a, b, t = nums(arg, 3)
                check_range(a, b)
                block = lines[a - 1:b][::-1]
                if t < a:
                    new = lines[:t] + block + lines[t:a - 1] + lines[b:]
                elif b <= t <= len(lines):
                    new = lines[:a - 1] + lines[b:t] + block + lines[t:]
                else:
                    raise ValueError
            elif op == "S":
                parts = arg.split("/")
                if len(parts) != 4 or parts[3].strip():
                    raise ValueError
                (n,) = nums(parts[0], 1)
                check_range(n, n)
                if parts[1] not in lines[n - 1]:
                    raise ValueError
                new = lines[:]
                new[n - 1] = new[n - 1].replace(parts[1], parts[2], 1)
            elif op == "P":
                a, b = nums(arg, 2)
                check_range(a, b)
                for i in range(a, b + 1):
                    out.append(f"{i} {lines[i - 1]}")
            elif op == "F":
                pattern = arg.strip("/")
                for i, s in enumerate(lines, 1):
                    if pattern in s:
                        out.append(f"{i} {s}")
            elif op == "U":
                if other is None:
                    raise ValueError
                lines, other = other, lines
            else:
                raise ValueError

            if new is not None:
                other = lines
                lines = new
        except ValueError:
            out.append("?")

    if out:
        sys.stdout.write("\n".join(out) + "\n")


main()
