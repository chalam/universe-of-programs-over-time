import sys
import re
import threading


class Pair:
    __slots__ = ("car", "cdr")

    def __init__(self, car, cdr):
        self.car = car
        self.cdr = cdr


NIL = "NIL"
T = "T"
INT_RE = re.compile(r"[+-]?[0-9]+\Z")
GLOBALS = {}


def truth(b):
    return T if b else NIL


def f_car(a):
    return a[0].car if isinstance(a[0], Pair) else NIL


def f_cdr(a):
    return a[0].cdr if isinstance(a[0], Pair) else NIL


def f_cons(a):
    return Pair(a[0], a[1])


def f_atom(a):
    return truth(not isinstance(a[0], Pair))


def f_eq(a):
    x, y = a
    # Pairs have default (identity) equality; atoms compare by value.
    return truth(x is y or x == y)


def f_plus(a):
    r = 0
    for x in a:
        r += x
    return r


def f_difference(a):
    return a[0] - a[1]


def f_times(a):
    r = 1
    for x in a:
        r *= x
    return r


def f_lessp(a):
    return truth(a[0] < a[1])


BUILTINS = {
    "CAR": f_car,
    "CDR": f_cdr,
    "CONS": f_cons,
    "ATOM": f_atom,
    "EQ": f_eq,
    "PLUS": f_plus,
    "DIFFERENCE": f_difference,
    "TIMES": f_times,
    "LESSP": f_lessp,
}


def lookup(s, env):
    if s == NIL or s == T or s in BUILTINS:
        return s
    if s in env:
        return env[s]
    if s in GLOBALS:
        return GLOBALS[s]
    raise NameError("unbound symbol " + s)


# LAMBDA expressions evaluate to themselves, so variables are dynamically
# scoped: a call extends the caller's environment.
def evaluate(x, env):
    while True:
        if isinstance(x, int):
            return x
        if isinstance(x, str):
            return lookup(x, env)
        head = x.car
        rest = x.cdr
        if head == "QUOTE":
            return rest.car
        if head == "LAMBDA":
            return x
        if head == "DEFINE":
            GLOBALS[rest.car] = evaluate(rest.cdr.car, env)
            return rest.car
        if head == "COND":
            found = False
            while isinstance(rest, Pair):
                clause = rest.car
                v = evaluate(clause.car, env)
                if v != NIL:
                    found = True
                    break
                rest = rest.cdr
            if not found:
                return NIL
            body = clause.cdr
            if not isinstance(body, Pair):
                return v
            while isinstance(body.cdr, Pair):
                evaluate(body.car, env)
                body = body.cdr
            x = body.car
            continue

        fn = evaluate(head, env)
        args = []
        while isinstance(rest, Pair):
            args.append(evaluate(rest.car, env))
            rest = rest.cdr
        while not isinstance(fn, Pair):
            if fn in BUILTINS:
                return BUILTINS[fn](args)
            fn = lookup(fn, env)
        if fn.car != "LAMBDA":
            fn = evaluate(fn, env)
        params = fn.cdr.car
        body = fn.cdr.cdr
        env = dict(env)
        i = 0
        while isinstance(params, Pair):
            env[params.car] = args[i]
            i += 1
            params = params.cdr
        if not isinstance(body, Pair):
            return NIL
        while isinstance(body.cdr, Pair):
            evaluate(body.car, env)
            body = body.cdr
        x = body.car


def parse(toks, pos):
    t = toks[pos]
    pos += 1
    if t == "'":
        v, pos = parse(toks, pos)
        return Pair("QUOTE", Pair(v, NIL)), pos
    if t == "(":
        items = []
        tail = NIL
        while toks[pos] != ")":
            if toks[pos] == "." and items:
                tail, pos = parse(toks, pos + 1)
            else:
                v, pos = parse(toks, pos)
                items.append(v)
        pos += 1
        for v in reversed(items):
            tail = Pair(v, tail)
        return tail, pos
    if INT_RE.match(t):
        return int(t), pos
    return t, pos


def show(x, out):
    if not isinstance(x, Pair):
        out.append(str(x))
        return
    out.append("(")
    show(x.car, out)
    x = x.cdr
    while isinstance(x, Pair):
        out.append(" ")
        show(x.car, out)
        x = x.cdr
    if x != NIL:
        out.append(" . ")
        out.append(str(x))
    out.append(")")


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
        out = []
        show(evaluate(x, {}), out)
        sys.stdout.write("".join(out) + "\n")
    sys.stdout.flush()


if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)
sys.setrecursionlimit(1000000)
threading.stack_size(512 * 1024 * 1024)
th = threading.Thread(target=main)
th.start()
th.join()
