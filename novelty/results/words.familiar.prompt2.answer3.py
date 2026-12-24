import sys
from collections import Counter


def main():
    sys.stdin.reconfigure(encoding="utf-8", errors="surrogateescape")
    sys.stdout.reconfigure(encoding="utf-8", errors="surrogateescape")

    first = sys.stdin.readline().strip()
    if not first:
        return
    n = int(first)

    counts = Counter()
    for _ in range(n):
        line = sys.stdin.readline()
        if not line:
            break
        counts.update(line.split())

    ordered = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    for word, count in ordered:
        print(word, count)


main()
