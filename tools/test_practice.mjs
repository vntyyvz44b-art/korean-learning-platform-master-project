// Test practice/core.js: marking against known answers, then lessons, reviews and merging over invented weeks.
import fs from "node:fs";
await import("../trial/engine.js"); await import("../practice/core.js");
const read = f => JSON.parse(fs.readFileSync(new URL(`../practice/${f}`, import.meta.url)));
const data = read("lessons.json"), tests = read("test-answers.json"), P = Practice; let bad = 0, n = 0;
const is = (got, want, m) => { n++; if (JSON.stringify(got) !== JSON.stringify(want)) { bad++; console.log("FAIL", m, "got", got, "expected", want); } };
const L = data.lessons, all = L.flatMap(l => [...l.forms, ...l.make, ...l.later]);
for (const q of all) for (const [k, xs] of Object.entries(tests[q.id])) for (const a of xs) {
  const j = P.judge(q, a, data.macros); is(j.kind, k, `${q.id} ${a}`); if (k === "wrong") is(!!data.hints[j.cause], true, q.id + " has a hint");
}
console.log(n, "marking checks");
const D = 864e5, t0 = new Date(2026, 5, 1, 9).getTime(), g = L[0].id, ev = [{ t: t0, done: g }], s = d => P.status(g, ev, t0 + d * D);
is(P.status(g, [], t0).state, "new", "untouched"); is(s(0).due, false, "not due the same day"); is(s(1).due, true, "due next day");
is(P.status(g, ev, new Date(2026, 5, 2, 0, 5).getTime()).due, true, "a new day starts at midnight, not 24 hours later");
is(P.reviewQueue(L, ev, t0), [], "nothing to review yet");
const first = P.reviewQueue(L, ev, t0 + D); is(first, L[0].later.slice(0, 2).map(q => q.id), "unseen questions first");
ev.push(...first.map(q => ({ t: t0 + D, q, r: "right", h: 0 })), { t: t0 + D, rev: g, ok: true });
is(s(1).state, "remembered", "one success"); is(s(3).due, false, "3 days wait"); is(s(4).due, true, "due after 3 days");
ev.push({ t: t0 + 2 * D, rev: g, ok: true }); is(s(4).due, true, "early extra practice does not postpone the review"); ev.pop();
is(P.reviewQueue(L, ev, t0 + 4 * D), L[0].later.slice(2, 4).map(q => q.id), "next two unseen questions");
ev.push({ t: t0 + 4 * D, rev: g, ok: true }, { t: t0 + 11 * D, rev: g, ok: true }); is(s(11).state, "remembered", "not yet kept"); is(s(12).inDays, 20, "21 days next");
ev.push({ t: t0 + 32 * D, rev: g, ok: true }); is(s(32).state, "kept", "kept after 21 days");
ev.push({ t: t0 + 60 * D, rev: g, ok: false }); is([s(60).state, s(61).due], ["practised", true], "a miss brings it back tomorrow");
is(P.reviewOk([{ r: "right", h: 0 }, { r: "same", h: 0 }]), true, "self-compared answer does not block"); is(P.reviewOk([{ r: "same" }, { r: "same" }]), false, "self-comparison alone proves nothing");
is(P.reviewOk([{ r: "right", h: 1 }, { r: "right", h: 0 }]), false, "a hinted answer is not independent");
const many = L.map(l => ({ t: t0, done: l.id })), q = P.reviewQueue(L, many, t0 + D);
is([q.length, new Set(q).size], [10, 10], "at most ten questions"); is(q.slice(1).every((x, i) => x.slice(0, 3) !== q[i].slice(0, 3)), true, "patterns are mixed");
const half = [{ t: t0, q: L[0].choose[0].id, r: "pick" }]; is(P.lessonQueue(L[0], half).length, P.lessonQueue(L[0], []).length - 1, "lesson resumes"); is(P.status(g, half, t0).state, "started", "options never finish a lesson");
const a = { x: { id: "x", events: [1, 2] }, y: { id: "y", events: [1] } }, b = { x: { id: "x", events: [1] }, z: { id: "z", events: [3] } };
is([Object.keys(P.merge(a, b)).sort(), P.merge(b, a).x.events.length], [["x", "y", "z"], 2], "merging two devices loses nothing");
for (const l of L) is(l.later.length >= 4 && l.make.length >= 4, true, l.id + " has enough questions");
console.log(n, "checks,", bad, "problems"); process.exit(bad ? 1 : 0);
