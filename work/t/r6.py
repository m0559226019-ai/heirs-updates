import re
from ed4 import ed
P='/home/claude/g3/rpg.js'
s=open(P).read()
s=s.replace("import { makeFly } from './fly.js';","import { makeFly } from './fly.js';\nimport { makeDeeds } from './deeds.js';\nimport { makeRealm } from './realm.js';",1)
s=s.replace("import { NPC, MAIN, SIDE, ACTS, LATE, at, idx, migrate } from './saga.js';","import { NPC, MAIN, SIDE, ACTS, LATE, LAST, WHO, at, idx, migrate } from './saga.js';",1)
s=s.replace("const floor = (x, z) => Math.max(landY(x, z), -.22);\n","",1)
i=s.index("export const makeRpg = E => {")
h,t=s[:i],s[i:]
t=t.replace("landY(","LY(").replace("pushOut(","push(").replace("regionAt(","rAt(")
t=t.replace("  let foe0 = 0, rm = null; //","  // the land, or the memory he walks in\n  const LY = (x, z) => rm ? rm.y(x, z) : landY(x, z), push = (p, r) => rm ? (rm.push(p, r), p) : pushOut(p, r), rAt = (x, z) => rm ? rm.th === 'star' ? 'void' : rm.th : regionAt(x, z), floor = (x, z) => rm ? rm.y(x, z) : Math.max(landY(x, z), -.22), VIO = '#c9a0ff', GOLD = '#ffd35c';\n  let foe0 = 0, rm = null; //",1)
t=t.replace("ground = (x, z) => Math.max(LY(x, z), -.22);","ground = floor;",1)
t=t.replace("f.p.x = clamp(f.p.x, -LIM, LIM); f.p.z = clamp(f.p.z, -LIM, LIM);","if (!rm) { f.p.x = clamp(f.p.x, -LIM, LIM); f.p.z = clamp(f.p.z, -LIM, LIM); }",1)
s=h+t; open(P,'w').write(s)
print(s.count('landY('), s.count('LY('))
ed(P,[
# saving never keeps a place that is not on the land
("if (!(co && !co.host)) save.pos = [hero.p.x, hero.p.z];","if (!(co && !co.host) && !rm) save.pos = [hero.p.x, hero.p.z];"),
("Object.assign(fresh(), s)), s); else save.sv = 2; }","Object.assign(fresh(), s)), s); else save.sv = 3; }"),
# who a monster turns on
("prey = m => { if (!co || !co.host","prey = m => { const l = deeds.others(); if (l.length && !m.big) { const q = l[(m.sd * 7 | 0) % l.length], near = q.p.distanceToSquared(m.p), mine = hero.p.distanceToSquared(m.p); if (m.sd % 1 < (q.stone ? .55 : .4) && (near < mine * 1.6 || dead)) return q; } if (!co || !co.host"),
("const both = () => co && co.mate && co.mate.hp > 0 && !co.far ? [hero, co.mate] : [hero],","const both = () => { const l = deeds.others(); if (co && co.mate && co.mate.hp > 0 && !co.far) l.unshift(co.mate); l.unshift(hero); return l; },"),
("if (vic && vic !== hero) return co && tell(","if (vic && vic !== hero && vic.hurt) return vic.hurt(m, mul); if (vic && vic !== hero) return co && tell("),
# quests
("const x = Math.round(toNext(q.lv) * (id === 'm' ? .85 : .6)), g = 30 + q.lv * 11;","const x = questXp(save.lv, q.lv, q.sh || .16), g = 24 + q.lv * 6;"),
("else if (MAIN[save.q].a !== ac) banner(ACTS[MAIN[save.q].a], `الفصل ${MAIN[save.q].a + 1}`);","else if (MAIN[save.q].a !== ac) { const n = MAIN[save.q].a; setTimeout(() => chapter(n), 1400); }"),
("toast(`أُنجزت: ${q.t}  +${x} خبرة  +${g} بريق`, 3600); sfx.quest(); };","toast(`${id === 'm' ? 'أُنجزت' : 'أُنجزت مهمّةٌ جانبيّة'}: ${q.t}  +${x} خبرة  +${g} بريق`, 3600); sfx.quest(); fresh1(); };"),
("const m = new T.Mesh(new T.IcosahedronGeometry(.34), gm('#7df0ff'));","const m = new T.Mesh(itG, gm(id === 'm' ? '#7df0ff' : VIO));"),
("const drops = id => {","const itG = new T.IcosahedronGeometry(.34), drops = id => {"),
("const goal = id => { if (pro) return id === 'm' && pro.i === 0 ? pro.c : null; const st = cur(id); if (!st) return null;","const goal = id => { if (pro) return id === 'm' && pro.i === 0 ? pro.c : null; if (rm) return rm.goal(); const st = cur(id); if (!st) { const q = id !== 'm' && qOf(id), n = q && offerable(q) && npcs.find(n => n.id === q.n); return n ? n.p : null; } if (deeds.K[st.k]) return deeds.goal(id, st); if (st.k === 'dive') return gateAt(st);"),
("const run = {}; const stopRun = id => { const r = run[id]; if (!r) return; if (r.m) r.m.forEach(q => G3.remove(q));","const stopRun = id => { const r = run[id]; if (!r) return; deeds.free(r); if (r.m) r.m.forEach(q => G3.remove(q));"),
("if (r) { stopRun(id); save.act[id].c = 0; toast('غادرتَ المكان. ستبدأ الموجات من جديد'); } return; }","if (r) { stopRun(id); save.act[id].c = 0; toast('غادرتَ المكان. ستبدأ الموجات من جديد'); } return; } if (r && r.o && r.o.hp <= 0) { stopRun(id); save.act[id].c = 0; sfx.lose(); return toast('تحطّم الحجر. ابدأ من جديد، وابقَ قريبًا منه', 3600); }"),
("const cp = { x, z, r: rAt(x, z), ks, n: ks.length, lv: qOf(id).lv, tmp: id, on: true, t: 0 }; run[id] = r = { cp };","const cp = { x, z, r: st.star ? 'star' : rAt(x, z), ks, n: ks.length, lv: lvOf(id), tmp: id, on: true, t: 0 }; const old = keepO[id]; run[id] = r = { cp }; if (st.def) { r.o = old && old.hp > 0 ? old : deeds.stone(x + 5, z + 5, id === 'm' ? '#ffd98a' : VIO); r.o.hp = Math.min(100, r.o.hp + 25); keepO[id] = null; }"),
("{ delete run[id]; hero.hp = Math.min(100, hero.hp + 18); hero.en = 100; count(id, 1); } };","{ const o = r.o; delete run[id]; hero.hp = Math.min(100, hero.hp + 10); hero.en = Math.min(100, hero.en + 35); const n = save.act[id].s; count(id, 1); if (o) { if (save.act[id] && save.act[id].s === n && cur(id) === st) keepO[id] = o; else G3.remove(o.g); } } }, keepO = {};"),
# rings in the sky once he can fly, and a fair clock
("(i % 3 === 2 ? (know('fly') ? 7 : 3) : 1.7), z]); } return l; }","(know('fly') ? 5 + 5 * Math.sin(i * .9) + (i % 3) * 1.6 : i % 3 === 2 ? 3 : 1.7), z]); } return l; }, clockOf = l => { let d = 0; for (let i = 1; i < l.length; i++) d += Math.hypot(l[i][0] - l[i - 1][0], l[i][2] - l[i - 1][2]); return Math.round(d / (know('fly') ? 15.5 : 8.4) + 6); }"),
("r = run[id] = { p: ringAt(st), i: -1, left: st.t, m:","const P = ringAt(st); r = run[id] = { p: P, T: clockOf(P), i: -1, left: clockOf(P), m:"),
("gm('#ffd35c')), new T.Mesh(rgG, gm('#6ff0dc'))] }","gm(id === 'm' ? GOLD : VIO)), new T.Mesh(rgG, gm('#eaf6ff'))] }"),
("{ r.i = -1; r.left = st.t; E.say('نفد الوقت', 1200);","{ r.i = -1; r.left = r.T; E.say('نفد الوقت', 1200);"),
("(id === 'm' && save.lv < q.lv - 2 ? ` (الأنسب: المستوى ${q.lv})` : '')","(id === 'm' && save.lv < q.lv - 2 ? ` (الأنسب: المستوى ${q.lv})` : '')"),
# people
("const offer = n => SIDE.find(s => s.n === n.id && save.q >= s.need && !save.act[s.id] && !save.done.includes(s.id));","const offerable = s => save.q >= s.need && !save.act[s.id] && !save.done.includes(s.id), offer = n => SIDE.find(s => s.n === n.id && offerable(s));"),
("save.tr = s.id; toast('مهمّة جانبيّة: ' + s.t); store(); }, n);","save.tr = s.id; banner(s.t, 'مهمّة جانبيّة'); sfx.quest(); store(); }, n);"),
("const x = Math.round(toNext(save.lv) * .35), g = 25 + save.lv * 9;","const x = Math.round(toNext(save.lv) * .12), g = 20 + save.lv * 5;"),
("const r = Object.keys(REG).filter(k => REG[k].lv <= save.lv + 2)","if (foes) return; const r = Object.keys(REG).filter(k => REG[k].lv <= save.lv + 2)"),
("lv: clamp(.12 + q.lv / 30 * .72, .1, .9), pow: clamp(Math.pow((5 + save.lv) / (5 + q.lv), .9), .6, 1.6) }","lv: clamp(.16 + q.lv / 66 * .74, .1, .95), pow: clamp(Math.pow((5 + save.lv) / (5 + q.lv), .8), .72, 1.32), tough: 1.2 + Math.min(.5, q.lv * .008) }"),
("const progress = () => { if (busy || dead || pro || rf || co && !co.host) return;","const progress = () => { if (busy || dead || pro || rf || rm || co && !co.host) return;"),
("const findNear = () => { near = null; if (pro || rf) return;","const findNear = () => { near = null; if (pro || rf || dead) return;"),
("near = { l, f }; } }; for (const n of npcs) if (n.m) t(","near = { l, f }; } }; if (rm) return foes ? null : rm.near(t); for (const n of npcs) if (n.m && !n.hide) t("),
("const g = 35 + save.lv * 9; save.gl += g;","const g = 25 + save.lv * 5; save.gl += g;"),
("gain(20 + save.lv * 6); toast(`صندوق:","gain(Math.round(toNext(save.lv) * .05)); toast(`صندوق:"),
("capped() ? 'اكسر الختم' : 'استرح عند المشكاة'","capped() && ripe() ? 'اكسر الختم' : 'استرح عند المشكاة'"),
("const n = !save.sh.includes(s.i); if (!n && capped()) return breakSeal(s);","const n = !save.sh.includes(s.i); if (foes) return toast('لا راحة والوحوش حولك'); if (!n && capped() && ripe()) return breakSeal(s);"),
("t(goal(id), 'واجه ' + CH[st.e].n, () => duel(id, st), 8); } };","t(goal(id), 'واجه ' + CH[st.e].n, () => duel(id, st), 8); if (st && st.k === 'dive' && !foes) t(gateAt(st), 'ادخل الذكرى', () => dive(id, st), 6); } };"),
])
print('ok6')
