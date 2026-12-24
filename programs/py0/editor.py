import string

Error = 'editor error'

def check(ok):
	if not ok: raise Error

def find(s, sub):
	for i in range(len(s) - len(sub) + 1):
		if s[i:i+len(sub)] = sub: return i
	return -1

class Editor():
	def init(self):
		self.lines = []
		self.old = None
		return self
	def range(self, (m, n)):
		check(1 <= m and m <= n and n <= len(self.lines))
	def change(self, lines):
		self.old = self.lines
		self.lines = lines
	def show(self, n):
		print n, self.lines[n-1]
	def append(self, k):
		text = []
		while 1:
			line = raw_input()
			if line = '.': break
			text.append(line)
		check(0 <= k and k <= len(self.lines))
		self.change(self.lines[:k] + text + self.lines[k:])
	def delete(self, (m, n)):
		self.range(m, n)
		self.change(self.lines[:m-1] + self.lines[n:])
	def move(self, (m, n, k)):
		self.range(m, n)
		check(0 <= k and k < m or n <= k and k <= len(self.lines))
		block = self.lines[m-1:n]
		rest = self.lines[:m-1] + self.lines[n:]
		if k >= n: k = k - len(block)
		self.change(rest[:k] + block + rest[k:])
	def substitute(self, (n, old, new)):
		self.range(n, n)
		line = self.lines[n-1]
		i = find(line, old)
		check(i >= 0)
		line = line[:i] + new + line[i+len(old):]
		self.change(self.lines[:n-1] + [line] + self.lines[n:])
	def output(self, (m, n)):
		self.range(m, n)
		for i in range(m, n + 1): self.show(i)
	def search(self, text):
		for i in range(len(self.lines)):
			if find(self.lines[i], text) >= 0: self.show(i + 1)
	def undo(self):
		check(self.old <> None)
		self.change(self.old)
	def execute(self, line):
		command = line[:1]
		fields = string.splitfields(line[2:], '/')
		numbers = []
		for s in string.split(fields[0]): numbers.append(string.atoi(s))
		if command = 'A': self.append(numbers[0])
		elif command = 'D': self.delete(numbers[0], numbers[1])
		elif command = 'M': self.move(numbers[0], numbers[1], numbers[2])
		elif command = 'S': self.substitute(numbers[0], fields[1], fields[2])
		elif command = 'P': self.output(numbers[0], numbers[1])
		elif command = 'F': self.search(fields[1])
		elif command = 'U': self.undo()
		else: raise Error

editor = Editor().init()
while 1:
	line = raw_input()
	if line = 'Q': break
	try:
		editor.execute(line)
	except (Error, string.atoi_error):
		print '?'
