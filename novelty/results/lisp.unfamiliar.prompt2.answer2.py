import sys
import threading
import re

NIL = 'NIL'
INT_RE = re.compile(r'-?[0-9]+')
BUILTINS = {'CAR', 'CDR', 'CONS', 'ATOM', 'EQ',
            'PLUS', 'DIFFERENCE', 'TIMES', 'LESSP'}
GLOBALS = {}

# Symbols are str, integers are int, pairs are 2-tuples (car, cdr).


def parse(line):
    for ch in '().':
        line = line.replace(ch, ' ' + ch + ' ')
    stack = []  # frames: [items, tail, dotted]
    for tok in line.split():
        if tok == '(':
            stack.append([[], NIL, False])
            continue
        if tok == '.':
            if stack:
                stack[-1][2] = True
            continue
        if tok == ')':
            if not stack:
                continue
            items, val, _ = stack.pop()
            for x in reversed(items):
                val = (x, val)
        elif INT_RE.fullmatch(tok):
            val = int(tok)
        else:
            val = tok
        if not stack:
            return val
        top = stack[-1]
        if top[2]:
            top[1] = val
        else:
            top[0].append(val)
    return NIL


def to_string(v):
    out = []
    stack = [(0, v)]  # 0: value, 1: rest of a list
    while stack:
        kind, x = stack.pop()
        if kind == 0:
            if isinstance(x, tuple):
                out.append('(')
                stack.append((1, x[1]))
                stack.append((0, x[0]))
            else:
                out.append(str(x))
        else:
            if isinstance(x, tuple):
                out.append(' ')
                stack.append((1, x[1]))
                stack.append((0, x[0]))
            elif x == NIL:
                out.append(')')
            else:
                out.append(' . ' + str(x) + ')')
    return ''.join(out)


def equal(a, b):
    stack = [(a, b)]
    while stack:
        a, b = stack.pop()
        if a is b:
            continue
        if isinstance(a, tuple):
            if not isinstance(b, tuple):
                return False
            stack.append((a[1], b[1]))
            stack.append((a[0], b[0]))
        elif isinstance(b, tuple) or a != b:
            return False
    return True


def car(x):
    return x[0] if isinstance(x, tuple) else NIL


def cdr(x):
    return x[1] if isinstance(x, tuple) else NIL


def apply_builtin(f, args):
    while len(args) < 2:
        args.append(NIL)
    a = args[0]
    b = args[1]
    if f == 'CAR':
        return car(a)
    if f == 'CDR':
        return cdr(a)
    if f == 'CONS':
        return (a, b)
    if f == 'ATOM':
        return NIL if isinstance(a, tuple) else 'T'
    if f == 'EQ':
        return 'T' if equal(a, b) else NIL
    if not (isinstance(a, int) and isinstance(b, int)):
        return NIL
    if f == 'PLUS':
        return a + b
    if f == 'DIFFERENCE':
        return a - b
    if f == 'TIMES':
        return a * b
    return 'T' if a < b else NIL


def evaluate(x, env):
    while True:
        if isinstance(x, int):
            return x
        if isinstance(x, str):
            if x in env:
                return env[x]
            return GLOBALS.get(x, x)
        head, rest = x
        if isinstance(head, str):
            if head == 'QUOTE':
                return car(rest)
            if head == 'LAMBDA':
                return x
            if head == 'DEFINE':
                name = car(rest)
                GLOBALS[name] = evaluate(car(cdr(rest)), env)
                return name
            if head == 'COND':
                found = False
                while isinstance(rest, tuple):
                    clause = rest[0]
                    if evaluate(car(clause), env) == NIL:
                        found = True
                        break
                    rest = rest[1]
                if not found:
                    return NIL
                x = car(cdr(clause))
                continue
        f = evaluate(head, env)
        args = []
        while isinstance(rest, tuple):
            args.append(evaluate(rest[0], env))
            rest = rest[1]
        if isinstance(f, tuple):
            if f[0] != 'LAMBDA':
                return NIL
            params = car(f[1])
            if isinstance(params, tuple):
                env = dict(env)
                i = 0
                while isinstance(params, tuple):
                    env[params[0]] = args[i] if i < len(args) else NIL
                    i += 1
                    params = params[1]
            x = car(cdr(f[1]))
            continue
        if isinstance(f, str) and f in BUILTINS:
            return apply_builtin(f, args)
        return NIL


def main():
    lines = [l for l in sys.stdin.read().split('\n') if l.strip()]
    if not lines:
        return
    n = int(lines[0])
    out = []
    for line in lines[1:n + 1]:
        out.append(to_string(evaluate(parse(line), {})))
    if out:
        sys.stdout.write('\n'.join(out) + '\n')
    sys.stdout.flush()


if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)
sys.setrecursionlimit(1000000)
threading.stack_size(512 * 1024 * 1024)
t = threading.Thread(target=main)
t.start()
t.join()
