// Judging and adaptive order for the pattern test. No page code here, so tools/test_trial.mjs can run it.
(root => {
  const norm = s => s.normalize("NFC").replace(/[\s,.]/g, "").replaceAll("12000", "만이천").replaceAll("만2천", "만이천")
    .replaceAll("16", "십육").replaceAll("1200", "천이백").replace(/[^가-힣0-9]/g, "");

  // "right" is tried first, so a mistake pattern cannot override it.
  function judge(q, answer, macros) {
    const a = norm(answer), fill = p => p.replace(/\{(\w+)\}/g, (_, m) => macros[m]);
    for (const k of ["right", "near"]) if (q[k] && new RegExp(`^(?:${fill(q[k])})$`).test(a)) return { kind: k };
    for (const [p, cause] of Object.entries(q.wrong))
      if (new RegExp(q.type === "fill" ? `^(?:${p})$` : p).test(a)) return { kind: "wrong", cause };
    return { kind: "unsure" };
  }

  // Replays the rules in docs/PLACEMENT_PLAN.md over the answers so far.
  // answers: {questionId: {text} or {dk: true}}. Returns the next question id, or null when finished, and the results.
  function run(data, answers) {
    const { units, needs, macros } = data, byId = Object.fromEntries(data.questions.map(q => [q.id, q])), res = {}, asked = [];
    const before = (g, seen = new Set()) => { for (const n of needs[g] || []) if (!seen.has(n)) { seen.add(n); before(n, seen); } return seen; };
    const ask = function* (id) {
      if (!answers[id]) yield id;
      asked.push(id);
      return answers[id].dk ? "dk" : judge(byId[id], answers[id].text, macros).kind;
    };
    const test = function* (g) {
      if (!res[g]) {
        const got = [];
        for (const n of [1, 2]) {
          got.push(yield* ask(`${g}-${n}`));
          if (got.at(-1) === "right" || got.at(-1) === "near") { res[g] = "known"; break; }
          if (got.at(-1) === "dk") break;                       // "I don't know" is clear enough: no second question
        }
        res[g] ||= got.at(-1) !== "dk" && got.includes("unsure") ? "unclear" : "gap";
      }
      return res[g];
    };
    const share = got => { const c = got.filter(x => x !== "unclear"); return c.length ? c.filter(x => x === "known").length / c.length : 1; };
    const steps = function* () {
      let lo = 0, hi = units.length - 1;
      while (lo < hi) { const mid = (lo + hi + 1) >> 1; if ((yield* test(units[mid].concepts[0])) === "gap") hi = mid - 1; else lo = mid; }
      for (let i = lo, miss = 0; i < units.length && miss < 2; i++) {
        const got = []; for (const g of units[i].concepts) got.push(yield* test(g));
        miss = share(got) >= .5 ? 0 : miss + 1;
      }
      for (let i = lo - 1, empty = 0; i >= 0 && empty < 2; i--) {
        const implied = new Set(Object.keys(res).filter(g => res[g] === "known").flatMap(g => [...before(g)])), got = [];
        for (const g of [...units[i].concepts].reverse()) {
          if (implied.has(g) && !res[g]) res[g] = "likely"; else got.push(yield* test(g));
        }
        empty = got.length && got.every(x => x === "gap") ? empty + 1 : 0;
      }
    };
    const { value, done } = steps().next();
    // An answer that got another pattern wrong (a counter, say) is evidence against calling that pattern "likely"
    for (const id of asked) for (const [g, p] of Object.entries(byId[id].shows || {}))
      if (res[g] === "likely" && answers[id].text && !new RegExp(p).test(norm(answers[id].text))) res[g] = "unclear";
    return { next: done ? null : value, results: res, asked };
  }
  root.Engine = { norm, judge, run };
})(globalThis);
