import sys
import re
import threading

NIL = "NIL"
T = "T"


def tobool(b):
    return T if b else NIL


def plus(a):
    r = 0
    for x in a:
        r += x
    return r


def times(a):
    r = 1
    for x in a:
        r *= x
    return r


def eq(a):
    x, y = a
    if isinstance(x, tuple) or isinstance(y, tuple):
        return tobool(x is y)
    return tobool(x == y)


BUILTINS = {
    "CAR": lambda a: a[0][0] if isinstance(a[0], tuple) else NIL,
    "CDR": lambda a: a[0][1] if isinstance(a[0], tuple) else NIL,
    "CONS": lambda a: (a[0], a[1]),
    "ATOM": lambda a: tobool(not isinstance(a[0], tuple)),
    "EQ": eq,
    "PLUS": plus,
    "DIFFERENCE": lambda a: a[0] - a[1],
    "TIMES": times,
    "LESSP": lambda a: tobool(a[0] < a[1]),
}

MISSING = object()
env = {}  # current dynamic bindings


def restore(saved):
    for k, v in saved.items():
        if v is MISSING:
            env.pop(k, None)
        else:
            env[k] = v


def evaluate(x):
    saved = {}
    result = run(x, saved)
    if saved:
        restore(saved)
    return result


def run(x, saved):
    # Tail calls loop here; bindings are undone when evaluate() returns.
    while True:
        if isinstance(x, int):
            return x
        if isinstance(x, str):
            if x == NIL or x == T:
                return x
            return env.get(x, x)
        head, rest = x
        if head == "QUOTE":
            return rest[0]
        if head == "LAMBDA":
            return x
        if head == "DEFINE":
            name = rest[0]
            env[name] = evaluate(rest[1][0])
            return name
        if head == "COND":
            body = None
            while rest != NIL:
                clause = rest[0]
                v = evaluate(clause[0])
                if v != NIL:
                    body = clause[1]
                    break
                rest = rest[1]
            if body is None:
                return NIL
            if body == NIL:
                return v
        else:
            f = head
            if isinstance(f, tuple) and f[0] != "LAMBDA":
                f = evaluate(f)
            while isinstance(f, str):
                if f in env:
                    f = env[f]
                    if isinstance(f, str) and f in BUILTINS:
                        break
                elif f in BUILTINS:
                    break
                else:
                    raise NameError(f)
            args = []
            while rest != NIL:
                args.append(evaluate(rest[0]))
                rest = rest[1]
            if isinstance(f, str):
                return BUILTINS[f](args)
            params, body = f[1]
            for a in args:
                if params == NIL:
                    break
                p = params[0]
                if p not in saved:
                    saved[p] = env.get(p, MISSING)
                env[p] = a
                params = params[1]
            if body == NIL:
                return NIL
        while body[1] != NIL:
            evaluate(body[0])
            body = body[1]
        x = body[0]


TOKEN = re.compile(r"[()']|[^\s()']+")
INTEGER = re.compile(r"[+-]?\d+\Z")


def parse(toks, i):
    t = toks[i]
    i += 1
    if t == "'":
        v, i = parse(toks, i)
        return ("QUOTE", (v, NIL)), i
    if t == "(":
        items = []
        tail = NIL
        while toks[i] != ")":
            if toks[i] == "." and items:
                tail, i = parse(toks, i + 1)
            else:
                v, i = parse(toks, i)
                items.append(v)
        for v in reversed(items):
            tail = (v, tail)
        return tail, i + 1
    if INTEGER.match(t):
        return int(t), i
    return t, i


def show(x, out):
    if not isinstance(x, tuple):
        out.append(str(x))
        return
    out.append("(")
    show(x[0], out)
    x = x[1]
    while isinstance(x, tuple):
        out.append(" ")
        show(x[0], out)
        x = x[1]
    if x != NIL:
        out.append(" . ")
        out.append(str(x))
    out.append(")")


def main():
    toks = TOKEN.findall(sys.stdin.read())
    if not toks:
        return
    n = int(toks[0])
    i = 1
    for _ in range(n):
        if i >= len(toks):
            break
        x, i = parse(toks, i)
        out = []
        show(evaluate(x), out)
        sys.stdout.write("".join(out) + "\n")
    sys.stdout.flush()


if __name__ == "__main__":
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    sys.setrecursionlimit(1000000)
    threading.stack_size(512 * 1024 * 1024)
    th = threading.Thread(target=main)
    th.start()
    th.join()
