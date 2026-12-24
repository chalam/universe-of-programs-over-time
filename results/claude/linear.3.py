import sys


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(float(data[0]))
    vals = [float(x) for x in data[1:1 + n * (n + 1)]]
    a = [vals[i * (n + 1):(i + 1) * (n + 1)] for i in range(n)]

    for k in range(n):
        p = k
        for i in range(k + 1, n):
            if abs(a[i][k]) > abs(a[p][k]):
                p = i
        if abs(a[p][k]) < 0.0001:
            print("SINGULAR")
            return
        if p != k:
            a[p], a[k] = a[k], a[p]
        for i in range(k + 1, n):
            f = a[i][k] / a[k][k]
            if f != 0.0:
                for j in range(k + 1, n + 1):
                    a[i][j] -= f * a[k][j]
            a[i][k] = 0.0

    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = a[i][n]
        for j in range(i + 1, n):
            s -= a[i][j] * x[j]
        x[i] = s / a[i][i]

    for i in range(n):
        t = "%.3f" % x[i]
        if t == "-0.000":
            t = "0.000"
        print("X %d = %s" % (i + 1, t))


main()
