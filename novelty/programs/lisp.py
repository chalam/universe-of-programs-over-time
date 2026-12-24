import re

# Atoms are str and int, pairs are 2-tuples, NIL is the string "NIL".
FUNCTIONS = {
    "CAR": lambda x: x[0],
    "CDR": lambda x: x[1],
    "CONS": lambda x, y: (x, y),
    "ATOM": lambda x: truth(not isinstance(x, tuple)),
    "EQ": lambda x, y: truth(x == y),
    "PLUS": lambda x, y: x + y,
    "DIFFERENCE": lambda x, y: x - y,
    "TIMES": lambda x, y: x * y,
    "LESSP": lambda x, y: truth(x < y),
}
definitions = {}


def truth(condition):
    return "T" if condition else "NIL"


def read(tokens):
    token = tokens.pop(0)
    if token == "(":
        return read_rest(tokens)
    return int(token) if re.fullmatch(r"-?\d+", token) else token


def read_rest(tokens):
    if tokens[0] == ")":
        tokens.pop(0)
        return "NIL"
    if tokens[0] == ".":
        tokens.pop(0)
        tail = read(tokens)
        tokens.pop(0)
        return tail
    head = read(tokens)
    return (head, read_rest(tokens))


def items(x):
    while x != "NIL":
        yield x[0]
        x = x[1]


def show(x):
    if not isinstance(x, tuple):
        return str(x)
    parts = []
    while isinstance(x, tuple):
        parts.append(show(x[0]))
        x = x[1]
    if x != "NIL":
        parts += [".", str(x)]
    return "(" + " ".join(parts) + ")"


def evaluate(x, env):
    if isinstance(x, int):
        return x
    if isinstance(x, str):
        return env.get(x, definitions.get(x, x))
    head, args = x
    if head == "QUOTE":
        return args[0]
    if head == "LAMBDA":
        return x
    if head == "DEFINE":
        name, (expression, _) = args
        definitions[name] = evaluate(expression, env)
        return name
    if head == "COND":
        for test, (result, _) in items(args):
            if evaluate(test, env) == "NIL":
                return evaluate(result, env)
        return "NIL"
    return apply(evaluate(head, env), [evaluate(a, env) for a in items(args)], env)


def apply(f, args, env):
    if isinstance(f, str):
        return FUNCTIONS[f](*args)
    _, (parameters, (body, _)) = f
    return evaluate(body, {**env, **dict(zip(items(parameters), args))})


for _ in range(int(input())):
    tokens = re.findall(r"[().]|[^\s().]+", input())
    print(show(evaluate(read(tokens), {})))
