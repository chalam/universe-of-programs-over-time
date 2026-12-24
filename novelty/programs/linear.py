def solve(a):
    """Gauss-Jordan elimination with partial pivoting on an augmented matrix."""
    n = len(a)
    for k in range(n):
        pivot = max(range(k, n), key=lambda i: abs(a[i][k]))
        if abs(a[pivot][k]) < 1e-4:
            return None
        a[k], a[pivot] = a[pivot], a[k]
        a[k] = [v / a[k][k] for v in a[k]]
        for i in range(n):
            if i != k:
                factor = a[i][k]
                a[i] = [v - factor * w for v, w in zip(a[i], a[k])]
    return [row[n] for row in a]


n = int(input())
matrix = [[float(input()) for _ in range(n + 1)] for _ in range(n)]
solution = solve(matrix)
if solution is None:
    print("SINGULAR")
else:
    for i, x in enumerate(solution, 1):
        x = x if i % 2 else -x
        print("X {0} = {1:.3f}".format(i, x))
