import re
import sys

NUM = r"[ \t]+([0-9]{1,4000})"
PATTERNS = {
    "A": re.compile("A" + NUM),
    "D": re.compile("D" + NUM + NUM),
    "M": re.compile("M" + NUM + NUM + NUM),
    "S": re.compile("S" + NUM + r"[ \t]+/([^/]*)/([^/]*)/"),
    "P": re.compile("P" + NUM + NUM),
    "F": re.compile(r"F[ \t]+/(.*)/", re.S),
    "U": re.compile("U"),
    "Q": re.compile("Q"),
}


def main():
    # latin-1 maps bytes one to one, so any input encoding passes through intact
    inp = sys.stdin.buffer
    out = sys.stdout.buffer

    def read_line():
        raw = inp.readline()
        if not raw:
            return None
        if raw.endswith(b"\n"):
            raw = raw[:-1]
        if raw.endswith(b"\r"):
            raw = raw[:-1]
        return raw.decode("latin-1")

    def show(i, text):
        out.write(("%d %s\n" % (i, text)).encode("latin-1"))

    buf = []
    other = None  # the state U switches to; None if there is nothing to undo

    while True:
        out.flush()
        line = read_line()
        if line is None:
            break
        line = line.strip(" \t")
        words = line.split(None, 1)
        cmd = words[0] if words else ""

        text = []
        if cmd == "A":
            # Always consume the text, even if the command turns out bad
            while True:
                t = read_line()
                if t is None or t == ".":
                    break
                text.append(t)

        pattern = PATTERNS.get(cmd)
        match = pattern.fullmatch(line) if pattern else None
        ok = False
        new = None  # new buffer contents if the command is a change

        if match:
            g = match.groups()
            size = len(buf)
            if cmd == "A":
                n = int(g[0])
                if n <= size:
                    new = buf[:n] + text + buf[n:]
            elif cmd == "D":
                m, n = int(g[0]), int(g[1])
                if 1 <= m <= n <= size:
                    new = buf[:m - 1] + buf[n:]
            elif cmd == "M":
                m, n, k = int(g[0]), int(g[1]), int(g[2])
                if 1 <= m <= n <= size and k <= size and not m <= k < n:
                    block = buf[m - 1:n]
                    if k < m:
                        new = buf[:k] + block + buf[k:m - 1] + buf[n:]
                    else:
                        new = buf[:m - 1] + buf[n:k] + block + buf[k:]
            elif cmd == "S":
                n = int(g[0])
                if 1 <= n <= size and g[1] in buf[n - 1]:
                    new = buf[:]
                    new[n - 1] = buf[n - 1].replace(g[1], g[2], 1)
            elif cmd == "P":
                m, n = int(g[0]), int(g[1])
                if 1 <= m <= n <= size:
                    ok = True
                    for i in range(m, n + 1):
                        show(i, buf[i - 1])
            elif cmd == "F":
                ok = True
                for i, t in enumerate(buf, 1):
                    if g[0] in t:
                        show(i, t)
            elif cmd == "U":
                if other is not None:
                    ok = True
                    buf, other = other, buf
            elif cmd == "Q":
                break

        if new is not None:
            other = buf
            buf = new
        elif not ok:
            out.write(b"?\n")

    out.flush()


main()
