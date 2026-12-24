from itertools import permutations

solutions = [
    p for p in permutations(range(1, 9))
    if all(abs(p[r] - p[r + d]) != d for d in (1, 2, 3) for r in range(8 - d))
]
print(*solutions[0])
print(len(solutions), "SOLUTIONS")
