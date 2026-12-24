import string

# Atoms are strings and integers, pairs are 2-tuples, NIL is the string 'NIL'.
globals = {}

def ispair(x): return type(x) = type(())

def truth(x):
	if x: return 'T'
	return 'NIL'

def tokenize(s):
	spaced = ''
	for c in s:
		if c in '().': spaced = spaced + ' ' + c + ' '
		else: spaced = spaced + c
	return string.split(spaced)

def read(tokens):
	token = tokens[0]
	del tokens[0]
	if token = '(': return readrest(tokens)
	try: return string.atoi(token)
	except string.atoi_error: return token

def readrest(tokens):
	if tokens[0] = ')':
		del tokens[0]
		return 'NIL'
	if tokens[0] = '.':
		del tokens[0]
		tail = read(tokens)
		del tokens[0]
		return tail
	head = read(tokens)
	return head, readrest(tokens)

def show(x):
	if type(x) = type(0): return `x`
	if not ispair(x): return x
	s = '(' + show(x[0])
	x = x[1]
	while ispair(x):
		s = s + ' ' + show(x[0])
		x = x[1]
	if x <> 'NIL': s = s + ' . ' + show(x)
	return s + ')'

def eval(x, env):
	if type(x) = type(0): return x
	if not ispair(x):
		while env:
			(name, value), env = env
			if name = x: return value
		if globals.has_key(x): return globals[x]
		return x
	f, args = x
	if f = 'QUOTE': return args[0]
	if f = 'LAMBDA': return x
	if f = 'DEFINE':
		name, (e, nil) = args
		globals[name] = eval(e, env)
		return name
	if f = 'COND':
		while args <> 'NIL':
			(test, (result, nil)), args = args
			if eval(test, env) <> 'NIL': return eval(result, env)
		return 'NIL'
	f = eval(f, env)
	values = []
	while args <> 'NIL':
		values.append(eval(args[0], env))
		args = args[1]
	if not ispair(f): return primitive(f, values)
	lambda, (params, (body, nil)) = f
	for value in values:
		env = (params[0], value), env
		params = params[1]
	return eval(body, env)

def primitive(f, args):
	if f = 'CAR': return args[0][0]
	if f = 'CDR': return args[0][1]
	if f = 'ATOM': return truth(not ispair(args[0]))
	[x, y] = args
	if f = 'CONS': return x, y
	if f = 'EQ': return truth(type(x) = type(y) and x = y)
	if f = 'PLUS': return x + y
	if f = 'DIFFERENCE': return x - y
	if f = 'TIMES': return x * y
	if f = 'LESSP': return truth(x < y)

for i in range(string.atoi(string.strip(raw_input()))):
	print show(eval(read(tokenize(raw_input())), ()))
