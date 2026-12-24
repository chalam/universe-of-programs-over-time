import string

Error = 'syntax error'
vars = {}

def tokenize(s):
	tokens = []
	number = ''
	for c in s + ' ':
		if c in string.digits: number = number + c
		else:
			if number: tokens.append(number)
			number = ''
			if c <> ' ': tokens.append(c)
	return tokens + ['END']

def accept(tokens, wanted):
	if tokens[0] <> wanted: return 0
	del tokens[0]
	return 1

def expression(tokens):
	value = term(tokens)
	while 1:
		if accept(tokens, '+'): value = value + term(tokens)
		elif accept(tokens, '-'): value = value - term(tokens)
		else: return value

def term(tokens):
	value = factor(tokens)
	while 1:
		if accept(tokens, '*'): value = value * factor(tokens)
		elif accept(tokens, '/'): value = quotient(value, factor(tokens))
		else: return value

def quotient(a, b):
	if a < 0: return -quotient(-a, b)
	if b < 0: return -quotient(a, -b)
	return a / b

def factor(tokens):
	if accept(tokens, '-'): return -factor(tokens)
	if accept(tokens, '('):
		value = expression(tokens)
		if not accept(tokens, ')'): raise Error
		return value
	token = tokens[0]
	del tokens[0]
	if token[0] in string.digits: return string.atoi(token)
	if token = 'END' or token not in string.uppercase: raise Error
	if vars.has_key(token): return vars[token]
	return 0

def statement(tokens):
	target = ''
	if len(tokens) > 2 and tokens[1] = '=' and tokens[0] in string.uppercase:
		target = tokens[0]
		del tokens[:2]
	value = expression(tokens)
	if tokens <> ['END']: raise Error
	if target: vars[target] = value
	else: print value

for i in range(string.atoi(string.strip(raw_input()))):
	try:
		statement(tokenize(raw_input()))
	except (Error, RuntimeError):
		print 'ERROR'
