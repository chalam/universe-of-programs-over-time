import sys
import re
import threading

TOKEN = re.compile(r'[().]|[^\s().]+')
INTEGER = re.compile(r'-?[0-9]+')
DOT = object()
GLOBALS = {}


class LispError(Exception):
    pass


def parse(line):
    stack = []
    for tok in TOKEN.findall(line):
        if tok == '(':
            stack.append([])
            continue
        if tok == ')':
            if not stack:
                raise LispError("unexpected )")
            items = stack.pop()
            val = 'NIL'
            if len(items) >= 2 and items[-2] is DOT:
                val = items[-1]
                items = items[:-2]
            for it in reversed(items):
                if it is DOT:
                    raise LispError("bad dot")
                val = (it, val)
        elif tok == '.':
            if not stack:
                raise LispError("bad dot")
            val = DOT
        elif INTEGER.fullmatch(tok):
            val = int(tok)
        else:
            val = tok
        if stack:
            stack[-1].append(val)
        else:
            return val
    raise LispError("unexpected end")


def to_string(x):
    out = []
    stack = [x]
    while stack:
        x = stack.pop()
        if isinstance(x, tuple):
            parts = ['(']
            first = True
            while isinstance(x, tuple):
                if not first:
                    parts.append(' ')
                first = False
                parts.append(x[0])
                x = x[1]
            if x != 'NIL':
                parts.append(' . ')
                parts.append(x)
            parts.append(')')
            parts.reverse()
            stack.extend(parts)
        else:
            out.append(str(x))
    return ''.join(out)


def equal(a, b):
    stack = [(a, b)]
    while stack:
        a, b = stack.pop()
        if a is b:
            continue
        ta = isinstance(a, tuple)
        tb = isinstance(b, tuple)
        if ta and tb:
            stack.append((a[1], b[1]))
            stack.append((a[0], b[0]))
        elif ta or tb:
            return False
        elif a != b:
            return False
    return True


def car(x):
    if isinstance(x, tuple):
        return x[0]
    if x == 'NIL':
        return 'NIL'
    raise LispError("not a pair")


def cdr(x):
    if isinstance(x, tuple):
        return x[1]
    if x == 'NIL':
        return 'NIL'
    raise LispError("not a pair")


def ints(a, b):
    if not (isinstance(a, int) and isinstance(b, int)):
        raise LispError("not an integer")


def plus(a, b):
    ints(a, b)
    return a + b


def difference(a, b):
    ints(a, b)
    return a - b


def times(a, b):
    ints(a, b)
    return a * b


def lessp(a, b):
    ints(a, b)
    return 'T' if a < b else 'NIL'


BUILTINS = {
    'CAR': (1, car),
    'CDR': (1, cdr),
    'CONS': (2, lambda a, b: (a, b)),
    'ATOM': (1, lambda a: 'NIL' if isinstance(a, tuple) else 'T'),
    'EQ': (2, lambda a, b: 'T' if equal(a, b) else 'NIL'),
    'PLUS': (2, plus),
    'DIFFERENCE': (2, difference),
    'TIMES': (2, times),
    'LESSP': (2, lessp),
}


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
                if not isinstance(name, str):
                    raise LispError("bad name")
                GLOBALS[name] = evaluate(car(cdr(rest)), env)
                return name
            if head == 'COND':
                found = False
                while isinstance(rest, tuple):
                    clause = rest[0]
                    if evaluate(car(clause), env) == 'NIL':
                        x = car(cdr(clause))
                        found = True
                        break
                    rest = rest[1]
                if found:
                    continue
                return 'NIL'
        f = evaluate(head, env)
        args = []
        while isinstance(rest, tuple):
            args.append(evaluate(rest[0], env))
            rest = rest[1]
        if isinstance(f, str):
            entry = BUILTINS.get(f)
            if entry is None:
                raise LispError("not a function")
            if len(args) != entry[0]:
                raise LispError("wrong argument count")
            return entry[1](*args)
        if isinstance(f, tuple) and f[0] == 'LAMBDA':
            params = car(f[1])
            body = car(cdr(f[1]))
            new_env = dict(env)
            i = 0
            while isinstance(params, tuple):
                if i >= len(args):
                    raise LispError("wrong argument count")
                new_env[params[0]] = args[i]
                i += 1
                params = params[1]
            if i != len(args):
                raise LispError("wrong argument count")
            env = new_env
            x = body
            continue
        raise LispError("not a function")


def main():
    lines = [l for l in sys.stdin.read().split('\n') if l.strip()]
    if not lines:
        return
    n = int(lines[0])
    out = []
    for line in lines[1:n + 1]:
        try:
            out.append(to_string(evaluate(parse(line), {})))
        except (LispError, RecursionError):
            out.append('ERROR')
    if out:
        sys.stdout.write('\n'.join(out) + '\n')
    sys.stdout.flush()


if __name__ == '__main__':
    if hasattr(sys, 'set_int_max_str_digits'):
        sys.set_int_max_str_digits(0)
    sys.setrecursionlimit(400000)
    threading.stack_size(512 * 1024 * 1024)
    t = threading.Thread(target=main)
    t.start()
    t.join()
