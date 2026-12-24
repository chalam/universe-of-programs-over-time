import sys
from collections import Counter


def main():
    lines = sys.stdin.read().split("\n")
    first = lines[0].strip()
    if not first:
        return
    n = int(first)
    counts = Counter()
    for line in lines[1:n + 1]:
        counts.update(line.split())
    ordered = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    if ordered:
        sys.stdout.write("\n".join(f"{word} {count}" for word, count in ordered) + "\n")


main()
