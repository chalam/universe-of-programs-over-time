const fs = require('fs');

const [, ...cards] = fs.readFileSync(0, 'utf8').trim().split('\n');
const money = cents => (cents / 100).toFixed(2);

let dept = null;
let deptTotal = 0;
let grandTotal = 0;
const printDeptTotal = () => console.log(`DEPT ${dept} TOTAL ${money(deptTotal)}`);

for (const card of cards) {
  const [newDept, name, hours, rate] = card.trim().split(/\s+/);
  if (dept !== null && newDept !== dept) {
    printDeptTotal();
    deptTotal = 0;
  }
  dept = newDept;
  const gross = (Number(hours) + Math.max(hours - 40, 0) / 2) * rate;
  deptTotal += gross;
  grandTotal += gross;
  console.log(`${dept} ${name} ${hours} ${money(gross)}`);
}
printDeptTotal();
console.log(`GRAND TOTAL ${money(grandTotal)}`);
