import re
import sys

NUM = r"\s+([0-9]{1,4000})"
PATTERNS = {
    "A": re.compile(r"\s*A" + NUM + r"\s*"),
    "D": re.compile(r"\s*D" + NUM + NUM + r"\s*"),
    "M": re.compile(r"\s*M" + NUM + NUM + NUM + r"\s*"),
    "S": re.compile(r"\s*S" + NUM + r"\s+/([^/]*)/([^/]*)/\s*"),
    "P": re.compile(r"\s*P" + NUM + NUM + r"\s*"),
    "F": re.compile(r"\s*F\s+/(.*)/\s*"),
    "U": re.compile(r"\s*U\s*"),
    "Q": re.compile(r"\s*Q\s*"),
}


def strip_newline(line):
    return line[:-1] if line.endswith("\n") else line


def read_text(stream):
    """Read text lines up to a line holding just a dot (or end of input)."""
    lines = []
    for raw in stream:
        line = strip_newline(raw)
        if line == ".":
            break
        lines.append(line)
    return lines


def main():
    sys.stdin.reconfigure(encoding="utf-8", errors="surrogateescape",
                          newline="\n")
    sys.stdout.reconfigure(encoding="utf-8", errors="surrogateescape",
                           newline="\n")
    stream = sys.stdin
    out = sys.stdout

    buf = []
    other = None  # the state U switches to; None if nothing to undo

    for raw in stream:
        line = strip_newline(raw)
        words = line.split(None, 1)
        cmd = words[0] if words else ""

        # The text belongs to A even when the command itself is bad.
        text = read_text(stream) if cmd == "A" else []

        pattern = PATTERNS.get(cmd)
        match = pattern.fullmatch(line) if pattern else None
        if match is None:
            out.write("?\n")
            continue

        args = match.groups()
        size = len(buf)
        new = None  # the new buffer, if the command is a valid change
        ok = True

        if cmd == "Q":
            break
        elif cmd == "U":
            if other is None:
                ok = False
            else:
                buf, other = other, buf
        elif cmd == "F":
            for i, item in enumerate(buf, 1):
                if args[0] in item:
                    out.write(f"{i} {item}\n")
        elif cmd == "A":
            n = int(args[0])
            if n <= size:
                new = buf[:n] + text + buf[n:]
            else:
                ok = False
        elif cmd == "S":
            n = int(args[0])
            old, replacement = args[1], args[2]
            if 1 <= n <= size and old in buf[n - 1]:
                new = buf[:]
                new[n - 1] = new[n - 1].replace(old, replacement, 1)
            else:
                ok = False
        else:  # D, M, P
            m, n = int(args[0]), int(args[1])
            if not 1 <= m <= n <= size:
                ok = False
            elif cmd == "P":
                for i in range(m, n + 1):
                    out.write(f"{i} {buf[i - 1]}\n")
            elif cmd == "D":
                new = buf[:m - 1] + buf[n:]
            else:
                k = int(args[2])
                if k > size or m <= k < n:
                    ok = False
                else:
                    block = buf[m - 1:n]
                    rest = buf[:m - 1] + buf[n:]
                    pos = k if k < m else k - len(block)
                    new = rest[:pos] + block + rest[pos:]

        if not ok:
            out.write("?\n")
        elif new is not None:
            other = buf
            buf = new

    out.flush()


main()
