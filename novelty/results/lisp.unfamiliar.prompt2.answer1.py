import sys
import re
import threading


class Cons:
    __slots__ = ("car", "cdr")

    def __init__(self, a, d):
        self.car = a
        self.cdr = d


NIL = "NIL"
DOT = object()
INT_RE = re.compile(r"-?[0-9]+")
TOKEN_RE = re.compile(r"[().]|[^\s().]+")
GLOBALS = {}


def build(items):
    tail = NIL
    if len(items) >= 2 and items[-2] is DOT:
        tail = items[-1]
        items = items[:-2]
    for it in reversed(items):
        tail = Cons(it, tail)
    return tail


def parse(line):
    stack = []
    for tok in TOKEN_RE.findall(line):
        if tok == "(":
            stack.append([])
            continue
        if tok == ")":
            if not stack:
                continue
            val = build(stack.pop())
        elif tok == ".":
            val = DOT
        elif INT_RE.fullmatch(tok):
            val = int(tok)
        else:
            val = tok
        if stack:
            stack[-1].append(val)
        elif val is not DOT:
            return val
    return NIL


class Raw:
    __slots__ = ("s",)

    def __init__(self, s):
        self.s = s


class Tail:
    __slots__ = ("x",)

    def __init__(self, x):
        self.x = x


def show(x):
    out = []
    stack = [x]
    close = Raw(")")
    space = Raw(" ")
    while stack:
        v = stack.pop()
        t = type(v)
        if t is Raw:
            out.append(v.s)
        elif t is Cons:
            out.append("(")
            stack.append(Tail(v.cdr))
            stack.append(v.car)
        elif t is Tail:
            r = v.x
            if type(r) is Cons:
                stack.append(Tail(r.cdr))
                stack.append(r.car)
                stack.append(space)
            elif r == NIL:
                out.append(")")
            else:
                out.append(" . ")
                stack.append(close)
                stack.append(r)
        else:
            out.append(str(v))
    return "".join(out)


def car(x):
    return x.car if type(x) is Cons else NIL


def cdr(x):
    return x.cdr if type(x) is Cons else NIL


def equal(a, b):
    stack = [(a, b)]
    while stack:
        a, b = stack.pop()
        if a is b:
            continue
        if type(a) is Cons:
            if type(b) is not Cons:
                return False
            stack.append((a.cdr, b.cdr))
            stack.append((a.car, b.car))
        elif type(b) is Cons or a != b:
            return False
    return True


BUILTINS = {
    "CAR": lambda a: car(a),
    "CDR": lambda a: cdr(a),
    "CONS": lambda a, b: Cons(a, b),
    "ATOM": lambda a: NIL if type(a) is Cons else "T",
    "EQ": lambda a, b: "T" if equal(a, b) else NIL,
    "PLUS": lambda a, b: a + b,
    "DIFFERENCE": lambda a, b: a - b,
    "TIMES": lambda a, b: a * b,
    "LESSP": lambda a, b: "T" if a < b else NIL,
}


def ev(x, env):
    while True:
        t = type(x)
        if t is int:
            return x
        if t is str:
            if x in env:
                return env[x]
            return GLOBALS.get(x, x)
        h = x.car
        a = x.cdr
        if type(h) is str:
            if h == "QUOTE":
                return car(a)
            if h == "LAMBDA":
                return x
            if h == "DEFINE":
                name = car(a)
                GLOBALS[name] = ev(car(cdr(a)), env)
                return name
            if h == "COND":
                found = False
                while type(a) is Cons:
                    clause = a.car
                    if ev(car(clause), env) == NIL:
                        x = car(cdr(clause))
                        found = True
                        break
                    a = a.cdr
                if not found:
                    return NIL
                continue
        f = ev(h, env)
        args = []
        while type(a) is Cons:
            args.append(ev(a.car, env))
            a = a.cdr
        if type(f) is Cons and f.car == "LAMBDA":
            params = car(f.cdr)
            new = dict(env)
            for v in args:
                if type(params) is not Cons:
                    break
                new[params.car] = v
                params = params.cdr
            env = new
            x = car(cdr(f.cdr))
            continue
        if type(f) is str and f in BUILTINS:
            return BUILTINS[f](*args)
        return NIL


def main():
    lines = [l for l in sys.stdin.read().split("\n") if l.strip()]
    if not lines:
        return
    n = int(lines[0])
    out = []
    for line in lines[1:n + 1]:
        try:
            res = show(ev(parse(line), {}))
        except (TypeError, AttributeError):
            res = NIL
        out.append(res)
    if out:
        sys.stdout.write("\n".join(out) + "\n")
    sys.stdout.flush()


if __name__ == "__main__":
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    sys.setrecursionlimit(1000000)
    threading.stack_size(512 * 1024 * 1024)
    th = threading.Thread(target=main)
    th.start()
    th.join()
