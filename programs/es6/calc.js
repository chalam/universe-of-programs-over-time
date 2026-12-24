const fs = require('fs');

const variables = new Map();

class Parser {
  constructor(text) {
    this.tokens = text.match(/\d+|\S/g) || [];
  }

  accept(...wanted) {
    return wanted.indexOf(this.tokens[0]) >= 0 ? this.tokens.shift() : null;
  }

  expression() {
    let value = this.term();
    let op;
    while ((op = this.accept('+', '-'))) {
      const right = this.term();
      value = op === '+' ? value + right : value - right;
    }
    return value;
  }

  term() {
    let value = this.factor();
    let op;
    while ((op = this.accept('*', '/'))) {
      const right = this.factor();
      if (op === '/' && right === 0) throw new Error('division by zero');
      value = op === '*' ? value * right : Math.trunc(value / right);
    }
    return value;
  }

  factor() {
    if (this.accept('-')) return -this.factor();
    if (this.accept('(')) {
      const value = this.expression();
      if (!this.accept(')')) throw new Error('missing )');
      return value;
    }
    const token = this.tokens.shift();
    if (/^\d/.test(token)) return Number(token);
    if (/^[A-Z]$/.test(token)) return variables.get(token) || 0;
    throw new Error('syntax error');
  }

  statement() {
    const target = this.tokens[1] === '=' && /[A-Z]/.test(this.tokens[0])
      ? this.tokens.splice(0, 2)[0]
      : null;
    const value = this.expression();
    if (this.tokens.length > 0) throw new Error('syntax error');
    if (target) variables.set(target, value);
    else console.log(String(value + 0));
  }
}

const [count, ...lines] = fs.readFileSync(0, 'utf8').split('\n');
for (const line of lines.slice(0, Number(count))) {
  try {
    new Parser(line).statement();
  } catch (e) {
    console.log('ERROR');
  }
}
