from ed4 import ed
ed('/home/claude/g3/bal.js',[
("const ease = l =>","""// how much of a waking the story counts on at a level: a monster is a match for a hero who wakes now and then, not for one who never does
const along = (l, T) => { for (let i = 1; i < T.length; i++) if (l <= T[i][0]) { const [a, x] = T[i - 1], [b, y] = T[i]; return x + (y - x) * Math.max(0, (l - a) / (b - a)); } return T[T.length - 1][1]; };
export const wakeUp = l => along(l, [[0, 1], [10, 1], [16, 1.26], [22, 1.36], [30, 1.80], [42, 2.40], [55, 2.65], [66, 3.60], [80, 4.0]]), wakeDn = l => along(l, [[0, 1], [10, 1], [22, 1.12], [30, 1.26], [42, 1.46], [55, 1.55], [66, 1.80], [80, 1.9]]);
const ease = l =>"""),
("refAtk(l) * ease(l) * H.hp;","refAtk(l) * ease(l) * wakeUp(l) * H.hp;"),
("refHp(l) * Math.min(1, .62 + l * .035) * H.dm;","refHp(l) * Math.min(1, .62 + l * .035) * wakeDn(l) * H.dm;"),
])
R='/home/claude/g3/rpg.js'
import re
s=open(R).read()
print(re.findall(r"import \{[^}]*\} from './(?:bal|grow|guard)\.js';",s))
ed(R,[
("} from './bal.js';","} from './bal.js';\nimport { WAKE, tier, thrift, powOf, powAt, fmt } from './power.js';"),
("bk ?? (heavy ? 5 : 1.6) * (hero.form ? 1.2 : 1)","bk ?? (heavy ? 5 : 1.6) * (1 + tr() * .12)"),
("gapIn(save.lv, m.lv) / (1 + f.form * .15);","gapIn(save.lv, m.lv) * WAKE[tr()].df;"),
("const power = () => atk(save) * cf().m, mo = {","const tr = () => tier(hero, save.form), power = () => atk(save) * WAKE[tr()].dm * (CH[hero.id].forms[0].m || 1), mo = { ch: 0,"),
("if (!f.form) f.core = Math.min(100, f.core + (heavy ? 1.9 : .95) * k);","if (f.maxForm) f.core = Math.min(100, f.core + (heavy ? 2.6 : 1.3) * k * (f.form ? .55 : 1));"),
# passive charge, held charge, and what a waking burns
("f.en = Math.min(100, f.en + dt * (2.4 + save.up.e * .28));","f.en = Math.min(100, f.en + dt * regen(save) * (foes ? 1 : 2.2));"),
("if (f.form && f.st !== 'cine') { f.core -= dt * 3.3; if (f.core <= 0 && !E.keep) { f.core = 0; f.form = 0; f.m.setForm(0); } }","if (f.form && f.st !== 'cine' && f.st !== 'ki') { const t = tr(), top = Math.max(t, save.form); f.core -= dt * WAKE[t].drain * thrift(t, top) * (foes || pro ? 1 : .45); if (t === 4) f.hp = Math.min(100, f.hp + dt * .9); if (f.core <= 0 && !E.keep) { f.core = 0; calm(0); toast('خمدت النواة. اشحنها لتتحوّل من جديد'); } } if (mo.kq > 0 && (mo.kq -= dt) > 0 && B.ki) gather();"),
("to *= (1 + f.form * .06) *","to *= WAKE[tr()].sp *"),
("top: (1 + f.form * .05) * (wd ? 1.2 : 1)","top: (1 + (WAKE[tr()].sp - 1) * .7) * (wd ? 1.2 : 1)"),
("else if (f.st === 'atk') { const q = f.B, u = f.t / q.hit;","else if (f.st === 'ki') { ki(f, dt, m, wx, wz); }\n      else if (f.st === 'atk') { f.t += dt * (WAKE[tr()].as - 1); const q = f.B, u = f.t / q.hit;"),
("const rc = q.rc || 2.7;","const T1 = tr(), rc = (q.rc || 2.7) * (T1 > 2 ? 1.45 : 1);"),
("(q.wide ? -.4 : q.hv ? .0 : .15)","(q.wide || T1 > 2 ? -.4 : q.hv ? .0 : .15)"),
("if (d < rc + o.r && (x * f.dir.x + z * f.dir.z)","if (o.st !== 'die' && d < rc + o.r && (x * f.dir.x + z * f.dir.z)"),
("{ n++; strikeMob(o, power() * q.dm, x / d, z / d, !!q.hv, cc.c, q); } }","{ n++; strikeMob(o, power() * q.dm, x / d, z / d, !!q.hv, cc.c, q); if (T1) mark(T1, o, !!q.hv); } } if (T1 && n) after1(T1, f, !!q.hv);"),
("f.en = Math.min(100, f.en + 2); fill(!!q.hv);","f.en = Math.min(100, f.en + 3); fill(!!q.hv);"),
("form: () => { const f = hero; if (f.core < 100 || f.form || !f.maxForm || !free(f)) return; wakeNow(f.maxForm); }, ult:","form: () => { const f = hero; for (let i = f.maxForm; i > f.form; i--) if (canWake(i)) return shift(i); }, ki: () => { if (!gather()) mo.kq = .3; }, ult:"),
("  // the scene speaks to a stand-in; the real monster follows it\n","""  /* wakings: any one already earned can be taken at any moment, up or down. Each marks the blows in its own way */
  const need1 = i => WAKE[hero.d.forms.length > 2 ? i : i ? Math.max(1, save.form) : 0].need, canWake = i => { const f = hero; return i !== f.form && i <= f.maxForm && (i < f.form || f.core >= Math.min(60, need1(i))); };
  const calm = i => { const f = hero; f.form = i; f.m.setForm(i); mid(f); fx.shock(a, cf().c, 5, .4); fx.burst(a, cf().c, 24, 7, .35); sfx.vanish(.7); };
  const shift = i => { const f = hero; if (dead || pro || !canWake(i) || !(free(f) || ['atk', 'ki', 'guard', 'dodge'].includes(f.st))) return false; if (i < f.form) { calm(i); E.say(cf().n, 700); return true; } const w = save.wk || 0; f.clip = null; if (!(w & 1 << i) || f.id !== 'shihab' && !(save.wh || []).includes(f.id)) { if (f.id === 'shihab') save.wk = w | 1 << i; else save.wh = [...(save.wh || []), f.id]; f.woke = 0; wakeNow(i); return true; }
    E.set(f, 'cine'); f.to = i; f.hit = 0; f.v.set(0, 0, 0); f.inv = .7; sfx.rise(.4); tell('ev', 'form'); return true; };
  const quick = f => { f.hit = 1; f.form = f.to; f.m.setForm(f.form); const t = tr(), c1 = cf().c, r = 6 + t * 1.6; f.hp = Math.min(100, f.hp + 4); f.en = Math.min(100, f.en + 25); mid(f); E.flash(.35 + t * .06); E.punch(1, c1); E.bam(.4 + t * .14); E.buzz(60 + t * 20); fx.shock(a, '#ffffff', r * .7, .35); fx.shock(a, c1, r * 1.5, .6); fx.ring(b.copy(f.p).setY(f.p.y + .3), c1, r * 1.4, null, .55); fx.burst(a, c1, 40 + t * 22, 14 + t * 2, .5, .8); fx.pillar && fx.pillar(b.copy(f.p), .6 + t * .22, 14 + t * 7, c1, .6 + t * .1); fx.debris(f.p, 6 + t * 5, .7 + t * .12); sfx.boom(.6 + t * .12); E.say(cf().n, 1000); for (const o of [...mobs]) { const x = o.p.x - f.p.x, z = o.p.z - f.p.z, d = Math.hypot(x, z) || 1; if (o.st !== 'die' && d < r + o.r) strikeMob(o, power() * (.8 + t * .3), x / d, z / d, true, c1, { kb: 12 + t * 2 }); } };
  // held: the light is drawn in. It is quick, but the one who gathers stands still and open
  const regen = s => 6 + s.up.e * .55, gather = () => { const f = hero; mo.kq = 0; if (dead || wing.on || !f.gr || !(free(f) || f.st === 'atk' && f.t > f.B.hit) || f.en >= 100 && (f.core >= 100 || !f.maxForm)) return false; E.set(f, 'ki'); f.clip = 'charge'; f.ct = null; f.run = 0; mo.sp = 0; mo.kt = 0; sfx.gather(); return true; };
  const ki = (f, dt, m) => { const k = Math.min(1, f.t * 3); f.v.x = f.v.z = 0; mo.sp = 0; f.clip = 'charge'; f.en = Math.min(100, f.en + dt * (40 + save.up.e * 1.6) * k); if (f.maxForm) f.core = Math.min(100, f.core + dt * 17 * k); E.chargeFx(f, 1); E.bam(.05); if ((mo.kt -= dt) <= 0) { mo.kt = .45; mid(f); fx.shock(a, cf().c, 3.4, .4); E.buzz(12); } if (!E.btn.ki && f.t > .12 || f.en >= 100 && (f.core >= 100 || !f.maxForm)) { f.clip = null; E.set(f, 'idle'); if (f.en >= 100) { mid(f); fx.shock(a, '#ffffff', 4, .3); sfx.ting(1.3); } } else if (mo.ab > 0) { f.clip = null; E.set(f, 'idle'); melee(); } };
  const mark = (t, o, hv) => { if ((t === 1 || t === 4) && o.st !== 'die' && !o.rm) { o.bu = 2.1; o.bd = power() * .11; o.bc = cf().c; } };
  const after1 = (t, f, hv) => { mo.ch++; if (t === 2 && (hv || mo.ch % 3 === 0) && tgt) { const l = mobs.filter(o => o !== tgt && o.st !== 'die' && o.p.distanceToSquared(tgt.p) < 90).sort((x, y) => x.p.distanceToSquared(tgt.p) - y.p.distanceToSquared(tgt.p)).slice(0, 3); a.copy(tgt.p); a.y += tgt.h; for (const o of l) { b.copy(o.p); b.y += o.h; fx.bolt(a.clone(), b.clone(), cf().c, .34, .22); fx.bolt(a.clone(), b.clone(), '#ffffff', .14, .16); const x = o.p.x - tgt.p.x, z = o.p.z - tgt.p.z, d = Math.hypot(x, z) || 1; strikeMob(o, power() * .55, x / d, z / d, false, cf().c, { raw: 1 }); } if (l.length) sfx.thunder && sfx.thunder(.25); }
    if (t > 2 && hv) for (const o of mobs) if (!o.big && o.st !== 'die') { const x = f.p.x + f.dir.x * 2 - o.p.x, z = f.p.z + f.dir.z * 2 - o.p.z, d = Math.hypot(x, z); if (d > 2.5 && d < 11) { o.v.x += x / d * 9; o.v.z += z / d * 9; } } if (t === 4 && hv && tgt) { b.copy(tgt.p); b.y = floor(b.x, b.z) + .4; const p = b.clone(); fx.pillar && fx.pillar(p, .7, 34, cf().c, .45); boom(p, 4.6, .9); } if (t === 4) f.hp = Math.min(100, f.hp + .35); };
  const burnStep = dt => { for (const o of [...mobs]) if (o.bu > 0 && o.st !== 'die') { o.bu -= dt; if ((o.bt = (o.bt || 0) - dt) <= 0) { o.bt = .35; const d = Math.max(1, Math.round(o.bd)); o.hp -= d; o.al = 9; b.copy(o.p); b.y += o.h; num(b, d, 'bn'); fx.flame && fx.flame(b, .7 * Math.min(2, o.sc), o.bc, '#ffd35c', .4, 1.2); if (o.hp <= 0) { o.hp = 1; strikeMob(o, 1, 0, 0, false, o.bc, { raw: 1 }); } } } };
  const power1 = i => powOf(save, i === undefined ? tr() : hero.d.forms.length > 2 ? i : i ? Math.max(1, save.form) : 0), forms1 = () => { const f = hero; return f.d.forms.slice(0, f.maxForm + 1).map((q, i) => { const w = WAKE[f.d.forms.length > 2 ? i : i ? Math.max(1, save.form) : 0]; return { i, n: q.n, c: i ? q.c : '#e9dcc0', x: w.dm, t: w.t, need: i > f.form ? Math.min(60, w.need) : 0, on: i === f.form, ok: i === f.form || canWake(i) }; }); };
  // the scene speaks to a stand-in; the real monster follows it
"""),
("else if (f.st === 'cine') { f.v.set(0, .4, 0); mo.sp = 0; E.chargeFx(f, 1.6); if (f.t > .8 && !f.hit)","else if (f.st === 'cine' && f.to) { f.v.set(0, 0, 0); mo.sp = 0; f.clip = 'ul_wake'; E.chargeFx(f, 1.4); if (f.t > .16 && !f.hit) quick(f); if (f.t > .46) { f.to = 0; f.clip = null; E.set(f, 'idle'); } }\n      else if (f.st === 'cine') { f.v.set(0, .4, 0); mo.sp = 0; E.chargeFx(f, 1.6); if (f.t > .8 && !f.hit)"),
# known bugs
("banner(ACTS[0], 'الفصل 1')","chapter(0)"),
("anew() { save = Object.assign(fresh(), { sv: 2,","anew() { save = Object.assign(fresh(), { sv: 3,"),
("const o = save.pro; save = Object.assign(fresh(), { sv: 2,","const o = save.pro; save = Object.assign(fresh(), { sv: 3,"),
# screens
("e: s => `الشحن +${(2.4 + s.up.e * .28).toFixed(1)} في الثانية`","e: s => `الشحن +${regen(s).toFixed(1)} في الثانية`"),
("$('form').hidden = !(f.core >= 100 && f.maxForm && !f.form);","E.pill(f, forms1, pro ? 0 : power1());"),
("$('bn').textContent = `${big.nm || big.cp.nm} · ${big.lv}`;","$('bn').textContent = `${big.nm || big.cp.nm} · ${big.lv}`; E.pow('bw', powAt(big.lv, big.big ? 1.25 : .85), 1);"),
("fresh: () => !save.pro && save.q <= 2,","forms: () => forms1(), shift: i => shift(i), powNow: i => power1(i), save: () => save, fresh: () => !save.pro && save.q <= 2,"),
])
s=open(R).read();i=s.index('const tick = ');print(s[i:i+1500])
