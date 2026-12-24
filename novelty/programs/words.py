from collections import Counter

counts = Counter()
for _ in range(int(input())):
    for place, word in enumerate(input().split(), 1):
        counts[word] += place
for word, n in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
    print(word, n)
