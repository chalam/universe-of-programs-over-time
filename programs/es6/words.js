const fs = require('fs');

const [, ...lines] = fs.readFileSync(0, 'utf8').split('\n');
const counts = new Map();
for (const word of lines.join(' ').split(/\s+/).filter(Boolean)) {
  counts.set(word, (counts.get(word) || 0) + 1);
}
[...counts]
  .sort(([a, m], [b, n]) => n - m || (a < b ? -1 : 1))
  .forEach(([word, n]) => console.log(word, n));
