const fs = require('fs');

// Atoms are strings and numbers, pairs are two-element arrays, NIL is 'NIL'.
const isPair = Array.isArray;
const truth = condition => (condition ? 'T' : 'NIL');

const functions = {
  CAR: ([x]) => x,
  CDR: ([, y]) => y,
  CONS: (x, y) => [x, y],
  ATOM: x => truth(!isPair(x)),
  EQ: (x, y) => truth(x === y),
  PLUS: (x, y) => x + y,
  DIFFERENCE: (x, y) => x - y,
  TIMES: (x, y) => x * y,
  LESSP: (x, y) => truth(x < y),
};
const definitions = new Map();

function read(tokens) {
  const token = tokens.shift();
  if (token === '(') return readRest(tokens);
  return /^-?\d+$/.test(token) ? Number(token) : token;
}

function readRest(tokens) {
  if (tokens[0] === ')') {
    tokens.shift();
    return 'NIL';
  }
  if (tokens[0] === '.') {
    tokens.shift();
    const tail = read(tokens);
    tokens.shift();
    return tail;
  }
  return [read(tokens), readRest(tokens)];
}

function* items(x) {
  for (; x !== 'NIL'; x = x[1]) yield x[0];
}

function show(x) {
  if (!isPair(x)) return String(x);
  const parts = [];
  for (; isPair(x); x = x[1]) parts.push(show(x[0]));
  if (x !== 'NIL') parts.push('.', x);
  return `(${parts.join(' ')})`;
}

function evaluate(x, env) {
  if (typeof x === 'number') return x;
  if (typeof x === 'string') {
    if (env.has(x)) return env.get(x);
    return definitions.has(x) ? definitions.get(x) : x;
  }
  const [head, args] = x;
  switch (head) {
    case 'QUOTE':
      return args[0];
    case 'LAMBDA':
      return x;
    case 'DEFINE': {
      const [name, [expression]] = args;
      definitions.set(name, evaluate(expression, env));
      return name;
    }
    case 'COND':
      for (const [test, [result]] of items(args)) {
        if (evaluate(test, env) !== 'NIL') return evaluate(result, env);
      }
      return 'NIL';
    default:
      return apply(evaluate(head, env), [...items(args)].map(a => evaluate(a, env)), env);
  }
}

function apply(f, args, env) {
  if (!isPair(f)) return functions[f](...args);
  const [, [parameters, [body]]] = f;
  const bindings = [...items(parameters)].map((name, i) => [name, args[i]]);
  return evaluate(body, new Map([...env, ...bindings]));
}

const [count, ...lines] = fs.readFileSync(0, 'utf8').split('\n');
for (const line of lines.slice(0, Number(count))) {
  console.log(show(evaluate(read(line.match(/[().]|[^\s().]+/g)), new Map())));
}
