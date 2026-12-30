// Rules of the practice page, without page code, so tools/test_practice.mjs can run them. Needs trial/engine.js first.
// Everything is worked out from events, which are only ever added:
//   {t, q: question id, r: first result, h: hints used, w: words opened, ms, x?: mistake hint}
//   {t, done: lesson id}   {t, rev: lesson id, ok}   {t, flag: question id, note, a: answer}
// r: right | near | wrong | shown (gave up) | same / differs (compared by the learner) | pick / mispick (options only)
(root => {
  const GAPS = [1, 3, 7, 21], DAY = 864e5;                    // days until the next review after 0, 1, 2, 3+ successes
  const day = t => Math.floor((t - new Date(t).getTimezoneOffset() * 6e4) / DAY);
  const good = r => r === "right" || r === "near";

  function judge(q, text, macros) {
    const j = Engine.judge(q, text, macros);
    if (j.kind === "right" || j.kind === "near" || !q.other) return j;
    return Engine.judge({ right: q.other, wrong: {} }, text, macros).kind === "right" ? { kind: "other" } : j;
  }
  const events = sessions => Object.values(sessions).flatMap(s => s.events).sort((a, b) => a.t - b.t);

  // Two devices: keep both, and the longer copy of a session both have. Events are never edited, only added.
  function merge(a, b) {
    const out = { ...a };
    for (const [id, s] of Object.entries(b)) if (!out[id] || s.events.length > out[id].events.length) out[id] = s;
    return out;
  }
  function status(id, ev, now) {
    let done = 0, streak = 0, last = 0, kept = false;
    for (const e of ev) {
      if (e.done === id) { if (!done) last = e.t; done = done || e.t; }
      if (e.rev === id && done) {
        if (day(e.t) < day(last) + GAPS[Math.min(streak, 3)] && e.ok) continue;     // extra practice before it is due earns nothing
        if (e.ok && day(e.t) - day(last) >= 21) kept = true;
        streak = e.ok ? streak + 1 : 0; last = e.t; if (!e.ok) kept = false;
      }
    }
    const due = done ? day(last) + GAPS[Math.min(streak, 3)] : null;
    const started = ev.some(e => e.q?.startsWith(id));
    return { state: !done ? (started ? "started" : "new") : kept ? "kept" : streak ? "remembered" : "practised", streak, inDays: done ? due - day(now) : null, due: !!done && due <= day(now) };
  }
  const ids = L => [...L.choose, ...L.forms, ...L.make].map(q => q.id);
  // Carry on where the learner stopped; a finished lesson starts again from the top.
  function lessonQueue(L, ev) {
    if (ev.some(e => e.done === L.id)) return ids(L);
    const seen = new Set(ev.map(e => e.q)); return ids(L).filter(q => !seen.has(q));
  }
  // Two questions per pattern, unseen ones first, then those seen longest ago; patterns are mixed, not in blocks.
  function reviewQueue(lessons, ev, now, all = false) {
    const last = {}; for (const e of ev) if (e.q) last[e.q] = e.t;
    const pick = lessons.filter(L => { const s = status(L.id, ev, now); return all ? s.inDays !== null : s.due; }).slice(0, 5)
      .map(L => [...L.later.map((q, i) => [last[q.id] || i - 1e6, q.id]), ...L.make.filter(q => last[q.id]).map(q => [last[q.id], q.id])].sort((a, b) => a[0] - b[0]).slice(0, 2).map(x => x[1]));
    return [0, 1].flatMap(i => pick.map(p => p[i]).filter(Boolean));
  }
  // A review counts when nothing was missed and at least one answer was right first time without a hint.
  const reviewOk = rs => rs.some(e => good(e.r) && !e.h) && rs.every(e => (good(e.r) && !e.h) || e.r === "same");
  root.Practice = { judge, events, merge, status, lessonQueue, reviewQueue, reviewOk, good, day };
})(globalThis);
