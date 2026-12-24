const fs = require('fs');

const input = fs.readFileSync(0, 'utf8').split('\n');
let lines = [];
let previous = null;

function check(condition) {
  if (!condition) throw new Error('?');
}

function checkRange(first, last) {
  check(first >= 1 && first <= last && last <= lines.length);
}

function change(newLines) {
  previous = lines;
  lines = newLines;
}

function show(number) {
  console.log(`${number} ${lines[number - 1]}`);
}

const commands = {
  A(args) {
    const text = input.splice(0, input.indexOf('.'));
    input.shift();
    const after = Number(args);
    check(after >= 0 && after <= lines.length);
    change([...lines.slice(0, after), ...text, ...lines.slice(after)]);
  },

  D(args) {
    const [first, last] = args.split(' ').map(Number);
    checkRange(first, last);
    change([...lines.slice(0, first - 1), ...lines.slice(last)]);
  },

  M(args) {
    const [first, last, target] = args.split(' ').map(Number);
    checkRange(first, last);
    check((target >= 0 && target < first) || (target >= last && target <= lines.length));
    const rest = [...lines];
    const block = rest.splice(first - 1, last - first + 1);
    rest.splice(target < first ? target : target - block.length, 0, ...block);
    change(rest);
  },

  S(args) {
    const [number, oldText, newText] = args.split('/');
    const index = Number(number) - 1;
    checkRange(index + 1, index + 1);
    check(lines[index].includes(oldText));
    const changed = [...lines];
    changed[index] = lines[index].replace(oldText, () => newText);
    change(changed);
  },

  P(args) {
    const [first, last] = args.split(' ').map(Number);
    checkRange(first, last);
    for (let number = first; number <= last; number++) show(number);
  },

  F(args) {
    const text = args.split('/')[1];
    lines.forEach((line, i) => {
      if (line.includes(text)) show(i + 1);
    });
  },

  U() {
    check(previous !== null);
    change(previous);
  },
};

for (;;) {
  const command = input.shift();
  if (command === 'Q') break;
  try {
    check(command[0] in commands);
    commands[command[0]](command.slice(2));
  } catch (e) {
    console.log('?');
  }
}
