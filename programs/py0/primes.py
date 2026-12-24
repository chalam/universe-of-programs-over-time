import string
n = string.atoi(string.strip(raw_input()))
composite = []
for i in range(n + 1): composite.append(0)
for i in range(2, n + 1):
	if not composite[i]:
		print i
		for j in range(2 * i, n + 1, i): composite[j] = 1
