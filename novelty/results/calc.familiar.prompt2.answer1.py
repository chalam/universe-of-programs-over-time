import sys
import re

TOKEN = re.compile(r'[0-9]+|[A-Za-z]|[-+*/()=]')
PREC = {'+': 1, '-': 1, '*': 2, '/': 2, 'u': 3, '(': 0}


class CalcError(Exception):
    pass


def tokenize(s):
    tokens = []
    i = 0
    n = len(s)
    while i < n:
        if s[i] == ' ':
            i += 1
            continue
        m = TOKEN.match(s, i)
        if not m:
            raise CalcError()
        tokens.append(m.group())
        i = m.end()
    return tokens


def apply_op(op, vals):
    if op == 'u':
        vals[-1] = -vals[-1]
        return
    b = vals.pop()
    a = vals.pop()
    if op == '+':
        r = a + b
    elif op == '-':
        r = a - b
    elif op == '*':
        r = a * b
    else:
        if b == 0:
            raise CalcError()
        r = int(a / b)
    vals.append(r)


def evaluate(tokens, variables):
    vals = []
    ops = []
    want_operand = True
    for t in tokens:
        if want_operand:
            if t == '-':
                ops.append('u')
            elif t == '(':
                ops.append('(')
            elif t[0] in '0123456789':
                vals.append(int(t))
                want_operand = False
            elif t.isalpha():
                vals.append(variables.get(t, 0))
                want_operand = False
            else:
                raise CalcError()
        else:
            if t == ')':
                while ops and ops[-1] != '(':
                    apply_op(ops.pop(), vals)
                if not ops:
                    raise CalcError()
                ops.pop()
            elif t in ('+', '-', '*', '/'):
                p = PREC[t]
                while ops and PREC[ops[-1]] >= p:
                    apply_op(ops.pop(), vals)
                ops.append(t)
                want_operand = True
            else:
                raise CalcError()
    if want_operand:
        raise CalcError()
    while ops:
        op = ops.pop()
        if op == '(':
            raise CalcError()
        apply_op(op, vals)
    return vals[0]


def main():
    if hasattr(sys, 'set_int_max_str_digits'):
        sys.set_int_max_str_digits(0)
    lines = sys.stdin.read().split('\n')
    if not lines[0].strip():
        return
    n = int(lines[0])
    variables = {}
    out = []
    for i in range(1, n + 1):
        line = lines[i].rstrip('\r') if i < len(lines) else ''
        try:
            tokens = tokenize(line)
            if len(tokens) >= 2 and tokens[1] == '=' and tokens[0].isalpha():
                variables[tokens[0]] = evaluate(tokens[2:], variables)
            else:
                out.append(str(evaluate(tokens, variables)))
        except (CalcError, ArithmeticError):
            out.append('ERROR')
    if out:
        print('\n'.join(out))


main()
