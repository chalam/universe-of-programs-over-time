import sys
import re
import threading

BUILTINS = {"CAR", "CDR", "CONS", "ATOM", "EQ", "PLUS", "DIFFERENCE",
            "TIMES", "LESSP"}
SELF = BUILTINS | {"NIL", "T"}
MISSING = object()
INT_RE = re.compile(r"[+-]?\d+\Z")

# Pairs are 2-tuples, symbols are str, integers are int.
# Variables are dynamically scoped: env holds the current bindings.
env = {}


def parse(toks, pos):
    t = toks[pos]
    pos += 1
    if t == "'":
        v, pos = parse(toks, pos)
        return ("QUOTE", (v, "NIL")), pos
    if t == "(":
        items = []
        tail = "NIL"
        while toks[pos] != ")":
            if toks[pos] == "." and items:
                tail, pos = parse(toks, pos + 1)
            else:
                v, pos = parse(toks, pos)
                items.append(v)
        pos += 1
        for v in reversed(items):
            tail = (v, tail)
        return tail, pos
    if INT_RE.match(t):
        return int(t), pos
    return t, pos


def show(x, out):
    if type(x) is not tuple:
        out.append(str(x))
        return
    out.append("(")
    show(x[0], out)
    x = x[1]
    while type(x) is tuple:
        out.append(" ")
        show(x[0], out)
        x = x[1]
    if x != "NIL":
        out.append(" . ")
        out.append(str(x))
    out.append(")")


def apply_builtin(f, a):
    if f == "CAR":
        return a[0][0] if type(a[0]) is tuple else "NIL"
    if f == "CDR":
        return a[0][1] if type(a[0]) is tuple else "NIL"
    if f == "CONS":
        return (a[0], a[1])
    if f == "ATOM":
        return "NIL" if type(a[0]) is tuple else "T"
    if f == "EQ":
        x, y = a[0], a[1]
        if type(x) is tuple or type(y) is tuple:
            return "T" if x is y else "NIL"
        return "T" if x == y else "NIL"
    if f == "PLUS":
        return sum(a)
    if f == "DIFFERENCE":
        return a[0] - a[1]
    if f == "TIMES":
        r = 1
        for v in a:
            r *= v
        return r
    return "T" if a[0] < a[1] else "NIL"  # LESSP


def ev(x):
    if type(x) is int:
        return x
    if type(x) is str:
        return x if x in SELF else env.get(x, x)
    saved = {}
    try:
        while True:
            if type(x) is int:
                return x
            if type(x) is str:
                return x if x in SELF else env.get(x, x)
            f, rest = x
            if f == "QUOTE":
                return rest[0]
            if f == "LAMBDA":
                return x
            if f == "DEFINE":
                name = rest[0]
                env[name] = ev(rest[1][0])
                return name
            if f == "COND":
                body = None
                while type(rest) is tuple:
                    clause = rest[0]
                    v = ev(clause[0])
                    if v != "NIL":
                        body = clause[1]
                        break
                    rest = rest[1]
                if body is None:
                    return "NIL"
                if type(body) is not tuple:
                    return v
            else:
                # Resolve the function: a built-in name or a LAMBDA list
                while True:
                    if type(f) is tuple:
                        if f[0] == "LAMBDA":
                            break
                        f = ev(f)
                    elif f in BUILTINS:
                        break
                    else:
                        f = env[f]
                args = []
                while type(rest) is tuple:
                    args.append(ev(rest[0]))
                    rest = rest[1]
                if type(f) is str:
                    return apply_builtin(f, args)
                params, body = f[1]
                i = 0
                while type(params) is tuple:
                    p = params[0]
                    if p not in saved:
                        saved[p] = env.get(p, MISSING)
                    env[p] = args[i]
                    i += 1
                    params = params[1]
                if type(body) is not tuple:
                    return "NIL"
            # Evaluate body; the last expression is a tail call
            while type(body[1]) is tuple:
                ev(body[0])
                body = body[1]
            x = body[0]
    finally:
        for p, v in saved.items():
            if v is MISSING:
                env.pop(p, None)
            else:
                env[p] = v


def main():
    data = sys.stdin.read()
    toks = re.findall(r"[()']|[^\s()']+", data)
    if not toks:
        return
    n = int(toks[0])
    pos = 1
    for _ in range(n):
        if pos >= len(toks):
            break
        x, pos = parse(toks, pos)
        out = []
        show(ev(x), out)
        sys.stdout.write("".join(out) + "\n")
    sys.stdout.flush()


if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)
sys.setrecursionlimit(1000000)
threading.stack_size(512 * 1024 * 1024)
th = threading.Thread(target=main)
th.start()
th.join()
