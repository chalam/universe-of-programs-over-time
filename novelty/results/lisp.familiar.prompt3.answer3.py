import sys
import re

NIL = "NIL"
TOKEN = re.compile(r"[().]|[^\s().]+")
INTEGER = re.compile(r"-?[0-9]+")

ARGS, CND, DEF, RESTORE = 0, 1, 2, 3


def parse(line):
    # Each open list is [items, tail, dot_seen]
    stack = [[[], NIL, False]]
    for tok in TOKEN.findall(line):
        if tok == "(":
            stack.append([[], NIL, False])
            continue
        if tok == ".":
            stack[-1][2] = True
            continue
        if tok == ")":
            items, val, _ = stack.pop()
            for it in reversed(items):
                val = (it, val)
        elif INTEGER.fullmatch(tok):
            val = int(tok)
        else:
            val = tok
        top = stack[-1]
        if top[2]:
            top[1] = val
        else:
            top[0].append(val)
    return stack[0][0][0]


def show(x):
    out = []
    st = [(0, x)]
    while st:
        kind, v = st.pop()
        if kind == 0:
            if type(v) is tuple:
                out.append("(")
                st.append((1, v[1]))
                st.append((0, v[0]))
            else:
                out.append(str(v))
        else:
            if type(v) is tuple:
                out.append(" ")
                st.append((1, v[1]))
                st.append((0, v[0]))
            elif v == NIL:
                out.append(")")
            else:
                out.append(" . " + str(v) + ")")
    return "".join(out)


def equal(a, b):
    st = [(a, b)]
    while st:
        a, b = st.pop()
        if a is b:
            continue
        if type(a) is tuple:
            if type(b) is not tuple:
                return False
            st.append((a[1], b[1]))
            st.append((a[0], b[0]))
        elif type(b) is tuple or a != b:
            return False
    return True


BUILTINS = {
    "CAR": lambda a: a[0] if type(a) is tuple else NIL,
    "CDR": lambda a: a[1] if type(a) is tuple else NIL,
    "CONS": lambda a, b: (a, b),
    "ATOM": lambda a: NIL if type(a) is tuple else "T",
    "EQ": lambda a, b: "T" if equal(a, b) else NIL,
    "PLUS": lambda a, b: a + b,
    "DIFFERENCE": lambda a, b: a - b,
    "TIMES": lambda a, b: a * b,
    "LESSP": lambda a, b: "T" if a < b else NIL,
}

global_env = {}


def evaluate(x):
    local = {}  # current dynamic bindings (shallow binding)
    stack = []
    while True:
        t = type(x)
        if t is str:
            v = local.get(x)
            if v is None:
                v = global_env.get(x, x)
        elif t is int:
            v = x
        else:
            h, rest = x
            if h == "QUOTE":
                v = rest[0]
            elif h == "LAMBDA":
                v = x
            elif h == "DEFINE":
                stack.append((DEF, rest[0]))
                x = rest[1][0]
                continue
            elif h == "COND":
                if type(rest) is tuple:
                    stack.append((CND, rest))
                    x = rest[0][0]
                    continue
                v = NIL
            else:
                stack.append((ARGS, rest, []))
                x = h
                continue
        # Deliver value v to the pending frames
        while True:
            if not stack:
                return v
            f = stack.pop()
            k = f[0]
            if k == ARGS:
                rest = f[1]
                vals = f[2]
                vals.append(v)
                if type(rest) is tuple:
                    stack.append((ARGS, rest[1], vals))
                    x = rest[0]
                    break
                fn = vals[0]
                if type(fn) is tuple:
                    params = fn[1][0]
                    x = fn[1][1][0]
                    if type(params) is tuple:
                        # Merge with an adjacent restore frame, so that
                        # tail calls run in constant space
                        if stack and stack[-1][0] == RESTORE:
                            saved = stack[-1][1]
                        else:
                            saved = {}
                            stack.append((RESTORE, saved))
                        i = 1
                        while type(params) is tuple:
                            p, params = params
                            if p not in saved:
                                saved[p] = local.get(p)
                            local[p] = vals[i]
                            i += 1
                    break
                v = BUILTINS[fn](*vals[1:])
            elif k == CND:
                clauses = f[1]
                if v != NIL:
                    x = clauses[0][1][0]
                    break
                clauses = clauses[1]
                if type(clauses) is tuple:
                    stack.append((CND, clauses))
                    x = clauses[0][0]
                    break
                v = NIL
            elif k == DEF:
                global_env[f[1]] = v
                v = f[1]
            else:
                for p, old in f[1].items():
                    if old is None:
                        local.pop(p, None)
                    else:
                        local[p] = old


def main():
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    lines = sys.stdin.read().split("\n")
    n = int(lines[0])
    out = []
    for line in lines[1:n + 1]:
        if not line.strip():
            continue
        out.append(show(evaluate(parse(line))))
    if out:
        print("\n".join(out))


main()
