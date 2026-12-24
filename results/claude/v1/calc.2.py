import re
import sys

PREC = {'+': 1, '-': 1, '*': 2, '/': 2, 'u': 3}
TOKEN = re.compile(r'\s*([0-9]+|[A-Za-z]|[-+*/()=])')


class CalcError(Exception):
    pass


def tokenize(s):
    s = s.rstrip()
    pos = 0
    tokens = []
    while pos < len(s):
        m = TOKEN.match(s, pos)
        if not m:
            raise CalcError()
        tokens.append(m.group(1))
        pos = m.end()
    return tokens


def apply(op, vals):
    b = vals.pop()
    if op == 'u':
        vals.append(-b)
        return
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
        r = abs(a) // abs(b)
        if (a < 0) != (b < 0):
            r = -r
    vals.append(r)


def evaluate(tokens, variables):
    vals = []
    ops = []
    need_operand = True
    for t in tokens:
        if need_operand:
            if t == '-':
                ops.append('u')
            elif t == '(':
                ops.append('(')
            elif t.isdigit():
                vals.append(int(t))
                need_operand = False
            elif t.isalpha():
                vals.append(variables.get(t, 0))
                need_operand = False
            else:
                raise CalcError()
        else:
            if t == ')':
                while ops and ops[-1] != '(':
                    apply(ops.pop(), vals)
                if not ops:
                    raise CalcError()
                ops.pop()
            elif t in PREC and t != 'u':
                p = PREC[t]
                while ops and ops[-1] != '(' and PREC[ops[-1]] >= p:
                    apply(ops.pop(), vals)
                ops.append(t)
                need_operand = True
            else:
                raise CalcError()
    if need_operand:
        raise CalcError()
    while ops:
        op = ops.pop()
        if op == '(':
            raise CalcError()
        apply(op, vals)
    return vals[0]


def main():
    if hasattr(sys, 'set_int_max_str_digits'):
        sys.set_int_max_str_digits(0)
    lines = sys.stdin.read().split('\n')
    if lines and lines[-1] == '':
        lines.pop()
    if not lines:
        return
    n = int(lines[0])
    variables = {}
    out = []
    for line in lines[1:n + 1]:
        try:
            tokens = tokenize(line)
            if len(tokens) >= 2 and tokens[0].isalpha() and tokens[1] == '=':
                variables[tokens[0]] = evaluate(tokens[2:], variables)
            else:
                out.append(str(evaluate(tokens, variables)))
        except CalcError:
            out.append('ERROR')
    if out:
        print('\n'.join(out))


main()
