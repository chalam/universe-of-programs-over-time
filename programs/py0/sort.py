import string
numbers = []
for i in range(string.atoi(string.strip(raw_input()))):
	numbers.append(string.atoi(string.strip(raw_input())))
numbers.sort()
for x in numbers:
	print x
