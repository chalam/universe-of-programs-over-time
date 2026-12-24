const fs = require('fs');

const [count, ...numbers] = fs.readFileSync(0, 'utf8').trim().split(/\s+/).map(Number);
numbers.sort((a, b) => a - b).forEach(x => console.log(x));
