// Test trial/engine.js: judging against known answers, then the adaptive order with invented learners.
import fs from "node:fs";
await import("../trial/engine.js");
const read = f => JSON.parse(fs.readFileSync(new URL(`../trial/${f}`, import.meta.url)));
const data = read("questions.json"), tests = read("test-answers.json"), { judge, run } = Engine;
let bad = 0, n = 0; const fail = m => { bad++; console.log("FAIL", m); };
for (const q of data.questions) for (const [kind, list] of Object.entries(tests[q.id])) for (const a of list) {
  const got = judge(q, a, data.macros).kind; n++;
  if (kind === "never_wrong" ? got === "wrong" : got !== kind) fail(`${q.id} ${a}: ${got}, expected ${kind}`);
}
console.log(n, "answers judged");
const all = data.units.flatMap(u => u.concepts), rnd = Math.random;
const sit = (knows, miss) => {                               // miss: what a learner without the pattern does
  const ans = {}; let r;
  while ((r = run(data, ans)).next) {
    const id = r.next, q = tests[id];
    if (ans[id]) { fail("asked twice " + id); break; }
    const ok = knows.has(id.slice(0, 3)) ? rnd() > .1 : rnd() < .05;
    ans[id] = ok ? { text: q.right[0] } : knows.has(id.slice(0, 3)) || miss === "wrong" ? { text: q.wrong[0] } : miss === "unsure" ? { text: q.unsure[0] } : { dk: true };
  }
  return { ...r, n: Object.keys(ans).length };
};
const kinds = { new: () => new Set(), finished: () => new Set(all), patchy: () => new Set(all.filter(() => rnd() < .5)),
  studied: () => { const k = 2 + rnd() * 7 | 0; return new Set(data.units.flatMap((u, i) => u.concepts.filter(() => rnd() < (i < k ? .85 : .1)))); } };
for (const [name, make] of Object.entries(kinds)) for (const miss of ["dk", "wrong", "unsure"]) {
  if (name === "finished" && miss !== "dk") continue;
  let q = [], gaps = 0, fp = 0, likely = 0;
  for (let i = 0; i < 300; i++) {
    const k = make(), r = sit(k, miss); q.push(r.n);
    for (const g of all) if (!k.has(g)) { gaps++; fp += r.results[g] === "known"; likely += r.results[g] === "likely"; }
  }
  q.sort((a, b) => a - b);
  console.log(name.padEnd(9), miss.padEnd(7), "questions", (q.reduce((a, b) => a + b) / 300).toFixed(0), `(90th ${q[270]})`,
    gaps ? `gaps called known ${(100 * fp / gaps).toFixed(0)}%, likely ${(100 * likely / gaps).toFixed(0)}%` : "");
}
const none = {}; all.forEach(g => [1, 2].forEach(i => none[`${g}-${i}`] = { dk: true }));
if (Object.values(run(data, none).results).some(v => v !== "gap")) fail("all 'don't know' should give only gaps");
{ const a = {}; let r; while ((r = run(data, a)).next) a[r.next] = r.next.startsWith("g32") || r.next.startsWith("g34") || r.next.startsWith("g37") || r.next.startsWith("g13") || r.next.startsWith("g25") || r.next.startsWith("g31") ? { dk: true } : { text: r.next === "g21-1" ? "아홉 시부터 여섯까지" : tests[r.next].right[0] };
  if (a["g21-1"] && r.results.g12 === "likely") fail("a missing counter must stop numbers being called likely"); if (!a["g21-1"]) fail("counter case not reached"); }
console.log(bad, "problems"); process.exit(bad ? 1 : 0);
