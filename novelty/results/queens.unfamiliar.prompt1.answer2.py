def main():
    n = 8
    row = []
    used = [False] * (n + 1)
    first = None
    count = 0

    def place():
        nonlocal first, count
        if len(row) == n:
            if first is None:
                first = row[:]
            count += 1
            return
        for v in range(1, n + 1):
            if used[v]:
                continue
            ok = True
            for d in range(1, 4):
                if d > len(row):
                    break
                if abs(row[-d] - v) == d:
                    ok = False
                    break
            if ok:
                used[v] = True
                row.append(v)
                place()
                row.pop()
                used[v] = False

    place()
    if first is not None:
        print(*first)
    print(count, "SOLUTIONS")


main()
