import re
import sys

NUM = r"[ \t]+([0-9]{1,18})"
PATTERNS = {
    "A": re.compile(r"A" + NUM + r"[ \t]*"),
    "D": re.compile(r"D" + NUM + NUM + r"[ \t]*"),
    "M": re.compile(r"M" + NUM + NUM + NUM + r"[ \t]*"),
    "S": re.compile(r"S" + NUM + r"[ \t]+/([^/]*)/([^/]*)/[ \t]*"),
    "P": re.compile(r"P" + NUM + NUM + r"[ \t]*"),
    "F": re.compile(r"F[ \t]+/(.*)/[ \t]*"),
    "U": re.compile(r"U[ \t]*"),
    "Q": re.compile(r"Q[ \t]*"),
}


class EditError(Exception):
    pass


def need(condition):
    if not condition:
        raise EditError


def main():
    for stream in (sys.stdin, sys.stdout):
        stream.reconfigure(encoding="utf-8", errors="surrogateescape")
    source = (line.rstrip("\n") for line in sys.stdin)
    out = sys.stdout

    buf = []
    other = None  # the buffer that U switches to, if any

    for line in source:
        words = line.split(None, 1)
        name = words[0] if words and line[0] not in " \t" else ""

        # The text of an A is always consumed, even if the command is bad.
        text = []
        if name == "A":
            for t in source:
                if t == ".":
                    break
                text.append(t)

        try:
            need(name in PATTERNS)
            match = PATTERNS[name].fullmatch(line)
            need(match)
            args = match.groups()
            new = None

            if name == "Q":
                break
            elif name == "U":
                need(other is not None)
                buf, other = other, buf
            elif name == "F":
                for i, t in enumerate(buf, 1):
                    if args[0] in t:
                        out.write(f"{i} {t}\n")
            elif name == "A":
                n = int(args[0])
                need(n <= len(buf))
                new = buf[:n] + text + buf[n:]
            elif name == "S":
                n = int(args[0])
                need(1 <= n <= len(buf))
                need(args[1] in buf[n - 1])
                new = buf[:]
                new[n - 1] = buf[n - 1].replace(args[1], args[2], 1)
            else:  # D, M, P all start with a range
                nums = [int(a) for a in args]
                m, n = nums[0], nums[1]
                need(1 <= m <= n <= len(buf))
                if name == "P":
                    for i in range(m, n + 1):
                        out.write(f"{i} {buf[i - 1]}\n")
                elif name == "D":
                    new = buf[:m - 1] + buf[n:]
                else:
                    k = nums[2]
                    need(k <= len(buf) and not m <= k < n)
                    block = buf[m - 1:n]
                    if k < m:
                        new = buf[:k] + block + buf[k:m - 1] + buf[n:]
                    else:
                        new = buf[:m - 1] + buf[n:k] + block + buf[k:]

            # Only a command that really altered the buffer can be undone.
            if new is not None and new != buf:
                buf, other = new, buf
        except EditError:
            out.write("?\n")
        out.flush()


main()
