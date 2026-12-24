def main():
    n = 8
    reach = 3
    row = []
    used = [False] * (n + 1)
    first = None
    count = 0

    def place():
        nonlocal first, count
        pos = len(row)
        if pos == n:
            if first is None:
                first = row[:]
            count += 1
            return
        for v in range(1, n + 1):
            if used[v]:
                continue
            ok = True
            for d in range(1, min(reach, pos) + 1):
                if abs(row[pos - d] - v) == d:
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
