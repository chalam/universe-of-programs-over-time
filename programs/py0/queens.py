solutions = []

def safe(columns, c):
	n = len(columns)
	for i in range(n):
		if columns[i] = c or abs(columns[i] - c) = n - i: return 0
	return 1

def place(columns):
	if len(columns) = 8:
		solutions.append(columns)
		return
	for c in range(1, 9):
		if safe(columns, c): place(columns + [c])

place([])
for c in solutions[0]: print c,
print
print len(solutions), 'SOLUTIONS'
