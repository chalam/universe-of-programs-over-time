const solutions = [];

function place(columns) {
  if (columns.length === 8) {
    solutions.push(columns);
    return;
  }
  for (let c = 1; c <= 8; c++) {
    const attacked = columns.some((d, i) =>
      d === c || Math.abs(d - c) === columns.length - i);
    if (!attacked) place([...columns, c]);
  }
}

place([]);
console.log(solutions[0].join(' '));
console.log(`${solutions.length} SOLUTIONS`);
