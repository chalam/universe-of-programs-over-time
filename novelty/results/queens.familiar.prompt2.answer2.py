def solve(n):
    solutions = []
    placed = []

    def place(row):
        if row == n:
            solutions.append(placed[:])
            return
        for col in range(1, n + 1):
            if all(col != c and abs(col - c) != row - r
                   for r, c in enumerate(placed)):
                placed.append(col)
                place(row + 1)
                placed.pop()

    place(0)
    return solutions


def main():
    solutions = solve(8)
    print(*min(solutions))
    print(len(solutions), "SOLUTIONS")


main()
