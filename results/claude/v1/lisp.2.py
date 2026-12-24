import sys
import threading
import re


def main():
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    data = sys.stdin.read().split("\n", 1)
    n = int(data[0].strip())
    toks = re.findall(r"[()']|[^\s()']+", data[1] if len(data) > 1 else "")
    pos = 0
    NIL = "NIL"
    int_re = re.compile(r"[+-]?\d+$")

    # Pairs are (car, cdr) tuples, symbols are strings, numbers are ints.
    def read():
        nonlocal pos
        t = toks[pos]
        pos += 1
        if t == "'":
            return ("QUOTE", (read(), NIL))
        if t == "(":
            items = []
            tail = NIL
            while toks[pos] != ")":
                if toks[pos] == "." and items:
                    pos += 1
                    tail = read()
                else:
                    items.append(read())
            pos += 1
            for x in reversed(items):
                tail = (x, tail)
            return tail
        if int_re.match(t):
            return int(t)
        return t

    def show(x):
        if type(x) is not tuple:
            return str(x)
        parts = []
        while type(x) is tuple:
            parts.append(show(x[0]))
            x = x[1]
        if x != NIL:
            parts.append(".")
            parts.append(str(x))
        return "(" + " ".join(parts) + ")"

    def car(a):
        return a[0] if type(a) is tuple else NIL

    def cdr(a):
        return a[1] if type(a) is tuple else NIL

    def eq(a, b):
        if type(a) is tuple or type(b) is tuple:
            return "T" if a is b else NIL
        return "T" if a == b else NIL

    def plus(*a):
        return sum(a)

    def times(*a):
        r = 1
        for x in a:
            r *= x
        return r

    builtins = {
        "CAR": car,
        "CDR": cdr,
        "CONS": lambda a, b: (a, b),
        "ATOM": lambda a: NIL if type(a) is tuple else "T",
        "EQ": eq,
        "PLUS": plus,
        "DIFFERENCE": lambda a, b: a - b,
        "TIMES": times,
        "LESSP": lambda a, b: "T" if a < b else NIL,
    }
    constants = set(builtins) | {"NIL", "T"}
    env = {}  # current dynamic bindings
    missing = object()

    def restore(saved):
        for k, v in saved.items():
            if v is missing:
                env.pop(k, None)
            else:
                env[k] = v

    def ev(x):
        saved = {}
        while True:
            if type(x) is not tuple:
                if type(x) is str and x not in constants:
                    x = env.get(x, x)
                break
            head, rest = x
            if head == "QUOTE":
                x = rest[0]
                break
            if head == "LAMBDA":
                break
            if head == "DEFINE":
                name = rest[0]
                env[name] = ev(rest[1][0])
                x = name
                break
            if head == "COND":
                body = None
                val = NIL
                while type(rest) is tuple:
                    clause = rest[0]
                    val = ev(clause[0])
                    if val != NIL:
                        body = clause[1]
                        break
                    rest = rest[1]
                if body is None:
                    x = NIL
                    break
                if type(body) is not tuple:
                    x = val
                    break
                while type(body[1]) is tuple:
                    ev(body[0])
                    body = body[1]
                x = body[0]
                continue
            # function application
            f = ev(head)
            while type(f) is str and f not in builtins:
                f = env[f]
            args = []
            while type(rest) is tuple:
                args.append(ev(rest[0]))
                rest = rest[1]
            if type(f) is str:
                x = builtins[f](*args)
                break
            params, body = f[1]
            for a in args:
                if type(params) is not tuple:
                    break
                p = params[0]
                if p not in saved:
                    saved[p] = env.get(p, missing)
                env[p] = a
                params = params[1]
            while type(body[1]) is tuple:
                ev(body[0])
                body = body[1]
            x = body[0]
        if saved:
            restore(saved)
        return x

    out = []
    for _ in range(n):
        if pos >= len(toks):
            break
        out.append(show(ev(read())))
    if out:
        print("\n".join(out))


sys.setrecursionlimit(1000000)
threading.stack_size(512 * 1024 * 1024)
th = threading.Thread(target=main)
th.start()
th.join()
