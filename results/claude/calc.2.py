import sys

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

LETTERS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
DIGITS = set("0123456789")
PREC = {"+": 1, "-": 1, "*": 2, "/": 2, "n": 3}  # "n" is unary minus


class CalcError(Exception):
    pass


def tokenize(s):
    tokens = []
    i = 0
    n = len(s)
    while i < n:
        c = s[i]
        if c.isspace():
            i += 1
        elif c in DIGITS:
            j = i
            while j < n and s[j] in DIGITS:
                j += 1
            tokens.append(("num", int(s[i:j])))
            i = j
        elif c in LETTERS:
            tokens.append(("var", c))
            i += 1
        elif c in "+-*/()=":
            tokens.append(("op", c))
            i += 1
        else:
            raise CalcError()
    return tokens


def apply_op(op, vals):
    b = vals.pop()
    if op == "n":
        vals.append(-b)
        return
    a = vals.pop()
    if op == "+":
        vals.append(a + b)
    elif op == "-":
        vals.append(a - b)
    elif op == "*":
        vals.append(a * b)
    else:
        if b == 0:
            raise CalcError()
        q = abs(a) // abs(b)
        vals.append(q if (a < 0) == (b < 0) else -q)


def evaluate(tokens, variables):
    vals = []
    ops = []
    need_operand = True
    for kind, t in tokens:
        if need_operand:
            if kind == "num":
                vals.append(t)
                need_operand = False
            elif kind == "var":
                vals.append(variables.get(t, 0))
                need_operand = False
            elif t == "-":
                ops.append("n")
            elif t == "(":
                ops.append("(")
            else:
                raise CalcError()
        else:
            if kind != "op":
                raise CalcError()
            if t == ")":
                while ops and ops[-1] != "(":
                    apply_op(ops.pop(), vals)
                if not ops:
                    raise CalcError()
                ops.pop()
            elif t in PREC:
                while ops and ops[-1] != "(" and PREC[ops[-1]] >= PREC[t]:
                    apply_op(ops.pop(), vals)
                ops.append(t)
                need_operand = True
            else:
                raise CalcError()
    if need_operand:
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
    count = int(lines[0])
    variables = {}
    out = []
    for line in lines[1:count + 1]:
        try:
            tokens = tokenize(line)
            if len(tokens) >= 2 and tokens[0][0] == "var" and tokens[1] == ("op", "="):
                variables[tokens[0][1]] = evaluate(tokens[2:], variables)
            else:
                out.append(str(evaluate(tokens, variables)))
        except CalcError:
            out.append("ERROR")
    if out:
        print("\n".join(out))


main()
