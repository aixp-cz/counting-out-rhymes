// Spuštění: node docs/selftest.mjs  -> results/js_table.json
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const dir = path.dirname(fileURLToPath(import.meta.url));
const html = fs.readFileSync(path.join(dir, 'hriste.html'), 'utf8');
const core = html.split('/*CORE-START*/')[1].split('/*CORE-END*/')[0];
const Core = new Function(core + '\nreturn Core;')();
const win = {};
new Function('window', fs.readFileSync(path.join(dir, 'data.js'), 'utf8'))(win);
const out = {};
for (const r of win.RHYMES) out[r.id] = Core.table(r, 0);
out._addons = {};
for (const r of win.RHYMES) {
  if (!r.addons || !r.addons.length) continue;
  out._addons[r.id] = {};
  for (const cb of Core.addonCombos(r)) {
    const e = {};
    for (const [name, key] of [['syllables', 'S'], ['beats', 'B'], ['words', 'W']]) e[name] = { count: cb.k[key], out: cb.table[name].out };
    out._addons[r.id][cb.id] = e;
  }
}
out._soap = { fixed: {}, colors: Core.SOAP, table: {} };
{
  const pm = win.RHYMES.find(r => r.id === 'plave-mydlo');
  if (pm) {
    const c = Core.counts(Core.parse(pm.marked));
    for (const [key, k] of [['S', c.S], ['B', c.B], ['W', c.W]]) {
      out._soap.fixed[key] = k; out._soap.table[key] = {};
      for (const [mode, jm] of [['slabiky', 'syl'], ['pismena', 'letters']]) {
        out._soap.table[key][mode] = {};
        for (let n = 2; n <= 10; n++) out._soap.table[key][mode][n] = Core.soapTable(k, jm, n);
      }
    }
  }
}
const target = path.join(dir, '..', 'results', 'js_table.json');
fs.mkdirSync(path.dirname(target), { recursive: true });
fs.writeFileSync(target, JSON.stringify(out, null, 1));
console.log('id'.padEnd(22), 'S', 'B', 'W', 'out(syl) n=2..10', '| out(beat)');
for (const [id, t] of Object.entries(out).filter(([id]) => id[0] !== '_'))
  console.log(id.padEnd(22), t.syllables.count, t.beats.count, t.words.count, Object.values(t.syllables.out).join(','), '|', Object.values(t.beats.out).join(','));
const e = out.ententyky;
if (e) {
  const ok = e.syllables.count === 26 && e.beats.count === 14 &&
    [3, 4, 6].every(n => e.syllables.out[n] === 2 && e.beats.out[n] === 2) &&
    e.syllables.out[5] === 1 && e.beats.out[5] === 4;
  console.log('Kontrolní případ Ententýky:', ok ? 'OK' : 'SELHAL (znění v datech se může lišit od zadání)');
}
