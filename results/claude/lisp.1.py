import sys
import re
import threading

BUILTINS = {"CAR", "CDR", "CONS", "ATOM", "EQ", "PLUS",
            "DIFFERENCE", "TIMES", "LESSP"}
INT = re.compile(r"[+-]?\d+$")
vals = {}  # current (dynamic) bindings of symbols


def parse(toks, pos):
    t = toks[pos]
    pos += 1
    if t == "'":
        x, pos = parse(toks, pos)
        return ("QUOTE", (x, "NIL")), pos
    if t == "(":
        items = []
        tail = "NIL"
        while toks[pos] != ")":
            if toks[pos] == ".":
                tail, pos = parse(toks, pos + 1)
            else:
                x, pos = parse(toks, pos)
                items.append(x)
        pos += 1
        for x in reversed(items):
            tail = (x, tail)
        return tail, pos
    if INT.match(t):
        return int(t), pos
    return t, pos


def show(x):
    if type(x) is not tuple:
        return str(x)
    parts = []
    while type(x) is tuple:
        parts.append(show(x[0]))
        x = x[1]
    if x != "NIL":
        parts.append(".")
        parts.append(str(x))
    return "(" + " ".join(parts) + ")"


def builtin(f, a):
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
    saved = {}  # bindings to restore on exit; allows tail calls in the loop
    while True:
        if type(x) is int:
            res = x
            break
        if type(x) is str:
            res = x if x == "NIL" or x == "T" else vals.get(x, x)
            break
        f, rest = x
        if f == "QUOTE":
            res = rest[0]
            break
        if f == "LAMBDA":
            res = x
            break
        if f == "DEFINE":
            v = ev(rest[1][0])
            vals[rest[0]] = v
            res = rest[0]
            break
        if f == "COND":
            res = "NIL"
            body = None
            while type(rest) is tuple:
                clause = rest[0]
                v = ev(clause[0])
                if v != "NIL":
                    res = v
                    body = clause[1]
                    break
                rest = rest[1]
            if type(body) is not tuple:
                break
        else:
            # application
            if type(f) is str:
                f = vals.get(f, f)
            else:
                f = ev(f)
            while type(f) is str and f not in BUILTINS:
                f = vals[f]
            args = []
            while type(rest) is tuple:
                args.append(ev(rest[0]))
                rest = rest[1]
            if type(f) is str:
                res = builtin(f, args)
                break
            params, body = f[1]
            for a in args:
                if type(params) is not tuple:
                    break
                p = params[0]
                params = params[1]
                if p not in saved:
                    saved[p] = vals.get(p)
                vals[p] = a
        # evaluate the body, last expression in tail position
        while type(body[1]) is tuple:
            ev(body[0])
            body = body[1]
        x = body[0]
    for k, v in saved.items():
        if v is None:
            vals.pop(k, None)
        else:
            vals[k] = v
    return res


def main():
    toks = re.findall(r"[()']|[^\s()']+", sys.stdin.read())
    if not toks:
        return
    n = int(toks[0])
    pos = 1
    for _ in range(n):
        if pos >= len(toks):
            break
        x, pos = parse(toks, pos)
        print(show(ev(x)))
    sys.stdout.flush()


if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)
sys.setrecursionlimit(1000000)
threading.stack_size(512 * 1024 * 1024)
th = threading.Thread(target=main)
th.start()
th.join()
