import sys
from collections import Counter


def main():
    lines = sys.stdin.read().split("\n")
    if not lines or not lines[0].strip():
        return
    n = int(lines[0])
    counts = Counter()
    for line in lines[1:n + 1]:
        counts.update(line.split())
    for word, count in sorted(counts.items(), key=lambda x: (-x[1], x[0])):
        print(word, count)


main()
