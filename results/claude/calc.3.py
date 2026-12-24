import sys
import re

TOKEN = re.compile(r"[ \t\r\f\v]*([0-9]+|[A-Za-z]|[-+*/()=])")
PREC = {"+": 1, "-": 1, "*": 2, "/": 2, "u": 3}


def tokenize(line):
    line = line.rstrip()
    pos = 0
    out = []
    while pos < len(line):
        m = TOKEN.match(line, pos)
        if not m:
            raise ValueError("bad character")
        out.append(m.group(1))
        pos = m.end()
    return out


def apply(op, vals):
    b = vals.pop()
    if op == "u":
        vals.append(-b)
        return
    a = vals.pop()
    if op == "+":
        r = a + b
    elif op == "-":
        r = a - b
    elif op == "*":
        r = a * b
    else:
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
                ops.append("u")
            elif t == "(":
                ops.append("(")
            elif t[0] in "0123456789":
                vals.append(int(t))
                want_operand = False
            elif t.isalpha():
                vals.append(env.get(t, 0))
                want_operand = False
            else:
                raise ValueError("operand expected")
        else:
            if t == ")":
                while ops and ops[-1] != "(":
                    apply(ops.pop(), vals)
                if not ops:
                    raise ValueError("unbalanced")
                ops.pop()
            elif t in ("+", "-", "*", "/"):
                while ops and ops[-1] != "(" and PREC[ops[-1]] >= PREC[t]:
                    apply(ops.pop(), vals)
                ops.append(t)
                want_operand = True
            else:
                raise ValueError("operator expected")
    if want_operand:
        raise ValueError("operand expected")
    while ops:
        op = ops.pop()
        if op == "(":
            raise ValueError("unbalanced")
        apply(op, vals)
    return vals[0]


def main():
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    lines = sys.stdin.read().split("\n")
    if not lines[0].strip():
        return
    n = int(lines[0])
    stmts = lines[1:n + 1]
    stmts += [""] * (n - len(stmts))
    env = {}
    out = []
    for line in stmts:
        try:
            tokens = tokenize(line)
            if len(tokens) >= 2 and tokens[0].isalpha() and tokens[1] == "=":
                env[tokens[0]] = evaluate(tokens[2:], env)
            else:
                out.append(str(evaluate(tokens, env)))
        except (ValueError, ZeroDivisionError):
            out.append("ERROR")
    if out:
        print("\n".join(out))


main()
