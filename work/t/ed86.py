import re
from ed30 import E
# ---- the list of growth: no skills in it any more
p='g3/grow.js'; t=open(p).read(); sk=re.findall(r"  \{ id: '\w+', (?:lv|rk): \d+, k: 'skill'.*?\},\n",t); assert len(sk)==7,len(sk)
for s in sk: t=t.replace(s,'')
a="export const LAD = Object.fromEntries([...LADDER, ...RELICS]"
assert t.count(a)==1
t=t.replace(a,"// arts of the ring: every fighter of the duels has them, but the open world no longer hands them out\nconst RING = [\n"+''.join(sk).rstrip().rstrip(',')+"];\nexport const LAD = Object.fromEntries([...LADDER, ...RING, ...ARTS]").replace("import { RELICS } from './relic.js';","import { ARTS } from './relic.js';")
t=t.replace("تلاحق أقرب عدوّ. تجدها بين مهاراتك، وتنطلق وحدها إن ضربتَ وعدوّك بعيد.","تلاحق أقرب عدوّ. تنطلق وحدها حين تضرب وعدوّك بعيد.").replace("لكلّ بطلٍ ضربته. تجدها بين مهاراتك باسم «خاصّة»، وتحتاج طاقة.","لكلّ بطلٍ ضربته. زرّها «خاصّة» في القوس حول زرّ الضرب، وتحتاج طاقة.")
open(p,'w').write(t)
# ---- who guards an art: three lords and the two legends in the first world, two legends in the second
E('g3/relic.js',[
("export const RELICS = [","// w: found in the open world. Three lords keep an art and seldom let it go (p: the chance), the legends always leave theirs\nexport const ARTS = ["),
("{ id: 'horn', b: 'ramk',","{ id: 'horn', w: 1, p: .25, b: 'ramk',"),("{ id: 'wings', b: 'hawkk',","{ id: 'wings', w: 1, p: .25, b: 'hawkk',"),("{ id: 'sword', b: 'shardk',","{ id: 'sword', w: 1, p: .25, b: 'shardk',"),
("{ id: 'karm', b: 'kirin', lg: 1,","{ id: 'karm', w: 1, p: 1, b: 'kirin', lg: 1,"),("{ id: 'wamid', b: 'fenix', lg: 1,","{ id: 'wamid', w: 1, p: 1, b: 'fenix', lg: 1,"),("{ id: 'dbreath', b: 'draco', lg: 1,","{ id: 'dbreath', w: 2, p: 1, b: 'draco', lg: 1,"),("{ id: 'azure', b: 'malik', lg: 1,","{ id: 'azure', w: 2, p: 1, b: 'malik', lg: 1,"),
(".map(e => ({ ...e, k: 'relic', rl: 1 }));",".map(e => ({ ...e, k: 'relic', rl: 1 }));\nexport const RELICS = ARTS.filter(e => e.w), LUCK = (e, n) => e.p >= 1 ? 1 : Math.min(.9, e.p + (n || 0) * .12); // every time he goes home with empty hands the next chance is better"),
])
t=open('g3/relic.js').read(); print('RELICS uses in relic.js:',[t[max(0,m.start()-30):m.end()+30] for m in re.finditer('RELICS',t)])
E('g3/rpg.js',[
("import { RELICS } from './relic.js';","import { RELICS, ARTS, LUCK } from './relic.js';"),
("sk: {}, eq: [null, null], wb: [], rl: null });","sk: {}, eq: [null, null, null], wb: [], lk: [], ld: {} });"),
("if (!Array.isArray(s.eq) || s.eq.length !== 2) s.eq = [null, null]; s.sk = s.sk || {}; if (!Array.isArray(s.wb)) s.wb = []; for (const e of LADDER) if (e.k === 'skill' && (e.rk !== undefined ? s.rk >= e.rk : s.lv >= e.lv) && !s.eq.includes(e.id)) { const i = s.eq.indexOf(null); if (i >= 0) s.eq[i] = e.id; } return s; };",
"""s.sk = s.sk || {}; if (!Array.isArray(s.wb)) s.wb = []; if (!s.ld || typeof s.ld !== 'object') s.ld = {};
  // arts now come from the lords alone. Who beat a keeper before keeps his art; who had grown past the first of them is given that one
  if (!had || !Array.isArray(had.lk)) { s.lk = RELICS.filter(e => s.wb.includes(e.b)).map(e => e.id); if (had && had.at > 0 && s.lv >= 12 && !s.lk.includes('horn')) s.lk.unshift('horn'); if (had && had.at > 0) s.nk = 1; }
  const q = [...(Array.isArray(s.eq) ? s.eq : []), s.rl, ...s.lk].filter((id, i, l) => id && s.lk.includes(id) && l.indexOf(id) === i); s.eq = had && Array.isArray(had.lk) && Array.isArray(s.eq) && s.eq.length === 3 ? s.eq.map(id => s.lk.includes(id) ? id : null) : [q[0] || null, q[1] || null, q[2] || null]; delete s.rl; return s; };"""),
("if (!e || save.wb.includes(k)) return; save.wb.push(k); if (k === 'kirin'","""const first = !save.wb.includes(k); if (first) save.wb.push(k); if (!first && (!e || save.lk.includes(e.id))) return store(); if (first && !e) { store(); return toast(`هزمتَ «${m.cp.nm}» أوّل مرّة`, 3000); }
    if (!save.lk.includes(e.id)) { const n = save.ld[e.b] || 0; if (R() >= LUCK(e, n)) { save.ld[e.b] = n + 1; store(); return setTimeout(() => note({ k: 'لم تسقط مهارته هذه المرّة', n: e.n, s: `يعود «${m.cp.nm}» بعد عشر دقائق، وفرصتك القادمة ${Math.round(LUCK(e, n + 1) * 100)}%.`, ic: 'lock', c: '#b8c0cc' }), 1200); } }
    if (k === 'kirin'"""),
("if (!save.rl) save.rl = e.id; store();","if (!save.lk.includes(e.id)) save.lk.push(e.id); { const i = save.eq.indexOf(null); if (i >= 0 && !save.eq.includes(e.id)) save.eq[i] = e.id; } store();"),
("s: e.s + (save.rl === e.id ? ' تجدها في الزرّ البنفسجيّ.' : ' جهّزها من شاشة المرتبة.')","s: e.s + (save.eq.includes(e.id) ? ' تجدها في القوس حول زرّ الضرب.' : ' ضعها في أحد أزرارك من «المهارات».')"),
("if (e && e.rl) return save.wb.includes(e.b); return !e ||","if (e && e.rl) return save.lk.includes(e.id); if (e && e.k === 'skill') return false; return !e ||"),
("const learn = e => { if (e.k === 'skill') { const i = save.eq.indexOf(null); if (i >= 0 && !save.eq.includes(e.id)) save.eq[i] = e.id; } note({ k: KIND[e.k], n: e.n, s: e.s + (e.k === 'skill' ? ' تجدها بين مهاراتك.' : ''),","const learn = e => { note({ k: KIND[e.k], n: e.n, s: e.s,"),
("s3: () => cast(pro ? null : save.rl),","s3: () => cast(pro ? null : save.eq[2]),"),
("for (const e of RELICS) { const q = E.relics.SK[e.id];","for (const e of ARTS) { const q = E.relics.SK[e.id];"),
("eq: st.p ? [] : [...save.eq, save.rl].filter(id => id && know(id))","eq: st.p ? [] : save.eq.filter(id => id && know(id))"),
("skills: () => [...save.eq, save.rl].filter(id => id && know(id))","skills: () => save.eq.filter(id => id && know(id))"),
("(pro.pulse && !i ? 'pulse' : null) : i === 2 ? save.rl : save.eq[i]","(pro.pulse && !i ? 'pulse' : null) : save.eq[i]"),
("${got ? `ورثتَ منه «${e.n}»` : `من يهزمه يرث «${e.n}»: ${e.s}`}","${!e ? 'يترك بريقًا كثيرًا وتمرًا' : save.lk.includes(e.id) ? `ورثتَ منه «${e.n}»` : `يحمل مهارة «${e.n}»، وفرصة أن يتركها ${Math.round(LUCK(e, save.ld[q.beast]) * 100)}%. ${e.s}`}"),
])
E('g3/game.js',[("const slots = l => { const e = l || [], n = e.filter(i => !LAD[i] || !LAD[i].rl), r = e.find(i => LAD[i] && LAD[i].rl); return [n[0], n[1], r]; };","const slots = l => { const e = l || []; return [e[0], e[1], e[2]]; };")])
