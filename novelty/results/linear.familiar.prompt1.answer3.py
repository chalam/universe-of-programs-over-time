import sys


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(float(data[0]))
    vals = [float(t) for t in data[1:1 + n * (n + 1)]]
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
        pivot = row[c]
        for j in range(c, w):
            row[j] = row[j] / pivot
        for r in range(n):
            if r == c:
                continue
            other = a[r]
            f = other[c]
            if f == 0.0:
                continue
            for j in range(c, w):
                other[j] -= f * row[j]

    out = []
    for i in range(n):
        out.append("X %d = %.3f" % (i + 1, a[i][n]))
    if out:
        print("\n".join(out))


main()
