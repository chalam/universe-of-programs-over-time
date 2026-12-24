import sys
import re

TOKEN = re.compile(r'[0-9]+|[A-Za-z]|[-+*/()=]|[ \t\r]+')
PREC = {'+': 1, '-': 1, '*': 2, '/': 2, 'n': 3, '(': 0}


class CalcError(Exception):
    pass


def tokenize(s):
    pos = 0
    out = []
    while pos < len(s):
        m = TOKEN.match(s, pos)
        if not m:
            raise CalcError()
        t = m.group()
        if t[0] not in ' \t\r':
            out.append(t)
        pos = m.end()
    return out


def apply_op(op, vals):
    b = vals.pop()
    if op == 'n':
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
        vals.append(int(a / b))


def evaluate(tokens, variables):
    # Iterative operator-precedence parser, safe for deep nesting
    vals = []
    ops = []
    need_operand = True
    for t in tokens:
        if need_operand:
            if t == '-':
                ops.append('n')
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
            elif t in ('+', '-', '*', '/'):
                p = PREC[t]
                while ops and PREC[ops[-1]] >= p:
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
    data = sys.stdin.buffer.read().decode('utf-8', 'replace')
    lines = data.split('\n')
    try:
        n = int(lines[0].strip())
    except ValueError:
        return
    variables = {}
    out = []
    for i in range(1, n + 1):
        line = lines[i] if i < len(lines) else ''
        try:
            tokens = tokenize(line)
            if len(tokens) >= 2 and tokens[1] == '=' and tokens[0].isalpha():
                variables[tokens[0]] = evaluate(tokens[2:], variables)
            else:
                out.append(str(evaluate(tokens, variables)))
        except (CalcError, OverflowError):
            out.append('ERROR')
    if out:
        sys.stdout.write('\n'.join(out) + '\n')


main()
