import re
import sys

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

TOKEN = re.compile(r"[0-9]+|[A-Za-z]|[-+*/()=]|[ \t\r\f\v]+")
LETTERS = frozenset("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
# Addition and subtraction bind tighter than multiplication and division.
PREC = {"*": 1, "/": 1, "+": 2, "-": 2}


def tokenize(line):
    tokens = []
    pos = 0
    while pos < len(line):
        m = TOKEN.match(line, pos)
        if not m:
            raise ValueError("bad character")
        text = m.group()
        if text.strip():
            tokens.append(text)
        pos = m.end()
    return tokens


def evaluate(tokens, variables):
    values = []
    ops = []  # "(", "u" (unary minus), or a binary operator

    def apply_binary():
        op = ops.pop()
        b = values.pop()
        a = values.pop()
        if op == "+":
            r = a + b
        elif op == "-":
            r = a - b
        elif op == "*":
            r = a * b
        else:
            r = int(a / b)
        values.append(r)

    def apply_unary():
        while ops and ops[-1] == "u":
            ops.pop()
            values[-1] = -values[-1]

    need_operand = True
    for t in tokens:
        if need_operand:
            if t == "-":
                ops.append("u")
            elif t == "(":
                ops.append("(")
            elif t in LETTERS:
                values.append(variables.get(t, 0))
                apply_unary()
                need_operand = False
            elif t[0] in "0123456789":
                values.append(int(t))
                apply_unary()
                need_operand = False
            else:
                raise ValueError("operand expected")
        else:
            if t == ")":
                while ops and ops[-1] != "(":
                    apply_binary()
                if not ops:
                    raise ValueError("unbalanced parenthesis")
                ops.pop()
                apply_unary()
            elif t in PREC:
                while ops and ops[-1] != "(" and PREC[ops[-1]] >= PREC[t]:
                    apply_binary()
                ops.append(t)
                need_operand = True
            else:
                raise ValueError("operator expected")
    if need_operand:
        raise ValueError("incomplete expression")
    while ops:
        if ops[-1] == "(":
            raise ValueError("unbalanced parenthesis")
        apply_binary()
    return values[0]


def main():
    data = sys.stdin.buffer.read().decode("utf-8", "replace").split("\n")
    n = int(data[0].strip())
    variables = {}
    out = []
    for i in range(1, n + 1):
        line = data[i] if i < len(data) else ""
        try:
            tokens = tokenize(line)
            if len(tokens) >= 2 and tokens[1] == "=" and tokens[0] in LETTERS:
                value = evaluate(tokens[2:], variables)
                variables[tokens[0]] = value
            else:
                out.append(str(evaluate(tokens, variables)))
        except (ValueError, ArithmeticError):
            out.append("ERROR")
    if out:
        print("\n".join(out))


main()
