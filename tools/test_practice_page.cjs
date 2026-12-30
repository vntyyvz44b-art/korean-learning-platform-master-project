// Uses the practice page as a learner would, at phone and tablet sizes. Usage: node tools/test_practice_page.cjs <folder for screenshots>
const { chromium } = require('playwright'), fs = require('fs'), http = require('http'), path = require('path');
const R = path.join(__dirname, '..'), S = (process.argv[2] || require('os').tmpdir()) + '/', T = JSON.parse(fs.readFileSync(R + '/practice/test-answers.json')), D = JSON.parse(fs.readFileSync(R + '/practice/lessons.json'));
const srv = http.createServer((q, r) => { const u = q.url === '/' ? '/index.html' : q.url, f = R + (u === '/engine.js' ? '/trial' : '/practice') + u; if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': { html: 'text/html', js: 'text/javascript', json: 'application/json' }[f.split('.').pop()] }); r.end(fs.readFileSync(f)); });
let bad = 0; const ok = (c, m) => { if (!c) bad++; console.log(c ? 'ok  ' : 'FAIL', m); }, store = {};
const T0 = new Date(2026, 5, 1, 10).getTime();
async function open(b, opt, db, days = 0) {
  const c = await b.newContext(opt), p = await c.newPage(); p.on('pageerror', e => ok(false, 'page error ' + e.message)); await p.clock.install({ time: T0 + days * 864e5 });
  if (db) { await p.exposeFunction('_set', (k, v) => { store[k] = v; }); await p.exposeFunction('_all', () => Object.values(store)); await p.addInitScript(() => { const q = { orderBy: () => q, limit: () => q, get: async () => ({ metadata: {}, docs: (await _all()).map(v => ({ data: () => v })) }) }; window.claude = { use: async () => ({ collection: () => q, doc: k => ({ set: v => _set(k, v) }) }) }; }); }
  await p.goto('http://localhost:8124/', { waitUntil: 'domcontentloaded' }); await p.waitForSelector('body[data-ready]'); await p.waitForTimeout(150); return p;
}
const find = async p => { const id = await p.evaluate(() => [document.getElementById('q-ask').textContent, document.getElementById('form').hidden]); for (const L of D.lessons) for (const k of ['choose', 'forms', 'make', 'later']) for (const q of L[k]) if (id[0] === (k === 'forms' ? q.base.replace('___', ' ____ ') + q.en : q.ask)) return { q, k }; throw Error('unknown question ' + id[0]); };
const next = async p => { await p.clock.runFor(600); await p.click(await p.isVisible('#next') ? '#next' : '#check'); };
const answer = async (p, how = 'right') => { const { q, k } = await find(p); if (k === 'choose') await p.click(`[data-opt="${how === 'right' ? 0 : 1}"]`); else { await p.fill('#answer', T[q.id][how][0]); await p.press('#answer', 'Enter'); } return q; };
const evs = () => Object.values(store).flatMap(s => s.events);
(async () => {
  await new Promise(r => srv.listen(8124, r)); const b = await chromium.launch(), phone = { viewport: { width: 360, height: 740 } }, tab = { viewport: { width: 820, height: 1180 }, colorScheme: 'dark' };
  const A = async () => {
    const p = await open(b, phone, true); await p.screenshot({ path: S + 'p1.png' }); await p.click('#go'); await p.screenshot({ path: S + 'p2.png', fullPage: true }); await p.click('#i-go');
    await answer(p); ok(await p.isVisible('.yes'), 'choice marked'); await next(p); await answer(p, 'wrong'); ok((await p.textContent('#fb')).includes('Not quite'), 'wrong choice explained'); await next(p);
    let q = await answer(p, 'wrong'); ok((await p.textContent('#fb')).includes(D.hints[Object.values(q.wrong)[0]].slice(0, 12)) && !(await p.textContent('#fb')).includes(q.answer), 'first miss gives a hint, not the answer'); await p.screenshot({ path: S + 'p3.png' });
    await p.click('#flag'); ok((await p.textContent('#fb')).includes('Noted'), 'can disagree'); await answer(p); ok((await p.textContent('#fb')).includes("That's it now"), 'corrected by the learner');
    await p.press('#answer', 'Enter'); ok(await p.isVisible('.good'), 'a double Enter does not skip the feedback'); await next(p);
    await p.fill('#answer', '모르겠어요'); await p.click('#check'); ok(await p.isVisible('#diff'), "can't tell: compare"); await p.click('#diff'); await next(p);
    await p.fill('#answer', '3'); await p.click('#check'); ok((await p.textContent('#fb')).includes('Korean words'), 'digits are not a miss'); await p.click('#peek'); await answer(p); await next(p); await p.waitForTimeout(100);
    const t = await open(b, tab, true); ok((await t.textContent('#today')).includes('Carry on'), 'tablet finds the unfinished lesson'); await t.click('#go'); const x = await find(t); ok(x.q.id === (await find(p)).q.id, 'same next question ' + x.q.id);
    await t.click('#give'); ok(await t.isVisible('#fb'), 'show the answer'); await t.screenshot({ path: S + 'p4.png' }); await next(t); let n = 0;
    while (await t.isVisible('#quiz') && n++ < 40) { await answer(t); await next(t); }
    ok(await t.isVisible('#done'), 'lesson ends: ' + await t.textContent('#d-sum')); await t.waitForTimeout(100); await t.screenshot({ path: S + 'p5.png' });
    ok(evs().filter(e => e.done).length === 1 && evs().some(e => e.flag) && evs().some(e => e.r === 'wrong' && e.x), 'saved: finish, disagreement, mistake cause'); ok(evs().filter(e => e.again).length >= 1, 'missed question came back');
    await t.click('#d-home'); ok((await t.textContent('#list')).includes('Review tomorrow'), 'home shows the next review');
    const m = await open(b, phone, true, 1); ok((await m.textContent('#today')).includes('review'), 'review is due next day'); await m.click('#go'); q = (await find(m)).q; ok(D.lessons[0].later.some(l => l.id === q.id), 'review uses an unseen question'); await answer(m); await next(m); await answer(m); await next(m);
    ok(await m.isVisible('#done'), 'review ends'); await m.click('#d-home'); ok((await m.textContent('#list')).includes('Remembered') && (await m.textContent('#list')).includes('Review in 3 days'), 'remembered, next in 3 days'); await m.screenshot({ path: S + 'p6.png', fullPage: true });
  };
  const B = async () => {                                     // every lesson, start to finish, without shared storage
    const p = await open(b, phone, false); let total = 0;
    for (const L of D.lessons) { await p.click(`[data-lesson="${L.id}"]`); ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), L.id + ' fits a 360px screen'); await p.click('#i-go'); let n = 0; while (await p.isVisible('#quiz') && n++ < 40) { await answer(p); await next(p); total++; } ok((await p.textContent('#d-body')).includes('Nothing missed'), L.id + ' all right'); await p.click('#d-home'); }
    ok(total === D.lessons.reduce((s, L) => s + L.choose.length + L.forms.length + L.make.length, 0), total + ' questions, each asked once'); ok(await p.isVisible('#mix') && !(await p.isVisible('#go')), 'only mixed practice left today');
    await p.reload(); await p.waitForSelector('body[data-ready]'); ok((await p.textContent('#list')).includes('Practised'), 'kept on this device after reload'); await p.click('#mix'); const { q } = await find(p); ok(q.id[4] === 'l', 'mixed practice uses new questions');
  };
  await Promise.all([A(), B()]); await b.close(); srv.close(); console.log(bad, 'problems'); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
