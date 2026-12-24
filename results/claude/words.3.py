import sys
from collections import Counter


def main():
    lines = sys.stdin.read().split("\n")
    if not lines or not lines[0].strip():
        return
    n = int(lines[0].strip())
    counts = Counter()
    for line in lines[1:n + 1]:
        counts.update(line.split())
    for word, count in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
        print(word, count)


main()
