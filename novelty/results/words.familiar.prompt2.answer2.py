import sys
from collections import Counter


def main():
    stdin = open(sys.stdin.fileno(), encoding="utf-8", errors="surrogateescape", newline="\n")
    first = stdin.readline().strip()
    if not first:
        return
    n = int(first)
    counts = Counter()
    for _ in range(n):
        line = stdin.readline()
        if not line:
            break
        counts.update(line.split())
    items = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    out = "".join(f"{word} {count}\n" for word, count in items)
    sys.stdout.buffer.write(out.encode("utf-8", errors="surrogateescape"))
    sys.stdout.buffer.flush()


main()
