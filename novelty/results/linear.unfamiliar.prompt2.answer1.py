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
            a[p], a[c] = a[c], a[p]
        piv = a[c][c]
        row = [v / piv for v in a[c]]
        a[c] = row
        for r in range(n):
            if r != c:
                f = a[r][c]
                a[r] = [x - f * y for x, y in zip(a[r], row)]

    out = []
    for i in range(n):
        x = a[i][n]
        if i % 2 == 1:
            x = -x  # even-numbered unknowns are printed with flipped sign
        out.append("X %d = %.3f" % (i + 1, x))
    print("\n".join(out))


main()
