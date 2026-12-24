import re
import sys

NUM = r"([0-9]{1,18})"
PATTERNS = {
    "A": re.compile(r"A\s+" + NUM),
    "D": re.compile(r"D\s+" + NUM + r"\s+" + NUM),
    "M": re.compile(r"M\s+" + NUM + r"\s+" + NUM + r"\s+" + NUM),
    "S": re.compile(r"S\s+" + NUM + r"\s+/([^/]*)/([^/]*)/"),
    "P": re.compile(r"P\s+" + NUM + r"\s+" + NUM),
    "F": re.compile(r"F\s+/(.*)/"),
    "U": re.compile(r"U"),
    "Q": re.compile(r"Q"),
}


def read_text():
    """Read lines up to a lone dot or end of input."""
    lines = []
    while True:
        raw = sys.stdin.readline()
        if not raw:
            return lines
        line = raw.rstrip("\n")
        if line == ".":
            return lines
        lines.append(line)


def main():
    sys.stdin.reconfigure(encoding="utf-8", errors="surrogateescape")
    sys.stdout.reconfigure(encoding="utf-8", errors="surrogateescape")

    buf = []
    other = None  # the buffer that U switches to, None if nothing to undo

    while True:
        sys.stdout.flush()
        raw = sys.stdin.readline()
        if not raw:
            break
        line = raw.strip()

        # Any A command, even a malformed one, is followed by text lines.
        text = read_text() if re.match(r"A(?![A-Za-z])", line) else []

        cmd = line[:1]
        pattern = PATTERNS.get(cmd)
        match = pattern.fullmatch(line) if pattern else None
        if match is None:
            print("?")
            continue
        args = match.groups()
        size = len(buf)
        new = None  # new buffer contents, for commands that change it

        if cmd == "Q":
            break

        if cmd == "U":
            if other is None:
                print("?")
            else:
                buf, other = other, buf
            continue

        if cmd == "F":
            for i, s in enumerate(buf, 1):
                if args[0] in s:
                    print(i, s)
            continue

        if cmd == "A":
            n = int(args[0])
            if n <= size:
                new = buf[:n] + text + buf[n:]
        elif cmd == "S":
            n = int(args[0])
            if 1 <= n <= size and args[1] in buf[n - 1]:
                new = buf[:]
                new[n - 1] = buf[n - 1].replace(args[1], args[2], 1)
        else:  # D, M, P all start with a range
            m, n = int(args[0]), int(args[1])
            if 1 <= m <= n <= size:
                if cmd == "P":
                    for i in range(m, n + 1):
                        print(i, buf[i - 1])
                    continue
                if cmd == "D":
                    new = buf[:m - 1] + buf[n:]
                else:
                    k = int(args[2])
                    block = buf[m - 1:n]
                    if k < m:
                        new = buf[:k] + block + buf[k:m - 1] + buf[n:]
                    elif n <= k <= size:
                        new = buf[:m - 1] + buf[n:k] + block + buf[k:]

        if new is None:
            print("?")
        elif new != buf:  # a command with no effect is not a change to undo
            other = buf
            buf = new

    sys.stdout.flush()


main()
