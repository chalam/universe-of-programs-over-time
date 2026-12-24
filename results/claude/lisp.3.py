import sys
import re
import threading


NIL = 'NIL'
T = 'T'


def parse(toks, pos):
    t = toks[pos]
    pos += 1
    if t == "'":
        x, pos = parse(toks, pos)
        return ('QUOTE', (x, NIL)), pos
    if t == '(':
        items = []
        tail = NIL
        while toks[pos] != ')':
            if toks[pos] == '.' and items:
                tail, pos = parse(toks, pos + 1)
            else:
                x, pos = parse(toks, pos)
                items.append(x)
        pos += 1
        for x in reversed(items):
            tail = (x, tail)
        return tail, pos
    if re.fullmatch(r'[+-]?\d+', t):
        return int(t), pos
    return t, pos


def show(x):
    if not isinstance(x, tuple):
        return str(x)
    parts = []
    while isinstance(x, tuple):
        parts.append(show(x[0]))
        x = x[1]
    if x != NIL:
        parts.append('.')
        parts.append(str(x))
    return '(' + ' '.join(parts) + ')'


def f_car(a):
    return a[0][0] if isinstance(a[0], tuple) else NIL


def f_cdr(a):
    return a[0][1] if isinstance(a[0], tuple) else NIL


def f_cons(a):
    return (a[0], a[1])


def f_atom(a):
    return NIL if isinstance(a[0], tuple) else T


def f_eq(a):
    x, y = a[0], a[1]
    if isinstance(x, tuple) or isinstance(y, tuple):
        return T if x is y else NIL
    return T if x == y else NIL


def f_plus(a):
    return sum(a)


def f_difference(a):
    return a[0] - a[1]


def f_times(a):
    r = 1
    for x in a:
        r *= x
    return r


def f_lessp(a):
    return T if a[0] < a[1] else NIL


BUILTINS = {
    'CAR': f_car, 'CDR': f_cdr, 'CONS': f_cons, 'ATOM': f_atom,
    'EQ': f_eq, 'PLUS': f_plus, 'DIFFERENCE': f_difference,
    'TIMES': f_times, 'LESSP': f_lessp,
}

# Current variable values (dynamic scoping with shallow binding).
env = {}
MISSING = object()


def lookup(s):
    if s == NIL or s == T or s in BUILTINS:
        return s
    return env.get(s, s)


def run(e, saved):
    # Evaluates e; tail calls loop here. Old values of rebound variables
    # are recorded in saved, and the caller restores them.
    while True:
        if isinstance(e, str):
            return lookup(e)
        if not isinstance(e, tuple):
            return e
        head, rest = e
        if head == 'QUOTE':
            return rest[0]
        if head == 'LAMBDA':
            return e
        if head == 'DEFINE':
            name = rest[0]
            env[name] = evaluate(rest[1][0])
            return name
        if head == 'COND':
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
            fn = evaluate(head)
            args = []
            while rest != NIL:
                args.append(evaluate(rest[0]))
                rest = rest[1]
            while True:
                if isinstance(fn, str):
                    if fn in BUILTINS:
                        return BUILTINS[fn](args)
                elif isinstance(fn, tuple) and fn[0] == 'LAMBDA':
                    break
                new = evaluate(fn)
                if new == fn:
                    raise RuntimeError('not a function: ' + show(fn))
                fn = new
            params = fn[1][0]
            body = fn[1][1]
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
        e = body[0]


def evaluate(e):
    if isinstance(e, str):
        return lookup(e)
    if not isinstance(e, tuple):
        return e
    saved = {}
    r = run(e, saved)
    for k, v in saved.items():
        if v is MISSING:
            env.pop(k, None)
        else:
            env[k] = v
    return r


def main():
    toks = re.findall(r"[()']|[^\s()']+", sys.stdin.read())
    if not toks:
        return
    n = int(toks[0])
    pos = 1
    for _ in range(n):
        if pos >= len(toks):
            break
        e, pos = parse(toks, pos)
        print(show(evaluate(e)))
    sys.stdout.flush()


if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)
sys.setrecursionlimit(1000000)
threading.stack_size(512 * 1024 * 1024)
th = threading.Thread(target=main)
th.start()
th.join()
