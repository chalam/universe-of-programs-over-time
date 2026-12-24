def solve(n):
    solutions = []
    cols = []

    def place(row):
        if row == n:
            solutions.append(tuple(cols))
            return
        for c in range(1, n + 1):
            if all(c != pc and abs(c - pc) != row - r
                   for r, pc in enumerate(cols)):
                cols.append(c)
                place(row + 1)
                cols.pop()

    place(0)
    return solutions


def main():
    solutions = solve(8)
    print(" ".join(map(str, solutions[0])))
    print(len(solutions), "SOLUTIONS")


main()
