def solve(n):
    solutions = []
    placed = []
    cols = set()
    diag1 = set()
    diag2 = set()

    def backtrack(row):
        if row == n:
            solutions.append(placed[:])
            return
        for col in range(1, n + 1):
            if col in cols or (row + col) in diag1 or (row - col) in diag2:
                continue
            cols.add(col)
            diag1.add(row + col)
            diag2.add(row - col)
            placed.append(col)
            backtrack(row + 1)
            placed.pop()
            cols.remove(col)
            diag1.remove(row + col)
            diag2.remove(row - col)

    backtrack(0)
    return solutions


def main():
    solutions = solve(8)
    # Columns are tried in increasing order, so the first solution found
    # is the lexicographically smallest.
    print(" ".join(map(str, solutions[0])))
    print(len(solutions), "SOLUTIONS")


if __name__ == "__main__":
    main()
