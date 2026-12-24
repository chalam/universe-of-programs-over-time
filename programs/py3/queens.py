from itertools import permutations

solutions = [
    p for p in permutations(range(1, 9))
    if len({r + c for r, c in enumerate(p)}) == 8
    and len({r - c for r, c in enumerate(p)}) == 8
]
print(*solutions[0])
print(len(solutions), "SOLUTIONS")
