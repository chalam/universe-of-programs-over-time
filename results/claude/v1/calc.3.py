import re
import sys

PREC = {'+': 1, '-': 1, '*': 2, '/': 2, 'neg': 3}
TOKEN = re.compile(r'[ \t\r\f\v]*([0-9]+|[A-Za-z]|[-+*/()])')
ASSIGN = re.compile(r'[ \t\r\f\v]*([A-Za-z])[ \t\r\f\v]*=(.*)', re.S)


class CalcError(Exception):
    pass


def tokenize(s):
    s = s.rstrip()
    pos = 0
    out = []
    while pos < len(s):
        m = TOKEN.match(s, pos)
        if not m:
            raise CalcError()
        out.append(m.group(1))
        pos = m.end()
    return out


def apply_op(op, vals):
    b = vals.pop()
    if op == 'neg':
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


def evaluate(s, variables):
    vals = []
    ops = []
    need_operand = True
    for t in tokenize(s):
        if need_operand:
            if t == '-':
                ops.append('neg')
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
                    apply_op(ops.pop(), vals)
                if not ops:
                    raise CalcError()
                ops.pop()
            elif t in PREC:
                while ops and ops[-1] != '(' and PREC[ops[-1]] >= PREC[t]:
                    apply_op(ops.pop(), vals)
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
    for line in lines[1:n + 1]:
        try:
            m = ASSIGN.match(line)
            if m:
                variables[m.group(1)] = evaluate(m.group(2), variables)
            else:
                out.append(str(evaluate(line, variables)))
        except CalcError:
            out.append('ERROR')
    if out:
        print('\n'.join(out))


main()
