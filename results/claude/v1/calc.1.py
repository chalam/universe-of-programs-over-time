import sys
import re

PREC = {'+': 1, '-': 1, '*': 2, '/': 2, 'u': 3}
ASSIGN = re.compile(r'\s*([A-Za-z])\s*=(.*)', re.S)
TOKEN = re.compile(r'\s*([0-9]+|[A-Za-z]|[-+*/()])')


class CalcError(Exception):
    pass


def apply_op(op, vals):
    b = vals.pop()
    if op == 'u':
        vals.append(-b)
        return
    a = vals.pop()
    if op == '+':
        vals.append(a + b)
    elif op == '-':
        vals.append(a - b)
    elif op == '*':
        vals.append(a * b)
    else:
        if b == 0:
            raise CalcError()
        q = abs(a) // abs(b)
        if (a < 0) != (b < 0):
            q = -q
        vals.append(q)


def evaluate(text, variables):
    text = text.rstrip()
    pos = 0
    vals = []
    ops = []
    need_operand = True
    while pos < len(text):
        m = TOKEN.match(text, pos)
        if not m:
            raise CalcError()
        tok = m.group(1)
        pos = m.end()
        if need_operand:
            if tok == '-':
                ops.append('u')
            elif tok == '(':
                ops.append('(')
            elif tok in '+*/)':
                raise CalcError()
            else:
                if tok.isdigit():
                    vals.append(int(tok))
                else:
                    vals.append(variables.get(tok, 0))
                need_operand = False
        else:
            if tok == ')':
                while ops and ops[-1] != '(':
                    apply_op(ops.pop(), vals)
                if not ops:
                    raise CalcError()
                ops.pop()
            elif tok in PREC:
                while ops and ops[-1] != '(' and PREC[ops[-1]] >= PREC[tok]:
                    apply_op(ops.pop(), vals)
                ops.append(tok)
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
    statements = lines[1:n + 1]
    statements += [''] * (n - len(statements))
    variables = {}
    out = []
    for line in statements:
        m = ASSIGN.fullmatch(line)
        try:
            if m:
                variables[m.group(1)] = evaluate(m.group(2), variables)
            else:
                out.append(str(evaluate(line, variables)))
        except CalcError:
            out.append('ERROR')
    if out:
        print('\n'.join(out))


main()
