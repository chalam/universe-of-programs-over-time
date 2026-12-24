import sys
import re
import threading


def equal(a, b):
    stack = [(a, b)]
    while stack:
        a, b = stack.pop()
        while True:
            if a is b:
                break
            if type(a) is tuple and type(b) is tuple:
                stack.append((a[1], b[1]))
                a, b = a[0], b[0]
                continue
            if type(a) is not type(b) or a != b:
                return False
            break
    return True


def car(a):
    return a[0] if type(a) is tuple else 'NIL'


def cdr(a):
    return a[1] if type(a) is tuple else 'NIL'


BUILTINS = {
    'CAR': car,
    'CDR': cdr,
    'CONS': lambda a, b: (a, b),
    'ATOM': lambda a: 'NIL' if type(a) is tuple else 'T',
    'EQ': lambda a, b: 'T' if equal(a, b) else 'NIL',
    'PLUS': lambda a, b: a + b,
    'DIFFERENCE': lambda a, b: a - b,
    'TIMES': lambda a, b: a * b,
    'LESSP': lambda a, b: 'T' if a < b else 'NIL',
}

MISSING = object()
local = {}    # current dynamic bindings
glob = {}     # global definitions


def lookup(s):
    v = local.get(s, MISSING)
    if v is MISSING:
        return glob.get(s, s)
    return v


def ev(x):
    saved = None  # bindings to restore when this frame returns
    while True:
        t = type(x)
        if t is str:
            r = lookup(x)
            break
        if t is int:
            r = x
            break
        head, rest = x
        if type(head) is str:
            if head == 'QUOTE':
                r = rest[0]
                break
            if head == 'LAMBDA':
                r = x
                break
            if head == 'DEFINE':
                r = rest[0]
                glob[r] = ev(rest[1][0])
                break
            if head == 'COND':
                found = False
                while type(rest) is tuple:
                    clause, rest = rest
                    if ev(clause[0]) != 'NIL':
                        x = clause[1][0]
                        found = True
                        break
                if found:
                    continue
                r = 'NIL'
                break
            f = lookup(head)
        else:
            f = ev(head)
        args = []
        while type(rest) is tuple:
            args.append(ev(rest[0]))
            rest = rest[1]
        if type(f) is str:
            r = BUILTINS[f](*args)
            break
        params = f[1][0]
        if saved is None:
            saved = {}
        for a in args:
            if type(params) is not tuple:
                break
            p, params = params
            if p not in saved:
                saved[p] = local.get(p, MISSING)
            local[p] = a
        x = f[1][1][0]
    if saved:
        for p, v in saved.items():
            if v is MISSING:
                local.pop(p, None)
            else:
                local[p] = v
    return r


def show(x):
    out = []
    stack = [(0, x)]
    while stack:
        kind, v = stack.pop()
        if kind == 0:
            if type(v) is tuple:
                out.append('(')
                stack.append((1, v[1]))
                stack.append((0, v[0]))
            else:
                out.append(str(v))
        else:
            if type(v) is tuple:
                out.append(' ')
                stack.append((1, v[1]))
                stack.append((0, v[0]))
            elif v == 'NIL':
                out.append(')')
            else:
                out.append(' . ' + str(v) + ')')
    return ''.join(out)


INT_RE = re.compile(r'-?[0-9]+')
TOKEN_RE = re.compile(r'[().]|[^\s().]+')


def expressions(tokens):
    stack = []
    for tok in tokens:
        if tok == '(':
            stack.append([])
            continue
        if tok == ')':
            items = stack.pop()
            val = 'NIL'
            if len(items) >= 2 and items[-2] == '.':
                val = items[-1]
                del items[-2:]
            for it in reversed(items):
                val = (it, val)
        elif INT_RE.fullmatch(tok):
            val = int(tok)
        else:
            val = tok
        if stack:
            stack[-1].append(val)
        else:
            yield val


def main():
    tokens = TOKEN_RE.findall(sys.stdin.read())
    if not tokens:
        return
    n = int(tokens[0])
    if n <= 0:
        return
    count = 0
    for e in expressions(tokens[1:]):
        sys.stdout.write(show(ev(e)) + '\n')
        count += 1
        if count >= n:
            break
    sys.stdout.flush()


if __name__ == '__main__':
    if hasattr(sys, 'set_int_max_str_digits'):
        sys.set_int_max_str_digits(0)
    sys.setrecursionlimit(10 ** 8)
    for mb in (1000, 512, 256, 64):
        try:
            threading.stack_size(mb * 1024 * 1024)
            th = threading.Thread(target=main)
            th.start()
        except (ValueError, RuntimeError, MemoryError):
            continue
        th.join()
        break
    else:
        main()
