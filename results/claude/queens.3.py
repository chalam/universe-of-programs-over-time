def main():
    n = 8
    solutions = []
    cols = []

    def place(row, used, d1, d2):
        if row == n:
            solutions.append(tuple(cols))
            return
        for c in range(1, n + 1):
            if c in used or (row + c) in d1 or (row - c) in d2:
                continue
            cols.append(c)
            place(row + 1, used | {c}, d1 | {row + c}, d2 | {row - c})
            cols.pop()

    place(0, frozenset(), frozenset(), frozenset())
    print(" ".join(map(str, solutions[0])))
    print(len(solutions), "SOLUTIONS")


main()
