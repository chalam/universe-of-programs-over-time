import sys
import re
import threading


def parse_all(text, count):
    results = []
    stack = []
    if count <= 0:
        return results
    is_int = re.compile(r'-?[0-9]+').fullmatch
    for m in re.finditer(r'[().]|[^\s().]+', text):
        tok = m.group()
        if tok == '(':
            stack.append([[], False])
            continue
        if tok == '.':
            if stack:
                stack[-1][1] = True
            continue
        if tok == ')':
            items, dotted = stack.pop()
            val = items.pop() if dotted else 'NIL'
            for it in reversed(items):
                val = (it, val)
        elif is_int(tok):
            val = int(tok)
        else:
            val = tok
        if stack:
            stack[-1][0].append(val)
        else:
            results.append(val)
            if len(results) == count:
                break
    return results


def show(v):
    out = []
    stack = [v]
    while stack:
        x = stack.pop()
        if type(x) is not tuple:
            out.append(str(x))
            continue
        parts = ['(', x[0]]
        x = x[1]
        while type(x) is tuple:
            parts.append(' ')
            parts.append(x[0])
            x = x[1]
        if x != 'NIL':
            parts.append(' . ')
            parts.append(x)
        parts.append(')')
        parts.reverse()
        stack.extend(parts)
    return ''.join(out)


def equal(a, b):
    stack = [(a, b)]
    while stack:
        a, b = stack.pop()
        while True:
            if a is b:
                break
            if type(a) is tuple:
                if type(b) is not tuple:
                    return False
                stack.append((a[1], b[1]))
                a = a[0]
                b = b[0]
                continue
            if type(b) is tuple or a != b:
                return False
            break
    return True


BUILTINS = {
    'CAR': lambda a: a[0] if type(a) is tuple else 'NIL',
    'CDR': lambda a: a[1] if type(a) is tuple else 'NIL',
    'CONS': lambda a, b: (a, b),
    'ATOM': lambda a: 'NIL' if type(a) is tuple else 'T',
    'EQ': lambda a, b: 'T' if equal(a, b) else 'NIL',
    'PLUS': lambda a, b: a + b,
    'DIFFERENCE': lambda a, b: a - b,
    'TIMES': lambda a, b: a * b,
    'LESSP': lambda a, b: 'T' if a < b else 'NIL',
}

GLOBALS = {}


def evaluate(x, env):
    while True:
        t = type(x)
        if t is str:
            if x in env:
                return env[x]
            return GLOBALS.get(x, x)
        if t is int:
            return x
        head, rest = x
        if type(head) is str:
            if head == 'QUOTE':
                return rest[0]
            if head == 'LAMBDA':
                return x
            if head == 'DEFINE':
                name = rest[0]
                GLOBALS[name] = evaluate(rest[1][0], env)
                return name
            if head == 'COND':
                found = False
                while type(rest) is tuple:
                    clause = rest[0]
                    if evaluate(clause[0], env) != 'NIL':
                        x = clause[1][0]
                        found = True
                        break
                    rest = rest[1]
                if found:
                    continue
                return 'NIL'
        f = evaluate(head, env)
        args = []
        while type(rest) is tuple:
            args.append(evaluate(rest[0], env))
            rest = rest[1]
        if type(f) is str:
            return BUILTINS[f](*args)
        # f is (LAMBDA (params) body)
        params = f[1][0]
        x = f[1][1][0]
        if type(params) is tuple:
            env = env.copy()
            i = 0
            while type(params) is tuple:
                env[params[0]] = args[i]
                i += 1
                params = params[1]


def main():
    data = sys.stdin.read()
    first, _, body = data.lstrip().partition('\n')
    n = int(first)
    for expr in parse_all(body, n):
        sys.stdout.write(show(evaluate(expr, {})) + '\n')
    sys.stdout.flush()


if __name__ == '__main__':
    if hasattr(sys, 'set_int_max_str_digits'):
        sys.set_int_max_str_digits(0)
    sys.setrecursionlimit(10 ** 6)
    threading.stack_size(512 * 1024 * 1024)
    th = threading.Thread(target=main)
    th.start()
    th.join()
