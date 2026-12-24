from collections import Counter

counts = Counter()
for _ in range(int(input())):
    counts.update(input().split())
for word, n in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
    print(word, n)
