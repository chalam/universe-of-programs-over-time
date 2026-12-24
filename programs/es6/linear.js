const fs = require('fs');

function solve(a) {
  const n = a.length;
  for (let k = 0; k < n; k++) {
    let pivot = k;
    for (let i = k + 1; i < n; i++) {
      if (Math.abs(a[i][k]) > Math.abs(a[pivot][k])) pivot = i;
    }
    if (Math.abs(a[pivot][k]) < 1e-4) return null;
    [a[k], a[pivot]] = [a[pivot], a[k]];
    for (let i = k + 1; i < n; i++) {
      const factor = a[i][k] / a[k][k];
      a[i] = a[i].map((v, j) => v - factor * a[k][j]);
    }
  }
  const x = new Array(n).fill(0);
  for (let i = n - 1; i >= 0; i--) {
    const known = x.reduce((sum, v, j) => sum + a[i][j] * v, 0);
    x[i] = (a[i][n] - known) / a[i][i];
  }
  return x;
}

const [n, ...numbers] = fs.readFileSync(0, 'utf8').trim().split(/\s+/).map(Number);
const matrix = Array.from({ length: n }, (_, i) => numbers.slice(i * (n + 1), (i + 1) * (n + 1)));
const solution = solve(matrix);
if (solution) {
  solution.forEach((x, i) => console.log(`X ${i + 1} = ${x.toFixed(3)}`));
} else {
  console.log('SINGULAR');
}
