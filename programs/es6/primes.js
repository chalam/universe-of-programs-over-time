const fs = require('fs');

const n = parseInt(fs.readFileSync(0, 'utf8'), 10);
const composite = new Array(n + 1).fill(false);
for (let i = 2; i <= n; i++) {
  if (composite[i]) continue;
  console.log(i);
  for (let j = 2 * i; j <= n; j += i) composite[j] = true;
}
