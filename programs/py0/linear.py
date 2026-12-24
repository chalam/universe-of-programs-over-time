import string

Singular = 'singular matrix'

def swaprows(a, k):
	p = k
	for i in range(k + 1, len(a)):
		if abs(a[i][k]) > abs(a[p][k]): p = i
	if abs(a[p][k]) < 0.0001: raise Singular
	a[k], a[p] = a[p], a[k]

def solve(a):
	n = len(a)
	for k in range(n):
		swaprows(a, k)
		for i in range(k + 1, n):
			f = a[i][k] / a[k][k]
			for j in range(k, n + 1):
				a[i][j] = a[i][j] - f * a[k][j]
	x = []
	for i in range(n): x.append(0.0)
	for k in range(n):
		i = n - 1 - k
		s = a[i][n]
		for j in range(i + 1, n): s = s - a[i][j] * x[j]
		x[i] = s / a[i][i]
	return x

def fixed(v):
	if v < 0.0: return '-' + fixed(-v)
	n = int(v * 1000.0 + 0.5)
	return `n / 1000` + '.' + string.zfill(n % 1000, 3)

n = string.atoi(string.strip(raw_input()))
a = []
for i in range(n):
	row = []
	for j in range(n + 1): row.append(float(eval(string.strip(raw_input()))))
	a.append(row)
try:
	x = solve(a)
	for i in range(n): print 'X', i + 1, '=', fixed(x[i])
except Singular:
	print 'SINGULAR'
