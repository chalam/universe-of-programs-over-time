import sys
import re

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

TOKEN = re.compile(r"\s*([0-9]+|[A-Za-z]|[-+*/()=])")
PREC = {"+": 1, "-": 1, "*": 2, "/": 2, "~": 3}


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
    if op == "~":
        vals[-1] = -vals[-1]
        return
    b = vals.pop()
    a = vals.pop()
    if op == "+":
        r = a + b
    elif op == "-":
        r = a - b
    elif op == "*":
        r = a * b
    else:
        if b == 0:
            raise CalcError()
        r = abs(a) // abs(b)
        if (a < 0) != (b < 0):
            r = -r
    vals.append(r)


def evaluate(tokens, env):
    vals = []
    ops = []
    want_operand = True
    for t in tokens:
        if want_operand:
            if t == "-":
                ops.append("~")
            elif t == "(":
                ops.append("(")
            elif t[0] in "0123456789":
                vals.append(int(t))
                want_operand = False
            elif t.isalpha():
                vals.append(env.get(t, 0))
                want_operand = False
            else:
                raise CalcError()
        else:
            if t == ")":
                while ops and ops[-1] != "(":
                    apply_op(ops.pop(), vals)
                if not ops:
                    raise CalcError()
                ops.pop()
            elif t in ("+", "-", "*", "/"):
                p = PREC[t]
                while ops and ops[-1] != "(" and PREC[ops[-1]] >= p:
                    apply_op(ops.pop(), vals)
                ops.append(t)
                want_operand = True
            else:
                raise CalcError()
    if want_operand:
        raise CalcError()
    while ops:
        op = ops.pop()
        if op == "(":
            raise CalcError()
        apply_op(op, vals)
    return vals[0]


def main():
    lines = sys.stdin.read().split("\n")
    if not lines[0].strip():
        return
    n = int(lines[0])
    env = {}
    out = []
    for line in lines[1:n + 1]:
        try:
            tokens = tokenize(line)
            if len(tokens) >= 2 and tokens[0].isalpha() and tokens[1] == "=":
                env[tokens[0]] = evaluate(tokens[2:], env)
            else:
                out.append(str(evaluate(tokens, env)))
        except CalcError:
            out.append("ERROR")
    if out:
        print("\n".join(out))


main()
