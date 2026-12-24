import sys
from collections import Counter


def main():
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
    for word, count in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        print(word, count)


main()
