// Joins every part of the story into one road. The tale is written as plain text and read here:
// saga_text.js holds the first telling, tale1.js … tale4.js hold what was added to it (new quests, longer quests, reasons, chapter openings).
import { MAIN as OLD, SIDE as OLDS, NPC, WHO } from './story.js';
import { SAGA, ODDS } from './saga_text.js';
import { TALE, ODDS2 } from './tale.js';
import { storyLv } from './bal.js';
import { RETELL } from './tale9.js';
import { STAGED } from './plays.js';
import { ZT, ZSTAGE, ZNPC } from './zohan.js';
export { NPC, WHO };
// dialogue: "who: words". A choice is "? first / second" and its answers start with "1 who:" or "2 who:"
const say = l => { const m = l.match(/^(?:([12]) )?([a-z_][a-z_0-9]*): (.*)$/); return m ? [m[1], m[2], m[3]] : null; };
const kinds = s => s.split(',').map(q => q.split('+').flatMap(z => { const [m, n] = z.split('*'); return Array(+n || 1).fill(m); }));
const step = h => { const [cmd, hint] = h.split('|').map(s => s.trim()), [k, ...a] = cmd.split(' '), o = { h: hint }, opt = a.filter(x => x.includes('=')), w = a.filter(x => !x.includes('=')); for (const x of opt) { const [n, v] = x.split('='); o[n] = isNaN(v) ? v : +v; }
  switch (k) { case 't': return { ...o, k: 'talk', n: w[0], d: [] }; case 't*': return { ...o, k: 'talk', n: w[0], d: [], mu: 'heart' }; case 'go': return { ...o, k: 'go', at: w[0], d: [] }; case 'k': return { ...o, k: 'kill', m: w[0], r: w[1], c: +w[2] }; case 'g': return { ...o, k: 'get', c: +w[0], at: w[1], item: w.slice(2).join(' ') };
    case 'w': { const l = kinds(w[1]); return { ...o, k: 'wave', at: w[0], w: l, c: l.length }; } case 'p': { const l = kinds(w[1]); return { ...o, k: 'wave', def: 1, at: w[0], w: l, c: l.length }; } case 'r': return { ...o, k: 'race', a: w[0], at: w[1], t: +w[2] || 0 }; case 's': return { ...o, k: 'seq', at: w[0], c: Math.min(3, +w[1] || 3) }; case 'l': return { ...o, k: 'look', at: w[0], l: [[]], c: 0 };
    case 'e': return { ...o, k: 'esc', n: w[0], a: w[1], at: w[2], w: w[3] ? kinds(w[3]) : [], d: [] }; case 'f': return { ...o, k: 'tail', n: w[0], a: w[1], at: w[2], d: [] }; case 'h': return { ...o, k: 'hunt', m: w[0], at: w[1], nm: w.slice(2).join(' ').replace(/_/g, ' ') }; case 'x': return { ...o, k: 'dive', at: w[0], th: w[1], rooms: w[2], l: [[]], d: [] };
    case 'd': return { mf: 1, ef: 1, ...o, k: 'duel', e: w[0], a: w[1], at: w[2], pre: [], post: [] }; case 'F': return { ...o, k: 'film', play: w[0], d: [] }; case 'b': return { ...o, k: 'beast', b: w[0] }; case 'i': return { ...o, k: 'light', s: +w[0] }; } throw new Error('saga: ' + h); };
export const read = (txt, on) => { let q = null, st = null, into = null, ch = null, ins = -1; for (const raw of txt.split('\n')) { const l = raw.trim(); if (!l || l.startsWith('#')) continue;
    if (l.startsWith('ACT ')) { on.act(l.slice(4)); q = st = null; continue; } if (l.startsWith('= ')) { q = on.old(+l.slice(2)); st = null; ins = -1; continue; }
    if (l.startsWith('AFTER ')) { on.after(l.slice(6).trim(), 1); q = st = null; continue; } if (l.startsWith('BEFORE ')) { on.after(l.slice(7).trim(), 0); q = st = null; continue; } if (l.startsWith('IN ')) { const [, id, n] = l.split(' '); q = on.find(id); ins = n === undefined ? q.s.length : +n; st = null; continue; }
    if (l.startsWith('CH ')) { const [n, at, t] = l.slice(3).split('|').map(s => s.trim()); on.film(n, at, t); continue; } if (l.startsWith('NEWACT ')) { on.newact(l.slice(7)); q = st = null; continue; }
    if (l.startsWith('> ')) { q.y = l.slice(2); continue; } if (l.startsWith('< ')) { q.z = l.slice(2); continue; }
    if (l.startsWith('Q ')) { const p = l.slice(2).split('|').map(s => s.trim()); q = { id: p[0], t: p[1], lv: +p[2] || 1, s: [], n: p[3], after: p[4], pre: [] }; on.quest(q); st = null; into = q.pre; ch = null; ins = -1; continue; }
    if (l === '==') { into = st.post || st.d; ch = null; continue; } if (l === '--') { st.l.push([]); into = st.l.at(-1); ch = null; continue; }
    if (l.startsWith('? ')) { ch = ['?', l.slice(2).split(' / '), [[], []]]; into.push(ch); continue; }
    const s = say(l); if (s) { if (s[0] && ch) ch[2][s[0] - 1].push([s[1], s[2]]); else { ch = null; into.push([s[1], s[2]]); } continue; }
    st = step(l); if (ins >= 0) q.s.splice(ins++, 0, st); else q.s.push(st); into = st.pre || (st.l && st.l[0]) || st.d || []; ch = null; } };
export const ACTS = [], MAIN = [];
const none = { act() { }, old() { }, after() { }, find() { }, film() { }, newact() { }, quest() { } }, key = q => q.id || 'o' + q.o;
read(SAGA, { ...none, act: t => ACTS.push({ t, c: [] }), old: i => { const q = { ...OLD[i], s: OLD[i].s.slice(), a: ACTS.length - 1, o: i }; MAIN.push(q); return q; }, quest: q => { q.a = ACTS.length - 1; delete q.pre; MAIN.push(q); } });
const V5 = MAIN.map(key); // the order the first long version had, so older saves keep their place
{ let where = MAIN.length, act = 0; read(TALE, { ...none, find: id => { const q = MAIN.find(q => key(q) === id); if (!q) throw new Error('tale: ' + id); return q; }, after: (id, n) => { const i = MAIN.findIndex(q => key(q) === id); if (i < 0) throw new Error('tale after: ' + id); where = i + n; act = MAIN[i].a; }, newact: t => { ACTS.push({ t, c: [] }); act = ACTS.length - 1; where = MAIN.length; }, film: (n, at, t) => ACTS[+n].c.push([at, t]), quest: q => { q.a = act; delete q.pre; MAIN.splice(where++, 0, q); } }); }
const fix = q => { for (const s of q.s) { if (s.k === 'look') { s.l = s.l.filter(x => x.length); s.c = s.l.length; } if (s.k === 'dive') s.l = s.l.filter(x => x.length); if (s.d && !s.d.length) delete s.d; } return q; }; MAIN.forEach(fix);
// Pace: no quest repeats itself, and nobody walks back for a word that can be brought to him.
const HOME = {}; for (const k in NPC) HOME[k] = NPC[k].at; const FIGHT = { kill: 1, hunt: 2, wave: 3 }, RACEQ = new Set(['lastrace', 'rehearsal']);
export const PACE = {}; // old place of a step -> new place, for saves made in the middle of a quest
const pace = (q, main) => { const old = q.s, keep = old.map(() => true), quiet = s => !(s.d && s.d.length) && !(s.l && s.l.length) && !s.def && !s.st;
  const first = old.findIndex(s => FIGHT[s.k]); let best = -1; old.forEach((s, i) => { if (FIGHT[s.k] && quiet(s) && (best < 0 || FIGHT[s.k] >= FIGHT[old[best].k])) best = i; });
  if (main && q.o === undefined) { let fights = 0, runs = 0, gets = 0; old.forEach((s, i) => { if (FIGHT[s.k]) { if (quiet(s) && i !== best && (fights || best >= 0)) keep[i] = false; else fights++; } if (s.k === 'race' && !RACEQ.has(q.id) && ++runs > 1 && quiet(s)) keep[i] = false; if (s.k === 'get' && ++gets > 1 && quiet(s) && s.item && !/سوار/.test(q.t)) keep[i] = gets < 3; }); }
  q.s = old.filter((s, i) => keep[i]); PACE[main ? key(q) : q.id] = old.map((s, i) => keep.slice(0, i).filter(Boolean).length);
  // whoever lives in the same country comes to where he stands instead of calling him back
  let place = main ? here : null; const start = here; q.s.forEach((s, i) => { const p9 = q.s[i - 1], n9 = q.s[i + 1]; let w = s.at; if (s.k === 'talk') { const h = HOME[s.n]; if (!w && h && place && h !== place && !(NPC[s.n].board || /board/.test(s.n)) && apart(h, place) < 260 && comes(s, h, p9, n9, place, main ? last : null, i)) { s.at = place; s.came = 1; s.h = `تحدّث إلى ${NPC[s.n].n}`; w = place; } else w = w || h; } if (w) place = w; }); if (main) { here = place; last = q.s.at(-1); } };
// he comes only when it makes sense: not after a fight somewhere in the wild, not when the next thing happens at his own door, and a new quest starts where he lives unless he was just speaking here
const comes = (s, h, p, n, place, l, i) => { if (n && n.at === h) return false; if (i) return p.k !== 'kill' && p.k !== 'light'; return h !== 'nag3' && !!l && l.k === 'talk' && l.n === s.n && l.at === place; };
let last = null;
let here = 'nag3'; const KM = 2.5; const XZ = { nag3: [0, 40], lake: [-95, 160], pass: [190, 72], oldtree: [90, -90], caravan: [430, 150], crater: [545, 10], well: [340, 250], bones: [560, 240], port: [110, 460], light: [235, 545], isle: [-60, 590], camp: [-340, 170], tower: [-490, 50], graves: [-540, 210], abbey: [-130, -420], cave: [-330, -400], peak: [20, -570], lastfire: [300, -310], wound: [540, -330], heart: [450, -450] }; for (const k in XZ) { XZ[k][0] *= KM; XZ[k][1] *= KM; } const apart = (a, b) => XZ[a] && XZ[b] ? Math.hypot(XZ[a][0] - XZ[b][0], XZ[a][1] - XZ[b][1]) : 1e9;
MAIN.forEach(q => pace(q, true));
// The same road in plainer words. Only what is said changes: no step is added, moved or lost, so every save keeps its place.
export const ODD = []; // what does not fit is listed for the tests
const retell = txt => { let q = null, no = -1, into = null, ch = null; const bad = m => ODD.push(`${no}: ${m}`); const put = (s, k) => { const l = []; if (k === 'x') s.x = l; else if (k === 'p') s.pre = l; else if (k === 'q') s.post = l; else if (k === 'd' || !s.l) s.d = l; else { s.l = [l]; } return l; };
  for (const raw of txt.split('\n')) { const l = raw.trim(); if (!l) continue; let m;
    if (m = l.match(/^@(\d+) (.*)$/)) { no = +m[1]; q = MAIN[no]; if (!q) { bad('no quest'); continue; } q.t = m[2]; q.re = 1; into = ch = null; continue; }
    if (m = l.match(/^A(\d+) (.*)$/)) { ACTS[+m[1]].t = m[2]; continue; } if (m = l.match(/^C(\d+) (\w+) ?\| ?(.*)$/)) { const A = ACTS[+m[1]]; if (!A.re) { A.re = 1; A.c = []; } const s = say(m[3]); A.c.push(s ? [m[2], s[2], s[1]] : [m[2], m[3]]); continue; }
    if (m = l.match(/^G(\d+) (.*)$/)) { ACTS[+m[1]].g = m[2]; continue; } if (m = l.match(/^E(\d+) (.*)$/)) { (ACTS[+m[1]].e ||= []).push(m[2]); continue; }
    if (l.startsWith('> ')) { q.y = l.slice(2); continue; } if (l.startsWith('< ')) { q.z = l.slice(2); continue; }
    if (m = l.match(/^h(\d+) ?\| ?(.*)$/)) { if (q.s[+m[1]]) q.s[+m[1]].h = m[2]; else bad('hint ' + m[1]); continue; }
    if (m = l.match(/^#(\d+)([pqdx]?)$/)) { const s = q.s[+m[1]]; if (!s) { bad('step ' + m[1]); into = []; continue; } if ((m[2] === 'p' || m[2] === 'q') && s.k !== 'duel') bad(`step ${m[1]} is ${s.k}, not a duel`); if (!m[2] && s.k === 'duel') bad(`step ${m[1]} is a duel`); s.re = 1; into = put(s, m[2]); into.s = s; into.k = m[2]; ch = null; continue; }
    if (l === '--') { const s = into.s; if (!s || !s.l || into.k) { bad('break outside a find'); continue; } const n = []; n.s = s; s.l.push(n); into = n; ch = null; continue; }
    if (l.startsWith('? ')) { ch = ['?', l.slice(2).split(' / '), [[], []]]; into.push(ch); continue; }
    const s = say(l); if (!s || !into) { bad('cannot read: ' + l); continue; } if (s[0] && ch) ch[2][s[0] - 1].push([s[1], s[2]]); else { ch = null; into.push([s[1], s[2]]); } } };
retell(RETELL); for (const k in STAGED) { const [q, s] = k.split(':'); if (MAIN[q] && MAIN[q].s[+s]) MAIN[q].s[+s].play = STAGED[k]; else ODD.push('stage ' + k); } for (const q of MAIN) if (q.re) for (const s of q.s) if (s.k === 'look') s.c = s.l.length;
MAIN.forEach((q, i) => { q.lv = storyLv(i / (MAIN.length - 1)); });
export const at = i => MAIN.findIndex(q => q.o === i), idx = id => MAIN.findIndex(q => q.id === id); // where an old quest, or a named one, stands now
export const LATE = at(30) + 1, LAST = idx('deep6') + 1; // the second part starts here, and the third
const after = s => s.after === '-' || s.after === undefined ? 0 : isNaN(s.after) ? idx(s.after) + 1 : at(+s.after) + 1;
export const SIDE = OLDS.map(s => ({ ...s, need: s.need ? at(s.need - 1) + 1 : 0 }));
read(ODDS, { ...none, quest: q => { SIDE.push(q); q.need = after(q); } }); read(ODDS2, { ...none, quest: q => { SIDE.push(q); q.need = after(q); } }); SIDE.forEach(fix); SIDE.forEach(q => pace(q, false)); SIDE.forEach(q => { q.lv = MAIN[Math.min(MAIN.length - 1, q.need)].lv; }); SIDE.sort((a, b) => a.need - b.need);
// Where the singing stones once stood a guardian waits now. The step keeps its number, so every save keeps its place.
const GUARD = {
  lessons2: { m: 'scorp', at: 'well', nm: 'مبتلع الصفير', n: 1, h: 'وحشٌ عند البئر يبتلع صفير النيازك. اهزمه لتسمعها' },
  lens: { m: 'shade', at: 'light', nm: 'كاسر الزجاج', mod: 'swift', n: 2, h: 'لحق ظلٌّ بالعدسة إلى المنارة. اهزمه قبل أن يكسرها' },
  tune: { m: 'lamp', at: 'light', nm: 'سارق النغمة', mod: 'leech', n: 2, h: 'سرق قنديلٌ بقيّة اللحن. اهزمه لتعود' },
  exile: { m: 'crab', at: 'port', nm: 'حارس الرصيف', mod: 'plate', n: 1, h: 'سلطعونٌ ضخمٌ يحجب ضوء سُهيل عن الماء. اهزمه' },
  lastorder: { m: 'rust', at: 'tower', nm: 'حامل المفتاح', mod: 'plate', with: 'lamp', n: 2, h: 'مفتاح الصندوق مع حارسٍ من صدأ. خذه منه' },
  writtenvoices: { m: 'ape', at: 'abbey', nm: 'كاسر الألواح', mod: 'burst', with: 'moth', n: 2, h: 'ما زال من حطّم الألواح قرب الدير. اهزمه' },
  breath: { m: 'golem', at: 'cave', nm: 'حابس النَفَس', mod: 'plate', with: 'moth', n: 2, h: 'عملاقٌ يحبس نَفَس النجم. اهزمه ليتحرّر' },
  salem2: { m: 'shade', at: 'nag3', nm: 'لصّ النوى', mod: 'swift', with: 'hound', n: 2, h: 'ظلٌّ يريد نواة سالم. لا تدعه يأخذها' },
  hush3: { m: 'mant', at: 'nag3', nm: 'كاتم الرحى', mod: 'swift', with: 'shade', n: 2, h: 'شيءٌ أسكت الرحى وأخاف العصافير. اهزمه' },
  dune2: { m: 'serp', at: 'bones', nm: 'مبتلعة الحُداء', mod: 'burst', with: 'scorp', n: 2, h: 'أفعى تقطع طريق الأغنية. اهزمها' },
  tide2: { m: 'lamp', at: 'port', nm: 'آخر الجوقة', mod: 'leech', with: 'crab', n: 3, h: 'بقي قنديلٌ واحدٌ يشرب صوت يَمّ. أسقِطه' },
  call3: { m: 'rust', at: 'graves', nm: 'كاتم النداء', mod: 'plate', n: 2, h: 'درعٌ فارغٌ يمنع النداء أن يصل إلى الحرّاس. اهزمه' },
  namesnow: { m: 'shade', at: 'abbey', nm: 'ماحي الأسماء', mod: 'leech', with: 'moth', n: 3, h: 'ظلٌّ يمحو الأسماء عن القبور. اهزمه' },
  bell2: { m: 'ape', at: 'abbey', nm: 'قابض الجرس', mod: 'plate', with: 'moth', n: 2, h: 'غولٌ يمسك الجرس كي لا يرنّ. اهزمه' },
  deep2: { m: 'spid', at: 'wound', nm: 'ناسجة الكابوس', mod: 'leech', with: 'shade', n: 2, h: 'كابوسٌ ينسج الصمت حول كسوف. مزّقه' },
  allsing: { m: 'mant', at: 'wound', nm: 'قاطع الأغنية', mod: 'swift', with: 'shade', n: 3, h: 'جاء من يقطع الأغنية بنصاله. اهزمه' },
  firstlaw: { m: 'spid', at: 'heart', nm: 'حارسة القصاصات', mod: 'swift', with: 'rust', n: 2, h: 'القصاصات عالقةٌ في خيوط ناسجةٍ قديمة. خذها منها' },
  camel: { m: 'ram', at: 'crater', nm: 'خصم عنتر', n: 1, h: 'كبشٌ يضايق عنتر. اهزمه أمامه كي يرضى' },
  lullaby1: { m: 'shade', at: 'light', nm: 'مقلق المنارة', mod: 'swift', n: 1, h: 'ظلٌّ يدور حول المنارة ولا يدع أحدًا ينام. اهزمه' } };
// the tale of Zohan stands beside the others and is offered by nobody: one part calls the next
export const ZQ = []; Object.assign(NPC, ZNPC); read(ZT, { ...none, quest: q => ZQ.push(q) });
ZQ.forEach((q, i) => { fix(q); q.zo = i + 1; if (i > 7) q.sh = 2; q.need = 0; q.nx = null; if (i) ZQ[i - 1].nx = q.id; q.s.forEach((s, j) => { const p = ZSTAGE[q.id + ':' + j]; if (p) { s.play = p; s.d = []; } if (s.k === 'film') s.d = []; if (s.def) s.nm = 'حجر المرج'; }); SIDE.push(q); });
for (const q of [...MAIN, ...SIDE]) q.s.forEach((s, i) => { if (s.k !== 'seq') return; const g = GUARD[q.id]; if (!g) throw new Error('no guardian: ' + q.id); q.s[i] = { k: 'hunt', ...g, ...(g.at === 'heart' ? { star: 1 } : {}) }; });
{ const n = {}; for (const q of MAIN) n[q.lv] = (n[q.lv] || 0) + 1; for (const q of MAIN) q.sh = .68 / n[q.lv]; for (const q of SIDE) q.sh = q.zo ? 1.5 : .16; } // how much of a level each quest is worth
const place7 = s => { if (s.pc) return s; s.pc = 1; for (const id in s.act || {}) { const q = id === 'm' ? MAIN[s.q] : SIDE.find(q => q.id === id), m = q && PACE[id === 'm' ? key(q) : id], a = s.act[id]; if (m && a) { const n = Math.min(q.s.length - 1, m[a.s] ?? 0); if (n !== a.s) { a.s = n; a.c = 0; a.g = []; } } } return s; };
export const migrate = s => place7(older(s)); const older = s => { if (s.sv === 3) return s; s.pc = 1; if (s.at > 0) s.ov = { fin: s.sv === 2 ? s.q >= V5.length : s.q >= OLD.length, lv: s.lv || 1 }; if (s.sv === 2) { s.q = s.q >= V5.length ? LAST : Math.max(0, MAIN.findIndex(q => key(q) === V5[s.q])); } else s.q = s.q >= OLD.length ? LATE : Math.max(0, at(s.q)); const side = {}; for (const k in s.act) if (k !== 'm' && SIDE.some(q => q.id === k)) side[k] = { s: 0, c: 0 }; s.act = { m: { s: 0, c: 0 }, ...side }; if (s.q >= MAIN.length) delete s.act.m; s.sv = 3; return s; };
