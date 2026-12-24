import re
import sys


def parse(line):
    """Return (command, args) or None if the line is malformed."""
    m = re.fullmatch(r"([ADMP])((?:\s+[0-9]+)+)\s*", line)
    if m:
        try:
            nums = [int(x) for x in m.group(2).split()]
        except ValueError:  # absurdly long number
            return None
        if len(nums) != {"A": 1, "D": 2, "M": 3, "P": 2}[m.group(1)]:
            return None
        return m.group(1), nums
    m = re.fullmatch(r"S\s+([0-9]+)\s+/([^/]*)/([^/]*)/\s*", line)
    if m:
        try:
            return "S", [int(m.group(1)), m.group(2), m.group(3)]
        except ValueError:
            return None
    m = re.fullmatch(r"F\s+/(.*)/\s*", line)
    if m:
        return "F", [m.group(1)]
    m = re.fullmatch(r"([UQ])\s*", line)
    if m:
        return m.group(1), []
    return None


def read_line():
    s = sys.stdin.readline()
    if not s:
        return None
    return s[:-1] if s.endswith("\n") else s


def read_text():
    lines = []
    while True:
        s = read_line()
        if s is None or s == ".":
            return lines
        lines.append(s)


def main():
    for stream in (sys.stdin, sys.stdout):
        stream.reconfigure(encoding="utf-8", errors="surrogateescape")

    buf = []
    other = None  # the buffer that U switches to

    while True:
        line = read_line()
        if line is None:
            break

        # Any A command, good or bad, is followed by its text lines.
        text = read_text() if re.match(r"A(\s|$)", line) else []

        parsed = parse(line)
        if parsed is None:
            print("?")
            continue
        cmd, args = parsed
        size = len(buf)
        new = None  # set to the new buffer when a change succeeds
        ok = True

        if cmd == "Q":
            break
        elif cmd == "U":
            if other is None:
                ok = False
            else:
                buf, other = other, buf
        elif cmd == "F":
            for i, s in enumerate(buf, 1):
                if args[0] in s:
                    print(f"{i} {s}")
        elif cmd == "A":
            n = args[0]
            if n <= size:
                new = buf[:n] + text + buf[n:]
            else:
                ok = False
        elif cmd == "S":
            n, old, repl = args
            if 1 <= n <= size and old in buf[n - 1]:
                new = buf[:]
                new[n - 1] = new[n - 1].replace(old, repl, 1)
            else:
                ok = False
        else:  # D, M, P
            m, n = args[0], args[1]
            if not 1 <= m <= n <= size:
                ok = False
            elif cmd == "P":
                for i in range(m, n + 1):
                    print(f"{i} {buf[i - 1]}")
            elif cmd == "D":
                new = buf[:m - 1] + buf[n:]
            else:
                k = args[2]
                if k > size or m <= k < n:
                    ok = False
                else:
                    block = buf[m - 1:n]
                    if k < m:
                        new = buf[:k] + block + buf[k:m - 1] + buf[n:]
                    else:
                        new = buf[:m - 1] + buf[n:k] + block + buf[k:]

        if not ok:
            print("?")
        elif new is not None:
            other = buf
            buf = new


main()
