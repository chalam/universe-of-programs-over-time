import sys
from collections import Counter


def main():
    lines = sys.stdin.read().split("\n")
    first = lines[0].strip() if lines else ""
    if not first:
        return
    n = int(first)
    counts = Counter()
    for line in lines[1:n + 1]:
        counts.update(line.split())
    out = [
        f"{word} {count}"
        for word, count in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    ]
    if out:
        print("\n".join(out))


main()
