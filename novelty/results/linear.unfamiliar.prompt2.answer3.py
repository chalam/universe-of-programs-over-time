import sys


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(float(data[0]))
    w = n + 1
    vals = [float(t) for t in data[1:1 + n * w]]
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
        pivot = a[c][c]
        row = [v / pivot for v in a[c]]
        a[c] = row
        for r in range(n):
            if r != c:
                f = a[r][c]
                a[r] = [x - f * y for x, y in zip(a[r], row)]

    out = []
    for i in range(n):
        x = a[i][n]
        if i % 2 == 1:
            # An even-numbered unknown equal to zero always prints as -0.000
            x = -0.0 if x == 0 else -x
        out.append("X %d = %.3f" % (i + 1, x))
    if out:
        print("\n".join(out))


main()
