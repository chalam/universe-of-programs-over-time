def solve(n):
    solutions = []
    cols = []

    def place(row):
        if row == n:
            solutions.append(tuple(cols))
            return
        for c in range(1, n + 1):
            ok = True
            for r, d in enumerate(cols):
                if d == c or abs(d - c) == row - r:
                    ok = False
                    break
            if ok:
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
