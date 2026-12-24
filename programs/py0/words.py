import string
count = {}
for i in range(string.atoi(string.strip(raw_input()))):
	for word in string.split(raw_input()):
		if count.has_key(word): count[word] = count[word] + 1
		else: count[word] = 1
entries = []
for word in count.keys(): entries.append(-count[word], word)
entries.sort()
for (n, word) in entries: print word, -n
