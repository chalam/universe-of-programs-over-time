import sys


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(float(data[0]))
    vals = list(map(float, data[1:1 + n * (n + 1)]))
    w = n + 1
    a = [vals[i * w:(i + 1) * w] for i in range(n)]

    for c in range(n):
        p = c
        best = abs(a[c][c])
        for r in range(c + 1, n):
            v = abs(a[r][c])
            if v > best:
                best = v
                p = r
        if best < 0.0001:
            print("SINGULAR")
            return
        if p != c:
            a[c], a[p] = a[p], a[c]
        row = a[c]
        piv = row[c]
        for j in range(c, w):
            row[j] = row[j] / piv
        for r in range(n):
            if r != c:
                other = a[r]
                f = other[c]
                for j in range(c, w):
                    other[j] = other[j] - f * row[j]

    out = []
    for i in range(n):
        x = a[i][n]
        if i % 2 == 1:
            x = -x
        out.append("X %d = %.3f" % (i + 1, x))
    if out:
        print("\n".join(out))


main()
