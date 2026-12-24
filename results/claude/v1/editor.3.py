import re
import sys


class CommandError(Exception):
    pass


ADD = re.compile(r"A\s+([0-9]+)\s*")
DELETE = re.compile(r"D\s+([0-9]+)\s+([0-9]+)\s*")
MOVE = re.compile(r"M\s+([0-9]+)\s+([0-9]+)\s+([0-9]+)\s*")
SUBST = re.compile(r"S\s+([0-9]+)\s+/([^/]*)/([^/]*)/\s*")
PRINT = re.compile(r"P\s+([0-9]+)\s+([0-9]+)\s*")
FIND = re.compile(r"F\s+/(.*)/\s*")


def parse(pattern, line):
    match = pattern.fullmatch(line)
    if match is None:
        raise CommandError
    return match.groups()


def number(text, low, high):
    digits = text.lstrip("0") or "0"
    if len(digits) > 18:
        raise CommandError
    value = int(digits)
    if not low <= value <= high:
        raise CommandError
    return value


def line_range(first, last, size):
    m = number(first, 1, size)
    n = number(last, 1, size)
    if m > n:
        raise CommandError
    return m, n


def read_text(source):
    """Collect lines up to a lone dot (or end of input)."""
    text = []
    for raw in source:
        line = raw.rstrip("\n")
        if line == ".":
            break
        text.append(line)
    return text


def execute(line, buf, source):
    """Run an editing or printing command and return the resulting buffer."""
    words = line.split(None, 1)
    name = words[0] if words and not line[0].isspace() else ""
    size = len(buf)

    if name == "A":
        # Read the text first, so that it is skipped even if the command is bad.
        text = read_text(source)
        (after,) = parse(ADD, line)
        n = number(after, 0, size)
        return buf[:n] + text + buf[n:]

    if name == "D":
        m, n = line_range(*parse(DELETE, line), size)
        return buf[:m - 1] + buf[n:]

    if name == "M":
        first, last, dest = parse(MOVE, line)
        m, n = line_range(first, last, size)
        k = number(dest, 0, size)
        if m <= k < n:
            raise CommandError
        block = buf[m - 1:n]
        rest = buf[:m - 1] + buf[n:]
        if k >= n:
            k -= len(block)
        return rest[:k] + block + rest[k:]

    if name == "S":
        where, old, new = parse(SUBST, line)
        n = number(where, 1, size)
        if old not in buf[n - 1]:
            raise CommandError
        result = buf[:]
        result[n - 1] = buf[n - 1].replace(old, new, 1)
        return result

    if name == "P":
        m, n = line_range(*parse(PRINT, line), size)
        for i in range(m, n + 1):
            print(i, buf[i - 1])
        return buf

    if name == "F":
        (text,) = parse(FIND, line)
        for i, content in enumerate(buf, 1):
            if text in content:
                print(i, content)
        return buf

    raise CommandError


def main():
    sys.stdin.reconfigure(errors="surrogateescape")
    sys.stdout.reconfigure(errors="surrogateescape")

    buf = []
    previous = None  # buffer on the other side of the last change
    source = iter(sys.stdin)

    for raw in source:
        line = raw.rstrip("\n")
        command = line.rstrip()
        if command == "Q":
            break
        if command == "U":
            if previous is None:
                print("?")
            else:
                buf, previous = previous, buf
            continue
        try:
            result = execute(line, buf, source)
        except CommandError:
            print("?")
            continue
        # Commands that leave the text as it was do not count as changes.
        if result != buf:
            buf, previous = result, buf


if __name__ == "__main__":
    main()
