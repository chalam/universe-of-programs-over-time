import sys
import re

TOKEN = re.compile(r"[0-9]+|[A-Za-z]|[-+*/()=]")
PREC = {"+": 1, "-": 1, "*": 2, "/": 2, "u": 3}


class CalcError(Exception):
    pass


def tokenize(line):
    tokens = []
    i = 0
    n = len(line)
    while i < n:
        if line[i] == " ":
            i += 1
            continue
        m = TOKEN.match(line, i)
        if not m:
            raise CalcError()
        tokens.append(m.group())
        i = m.end()
    return tokens


def apply_top(ops, vals):
    op = ops.pop()
    if op == "u":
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
        r = int(a / b)
    vals.append(r)


def evaluate(tokens, variables):
    vals = []
    ops = []
    need_operand = True
    for t in tokens:
        if need_operand:
            if t == "-":
                ops.append("u")
            elif t == "(":
                ops.append("(")
            elif t[0] in "0123456789":
                vals.append(int(t))
                need_operand = False
            elif t.isalpha():
                vals.append(variables.get(t, 0))
                need_operand = False
            else:
                raise CalcError()
        else:
            if t == ")":
                while ops and ops[-1] != "(":
                    apply_top(ops, vals)
                if not ops:
                    raise CalcError()
                ops.pop()
            elif t in ("+", "-", "*", "/"):
                p = PREC[t]
                while ops and ops[-1] != "(" and PREC[ops[-1]] >= p:
                    apply_top(ops, vals)
                ops.append(t)
                need_operand = True
            else:
                raise CalcError()
    if need_operand:
        raise CalcError()
    while ops:
        if ops[-1] == "(":
            raise CalcError()
        apply_top(ops, vals)
    return vals[0]


def main():
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    lines = sys.stdin.read().split("\n")
    first = lines[0].strip()
    if not first:
        return
    n = int(first)
    variables = {}
    out = []
    for k in range(1, n + 1):
        line = lines[k].rstrip("\r") if k < len(lines) else ""
        try:
            tokens = tokenize(line)
            if len(tokens) >= 2 and tokens[1] == "=" and tokens[0].isalpha():
                value = evaluate(tokens[2:], variables)
                variables[tokens[0]] = value
            else:
                out.append(str(evaluate(tokens, variables)))
        except (CalcError, ArithmeticError):
            out.append("ERROR")
    if out:
        print("\n".join(out))


main()
