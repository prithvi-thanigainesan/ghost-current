const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const html = fs.readFileSync(path.join(__dirname, 'index.html'), 'utf8');
const context = vm.createContext({});
vm.runInContext(html.match(/<script id="engine">([\s\S]*?)<\/script>/)[1], context);
const {simulate, fit, unitField, benchmark} = context;
assert.ok(unitField(0, 0, 2) === 0);
assert.equal(unitField(2, 0, 2), -50);
for (const mode of [0, 1, 2]) {
  const sample = simulate(41, mode, 0);
  assert.ok(Math.abs(fit(sample.points, 0).fraction - sample.fraction) < 1e-12);
}
const points = simulate(99, 0, 2).points;
assert.equal(fit(points, 8).margin, 4 * fit(points, 2).margin);
assert.deepEqual(points, simulate(99, 0, 2).points);
const rows = benchmark();
assert.ok(rows[3].meanErrorPP > rows[0].meanErrorPP);
console.table(rows);
