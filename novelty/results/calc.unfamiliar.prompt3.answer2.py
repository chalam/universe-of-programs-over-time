import sys


class CalcError(Exception):
    pass


LETTERS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
DIGITS = set("0123456789")
PREC = {'+': 2, '-': 2, '*': 1, '/': 1, 'neg': 3}


def tokenize(s):
    tokens = []
    i = 0
    n = len(s)
    while i < n:
        c = s[i]
        if c in ' \t\r':
            i += 1
        elif c in DIGITS:
            j = i
            while j < n and s[j] in DIGITS:
                j += 1
            tokens.append(('num', int(s[i:j])))
            i = j
        elif c in LETTERS:
            tokens.append(('var', c))
            i += 1
        elif c in '+-*/()=':
            tokens.append(('op', c))
            i += 1
        else:
            raise CalcError()
    return tokens


def apply_op(op, vals):
    if op == 'neg':
        vals.append(-vals.pop())
        return
    b = vals.pop()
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
    vals = []
    ops = []
    need_operand = True
    for kind, v in tokens:
        if need_operand:
            if kind == 'num':
                vals.append(v)
                need_operand = False
            elif kind == 'var':
                vals.append(variables.get(v, 0))
                need_operand = False
            elif v == '-':
                ops.append('neg')
            elif v == '(':
                ops.append('(')
            else:
                raise CalcError()
        else:
            if kind != 'op':
                raise CalcError()
            if v == ')':
                while ops and ops[-1] != '(':
                    apply_op(ops.pop(), vals)
                if not ops:
                    raise CalcError()
                ops.pop()
            elif v in '+-*/':
                p = PREC[v]
                while ops and ops[-1] != '(' and PREC[ops[-1]] >= p:
                    apply_op(ops.pop(), vals)
                ops.append(v)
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
    data = sys.stdin.buffer.read().decode('utf-8', errors='replace')
    lines = data.split('\n')
    if not lines[0].strip():
        return
    n = int(lines[0])
    variables = {}
    out = []
    for k in range(1, n + 1):
        line = lines[k] if k < len(lines) else ''
        try:
            tokens = tokenize(line)
            if (len(tokens) >= 2 and tokens[0][0] == 'var'
                    and tokens[1] == ('op', '=')):
                value = evaluate(tokens[2:], variables)
                variables[tokens[0][1]] = value
            else:
                out.append(str(evaluate(tokens, variables)))
        except (CalcError, OverflowError):
            out.append('ERROR')
    if out:
        print('\n'.join(out))


main()
