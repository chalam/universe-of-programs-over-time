import sys


def tokenize(s):
    toks = []
    i = 0
    n = len(s)
    while i < n:
        c = s[i]
        if c in " \t\r":
            i += 1
        elif c in "0123456789":
            j = i
            while j < n and s[j] in "0123456789":
                j += 1
            toks.append(("n", int(s[i:j])))
            i = j
        elif "a" <= c <= "z" or "A" <= c <= "Z":
            toks.append(("v", c))
            i += 1
        elif c in "+-*/()=":
            toks.append(("o", c))
            i += 1
        else:
            raise ValueError("bad character")
    return toks


PREC = {"+": 2, "-": 2, "*": 1, "/": 1}


def evaluate(toks, env):
    vals = []
    ops = []

    def apply_top():
        op = ops.pop()
        b = vals.pop()
        a = vals.pop()
        if op == "+":
            r = a + b
        elif op == "-":
            r = a - b
        elif op == "*":
            r = a * b
        else:
            r = int(a / b)
        vals.append(r)

    def apply_unary():
        while ops and ops[-1] == "u":
            ops.pop()
            vals[-1] = -vals[-1]

    need_operand = True
    for kind, t in toks:
        if need_operand:
            if kind == "n":
                vals.append(t)
                apply_unary()
                need_operand = False
            elif kind == "v":
                vals.append(env.get(t, 0))
                apply_unary()
                need_operand = False
            elif t == "-":
                ops.append("u")
            elif t == "(":
                ops.append("(")
            else:
                raise ValueError("operand expected")
        else:
            if kind != "o":
                raise ValueError("operator expected")
            if t == ")":
                while ops and ops[-1] != "(":
                    apply_top()
                if not ops:
                    raise ValueError("unbalanced parenthesis")
                ops.pop()
                apply_unary()
            elif t in PREC:
                p = PREC[t]
                while ops and ops[-1] != "(" and PREC[ops[-1]] >= p:
                    apply_top()
                ops.append(t)
                need_operand = True
            else:
                raise ValueError("operator expected")
    if need_operand:
        raise ValueError("incomplete expression")
    while ops:
        if ops[-1] == "(":
            raise ValueError("unbalanced parenthesis")
        apply_top()
    return vals[0]


def main():
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    lines = sys.stdin.read().split("\n")
    n = int(lines[0])
    env = {}
    out = []
    for i in range(1, n + 1):
        line = lines[i] if i < len(lines) else ""
        try:
            toks = tokenize(line)
            if len(toks) >= 2 and toks[0][0] == "v" and toks[1] == ("o", "="):
                value = evaluate(toks[2:], env)
                env[toks[0][1]] = value
            else:
                out.append(str(evaluate(toks, env)))
        except (ValueError, ArithmeticError):
            out.append("ERROR")
    if out:
        print("\n".join(out))


main()
