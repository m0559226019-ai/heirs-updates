from ed4 import ed
P='/home/claude/g3/game.js'
ed(P,[
("import { MARK, AMBI, limbs, regal } from './forms.js';","import { MARK, AMBI, limbs, regal } from './forms.js';\nimport { makeBubble } from './guard.js';\nimport { HARD, setHard } from './bal.js';"),
("cz: 1, fr: 60 };","cz: 1, fr: 60, hd: 1 };"),
("btn = { hit: false, dodge: false, chg: false };","btn = { hit: false, dodge: false, chg: false, grd: false }; setHard(cfg.hd);"),
("beam: fx.beam(), k: 0, maxForm: 0 }; };","beam: fx.beam(), k: 0, maxForm: 0, bub: makeBubble(scene), str: { n: 0, d: 0, t: 0 }, chase: 0, bc: 0, bmc: 0, gb: 0, dc: 0, sn: 0 }; };"),
("scene.remove(f.beam.G); f.m.dispose(); };","scene.remove(f.beam.G); f.bub.free(); f.m.dispose(); };"),
# --- one on one
("let N = null; // the shared duel, when there is one: each phone rules its own fighter, and blows travel between them",
"""let N = null; // the shared duel, when there is one: each phone rules its own fighter, and blows travel between them
// a string of blows weakens as it grows, and nobody is held for ever: when it has gone on too long the one inside bursts free
const LIMIT = { n: 9, d: 24 }, worn = o => Math.max(.4, 1 - Math.max(0, o.str.n - 2) * .09), clean = o => { o.str.n = o.str.d = o.str.t = 0; foe(o) && (foe(o).chase = 0); };
const burst = (f, free1) => { const o = foe(f); if (!free1) { f.en -= 35; } f.bc = 9; clean(f); f.v.set(0, 0, 0); set(f, 'idle'); f.inv = 1; if (N && f.player) N.tell('bu'); mid(f, a); const c1 = form(f).c; fx.shock(a, '#ffffff', 5, .35); fx.shock(a, c1, 9, .55); fx.burst(a, c1, 60, 18, .45); fx.ring(a, c1, 8, null, .4); punch(1, c1); bam(.5); buzz(40); sfx.boom(.7); if (f.player) say('انفلتَّ!', 700); if (f.p.distanceTo(o.p) < 7 && !(N && !o.player) && ['atk', 'dash', 'idle', 'charge', 'shot', 'guard'].includes(o.st)) { b.copy(o.p).sub(f.p).setY(0).normalize(); o.v.copy(b).multiplyScalar(26); o.v.y = 4; o.hv = 'hurtC'; o.combo = 0; set(o, 'hurt'); o.sl = .5; } };
// the guard in a duel: a blow on it costs charge and a sliver of heart; raised at the last instant it throws the attacker off balance
const guardUp = f => { if (f.gb > 0 || f.en < 5 || mode !== 'play' || !(free(f) || f.st === 'shot' || f.st === 'atk' && f.t > atkT(f)[0] + .04)) return false; const late = time.value - (f.gu || -9) > .55; f.gu = time.value; f.combo = 0; set(f, 'guard'); f.pf = late ? .17 : 0; f.gt = 0; if (f.player) sfx.ting(1.1); return true; };
const block = (f, o, dmg, push, heavy, quiet) => { const d2 = b.copy(push).normalize(); o.bub.hit(-d2.x, -d2.y * .5, -d2.z); mid(o, a); a.addScaledVector(d2, -.9); const col = form(o).c;
  if (!quiet && o.t < o.pf) { fx.ring(a, '#ffffff', 5, c2b.copy(d2), .32); fx.shock(a, '#fff3c8', 4, .3); fx.burst(a, '#fff3c8', 34, 13, .32); sfx.parry(); stop = .13; punch(1, '#fff3c8'); buzz(34); o.en = Math.min(100, o.en + 12); o.inv = .35; if (o.player) say('صدٌّ مثاليّ', 700); if (N) N.tell('pb'); else reel(f, .75, d2); return true; }
  o.en -= quiet ? dmg * 1.5 : dmg * 1.7 + (heavy ? 5 : 1.5); o.hp = Math.max(1, o.hp - dmg * .14); o.gt = .26; o.v.copy(d2).multiplyScalar(heavy ? 11 : 4).setY(0); fx.ring(a, col, heavy ? 4 : 2.2, c2b.copy(d2), .26); fx.burst(a, col, quiet ? 3 : 12, 8, .26); if (!quiet) { sfx.guard(); stop = heavy ? .08 : .04; bam(heavy ? .3 : .12); buzz(16); } f.ul = Math.min(100, f.ul + dmg * .4); if (heavy && f.st === 'atk' && !(N && !f.player)) f.v.addScaledVector(d2, -8);
  if (o.en <= 0) { o.en = 0; o.gb = 3; fx.shock(a, '#ff9a5a', 6, .5); fx.burst(a, col, 70, 15, .45); sfx.crack(); punch(1.1, '#ff9a5a'); bam(.6); say(o.player ? 'انكسر درعك!' : 'انكسر درعه!', 900); reel(o, 1.15, d2); } return true; };
const reel = (f, t, d2) => { f.combo = 0; f.v.copy(d2).multiplyScalar(f === foe(f) ? 0 : 7).setY(1); set(f, 'stag'); f.sl = t; };"""),
("  if (!far) dmg *= form(f).m / (1 + o.form * .1) * (N ? 1 : o.player ? (.5 + lv * .65) / (fight.pow || 1) : fight.pow || 1); if (N && !far) N.tell(",
 "  if (!far) dmg *= form(f).m / (1 + o.form * .1) / (fight.tough || 1.1) * (N ? 1 : o.player ? (.5 + lv * .65) * HK() / (fight.pow || 1) : fight.pow || 1); if (N && !far) N.tell("),
("heavy ? 1 : 0, quiet ? 1 : 0]); o.hp = Math.max(N && !o.player ? .5 : 0, o.hp - dmg);",
 "heavy ? 1 : 0, quiet ? 1 : 0]); if (o.st === 'guard') return block(f, o, dmg, kick, heavy, quiet); dmg *= worn(o); if (!quiet) o.str.n++; o.str.d += dmg; o.str.t = 0; o.hp = Math.max(N && !o.player ? .5 : 0, o.hp - dmg);"),
("  if (o.hp <= 0) { if (N) N.tell('k'); ko(f, o); }\n  return true; };",
 "  o.sl = Math.max(.2, (f.st === 'shot' || quiet ? .2 : .38) - o.str.n * .018); if (o.hp <= 0) { if (N) N.tell('k'); ko(f, o); } else if ((o.str.n >= LIMIT.n || o.str.d >= LIMIT.d) && !(N && !o.player)) o.out = heavy ? .3 : .12;\n  return true; };\nconst HK = () => [.75, 1, 1.25, 1.5][cfg.hd] || 1;"),
("const melee = f => { const o = foe(f); if (o.st === 'fly' && o.t > .1 && o.t < .7 && o.hp > 0 && ['idle', 'charge', 'atk'].includes(f.st) && f.en >= 10 && f.p.distanceTo(o.p) > 3) { f.en -= 10;",
 "const melee = f => { const o = foe(f); if (o.st === 'fly' && o.t > .1 && o.t < .7 && o.hp > 0 && ['idle', 'charge', 'atk'].includes(f.st) && f.en >= 14 && f.chase < (f.form ? 2 : 1) && f.p.distanceTo(o.p) > 3) { f.en -= 14; f.chase++;"),
("sfx.swing(); } else { set(f, 'dash'); sfx.dash();","sfx.swing(); } else { if (f.dc > 0 || f.en < 4) return; f.en -= 4; f.dc = .9; set(f, 'dash'); sfx.dash();"),
("const shoot = f => { if (!(free(f) || f.st === 'shot' && f.t > .13) || f.en < 6) return; f.en -= 6;","const shoot = f => { if (!(free(f) || f.st === 'shot' && f.t > .15) || f.en < 7 || f.sn >= 5) return; f.en -= 7; f.sn++; f.sr = .7;"),
("{ f, t: 0, r: .2, dmg: 2.2, home: 0,","{ f, t: 0, r: .2, dmg: 1.4, home: 0,"),
("const dodge = f => { if (['cine', 'beam', 'fly', 'dash'].includes(f.st) || mode !== 'play') return; const k = f.st === 'hurt' ? 24 : 12;","const dodge = f => { if (['cine', 'beam', 'dash', 'stag', 'guard'].includes(f.st) || f.st === 'fly' && f.t < .22 || mode !== 'play') return; const k = ['hurt', 'fly'].includes(f.st) ? 24 : 12;"),
("f.inv = .4; f.combo = 0; set(f, 'idle'); sfx.blink(); };","f.inv = .4; f.combo = 0; if (f.str.n) clean(f); set(f, 'idle'); sfx.blink(); };"),
("if (!free(f) || f.en < 45) return; f.en -= 45; set(f, 'beamup');","if (!free(f) || f.en < 45 || f.bmc > 0) return; f.en -= 45; f.bmc = 7; set(f, 'beamup');"),
("free(o) && o.en >= 45 && R() < .55)","free(o) && o.en >= 45 && o.bmc <= 0 && R() < .55)"),
("const share1 = (f, o, k) => { const lv = fight.lv, d = k * form(f).m / (1 + o.form * .1) * (N ? 1 : o.player ? (.5 + lv * .65) / (fight.pow || 1) : fight.pow || 1);","const share1 = (f, o, k) => { const lv = fight.lv, d = k * form(f).m / (1 + o.form * .1) / (fight.tough || 1.1) * (o.gk || 1) * (N ? 1 : o.player ? (.5 + lv * .65) * HK() / (fight.pow || 1) : fight.pow || 1);"),
("if (N && !far) N.tell('u'); f.ul = 0; calmDown(f, o);","if (N && !far) N.tell('u'); f.ul = 0; o.gk = o.st === 'guard' ? .55 : 1; clean(f); clean(o); calmDown(f, o);"),
# stepping a fighter
("  const o = foe(f), fm = form(f); f.t += dt; f.ab = (f.ab || 0) - dt;",
 "  const o = foe(f), fm = form(f); f.t += dt; f.ab = (f.ab || 0) - dt; f.bc -= dt; f.bmc -= dt; f.gb -= dt; f.dc -= dt; if ((f.sr = (f.sr || 0) - dt) <= 0) f.sn = 0; if (['hurt', 'fly', 'stag'].includes(f.st)) f.str.t = 0; else if (f.str.n && (f.str.t += dt) > .45) clean(f); if (f.out > 0 && (f.out -= dt) <= 0) { f.out = 0; if (['hurt', 'fly'].includes(f.st) && f.hp > 0 && mode === 'play') burst(f, 1); }"),
("  } else if (f.st === 'dash') {",
 "  } else if (f.st === 'guard') { f.en -= dt * 8; f.hp = Math.max(1, f.hp - dt * .4); f.gt -= dt; const i = f.player ? mv : f.mv, rt = c.crossVectors(f.dir, UP), k = Math.min(1, dt * 8); f.v.x += ((rt.x * i.x - f.dir.x * i.y) * 2.6 - f.v.x) * k; f.v.z += ((rt.z * i.x - f.dir.z * i.y) * 2.6 - f.v.z) * k; f.v.y += (0 - f.v.y) * k; if (f.en <= 0) { f.en = 0; f.gb = 1.8; set(f, 'idle'); } else if (f.player && !btn.grd && f.t > .12) set(f, 'idle'); }\n  else if (f.st === 'stag') { f.v.multiplyScalar(1 - dt * 5); if (f.t > (f.sl || 1.15)) { set(f, 'idle'); f.inv = .25; } }\n  else if (f.st === 'dash') {"),
("hurt(o, h ? 5.5 : 2.4, h ?","hurt(o, h ? 4.8 : 2.1, h ?"),
("else if (f.st === 'hurt') { f.v.multiplyScalar(1 - dt * 6); if (f.t > .38) set(f, 'idle'); }","else if (f.st === 'hurt') { f.v.multiplyScalar(1 - dt * 6); if (f.t > (f.sl || .38)) set(f, 'idle'); }"),
("if (f.t > .95 && f.hp > 0) { f.inv = .7; set(f, 'idle'); } }","if (f.t > .95 && f.hp > 0) { f.inv = .9; set(f, 'idle'); } }"),
("hurt(o, last ? 6 : 1.7,","hurt(o, last ? 5 : 1.35,"),
("{ r: 1.5, dmg: 19, home: 1.5, big: true }","{ r: 1.5, dmg: 15, home: 1.5, big: true }"),
("{ r: .24, dmg: 1.7, home: 4.5 }","{ r: .24, dmg: 1.25, home: 4.5 }"),
])
s=open(P).read()
i=s.index("const brain = dt => {"); j=s.index("const stepShots = dt => {")
s=s[:i]+"""const brain = dt => { const f = B, lv = Math.min(1, fight.lv + [-.12, 0, .1, .2][cfg.hd]), d = dist(), away = ['hurt', 'fly'].includes(f.st); f.ai -= dt;
  if (f.st === 'guard') { f.gw -= dt; if (P.st === 'atk' && d < 4 && f.en > 22) f.gw = Math.max(f.gw, .16); if (f.gw <= 0 || f.en < 10) { set(f, 'idle'); f.ai = .04; if (P.st !== 'guard' && R() < .35 + lv * .5) { f.ab = .1; melee(f); } } return; }
  if (P.st === 'stag' && free(f)) { f.ai = .1; return melee(f); }
  if (f.hp < 45 && f.form < f.maxForm && free(f) && f.hp > 0) return transform(f);
  if (f.ul >= 100 && free(f) && P.st !== 'fly' && P.st !== 'guard' && R() < dt * (.35 + lv)) return finale(f);
  if (f.st === 'atk' && f.t > .2 && f.combo < 4 && d < 2.4 && P.st !== 'guard' && R() < .5 + lv * .5) melee(f);
  if (away && f.str.n >= 4 && f.en > 38 && f.bc <= 0 && R() < dt * (.3 + lv * 2.4)) return burst(f);
  if (f.st === 'hurt' && f.t > .1 && f.en > 30 && R() < dt * (.4 + lv * 2.2)) { dodge(f); f.ai = .15; }
  // it sees a blow coming: guard, or slip behind
  if (free(f) && f.en > 18 && (P.st === 'atk' && P.t < atkT(P)[0] && d < 3.4 || P.st === 'dash' && d < 8) && R() < dt * (1.2 + lv * 11)) { if (R() < .68 && guardUp(f)) { f.gw = .35 + R() * .5; f.mv.x = 0; f.mv.y = 0; return; } if (P.st === 'atk') return dodge(f); }
  if (P.st === 'beam' && free(f) && R() < dt * (.8 + lv * 3)) { if (R() < .5 && f.en > 40 && guardUp(f)) f.gw = 1; else dodge(f); }
  if (f.st === 'charge' && (f.en >= 95 || f.ai < 0 || d < 4)) set(f, 'idle'); if (f.st === 'shot' && f.n > 0 && f.t > .16) { f.n--; shoot(f); }
  if (f.ai > 0 || !free(f)) return; f.ai = (.5 + R() * .9) * (1.25 - lv * .65); f.mv.x = rnd(-1, 1); f.mv.y = d > 14 ? -1 : rnd(-.6, .8); f.lift = R() < .3 ? rnd(-1, 1) : 0; const r = R();
  if (P.st === 'guard' && R() < .55) { if (d < 5) f.mv.y = 1; else if (f.en >= 60 && f.bmc <= 0) return special(f); f.ai = .35 + R() * .4; return; } // no use beating on a raised guard
  if (f.en < 25 && d > 5) { set(f, 'charge'); f.ai = 1.4; } else if (f.en >= 60 && f.bmc <= 0 && r < .24 + lv * .08 && d > 5) special(f); else if (r < .64) melee(f); else if (r < .84) { f.n = 2 + (lv * 3 | 0); shoot(f); } else if (d < 4) dodge(f); };

"""+s[j:]
open(P,'w').write(s)
ed(P,[
# pictures of the new states
("case 'beam': return k + '_fire';","case 'guard': return f.gt > 0 ? 'guardB' : 'guard'; case 'stag': return 'stag'; case 'beam': return k + '_fire';"),
("  if (dt > .001 && m.root.visible) { limbs(","  f.bub.step(f.st === 'guard', f.p, form(f).c, dt, f.d.w > 1.15 ? 1.22 : f.d.w < .9 ? .92 : 1);\n  if (dt > .001 && m.root.visible) { limbs("),
# buttons
("'use', 'eat', 's1', 's2']) { const x = $(k);","'use', 'eat', 's1', 's2', 'grd']) { const x = $(k);"),
("s1() { }, s2() { }, use() { }, eat() { },","grd: () => { if (['hurt', 'fly'].includes(P.st)) { if (P.en >= 35 && P.bc <= 0 && P.t > .08) burst(P); return; } if (!guardUp(P)) P.gq = .25; }, s1() { }, s2() { }, use() { }, eat() { },"),
("Digit2: 's2', KeyO: 'ult' }","Digit2: 's2', KeyO: 'ult', KeyG: 'grd' }"),
("if (e.code === 'KeyJ') btn.hit = false;","if (e.code === 'KeyJ') btn.hit = false; if (e.code === 'KeyG') btn.grd = false;"),
("charging = btn.hit = btn.dodge = btn.chg = false; });","charging = btn.hit = btn.dodge = btn.chg = btn.grd = false; });"),
("if (!charging && P.st === 'charge') set(P, 'idle');","if (!charging && P.st === 'charge') set(P, 'idle'); if ((P.gq = (P.gq || 0) - dt) > 0 && btn.grd && guardUp(P)) P.gq = 0;"),
# what the buttons show
("$('dodge').classList.toggle('off', P.en < 12);","$('dodge').classList.toggle('off', P.en < 12); $('grd').classList.toggle('off', P.en < 5 || P.gb > 0); ring1('beam', P.bmc / 7); ring1('grd', P.gb / 3); { const held = mode === 'play' && ['hurt', 'fly'].includes(P.st) && P.str.n > 2; $('grd').classList.toggle('sos', held && P.en >= 35 && P.bc <= 0); $('dodge').classList.toggle('sos', held && P.en >= 24); } if ($('grdT').textContent !== 'درع') $('grdT').textContent = 'درع'; if ($('dgT').textContent !== 'مراوغة') $('dgT').textContent = 'مراوغة';"),
("const hud = dt => { $('flash')","const ring1 = (id, k) => { const r = Math.round(clamp(k, 0, 1) * 100), e = $(id); if (e.dataset.r !== '' + r) { e.dataset.r = r; e.style.setProperty('--r', r); e.classList.toggle('cd', r > 0); } };\nconst hud = dt => { $('flash')"),
# the net: new states and words
("'beamup', 'beam', 'shot', 'cine'], r2","'beamup', 'beam', 'shot', 'cine', 'guard', 'stag'], r2"),
("    case 'k': if (mode === 'play') { B.hp = 0;","    case 'pb': if (mode === 'play') { b.copy(P.dir).negate(); const d2 = b.clone(); mid(P, a); fx.shock(a, '#fff3c8', 4, .3); sfx.parry(); stop = .1; reel(P, .75, d2); } return;\n    case 'bu': if (mode === 'play') burst(B, 1); return;\n    case 'k': if (mode === 'play') { B.hp = 0;"),
("if (st === 'atk') sfx.swing(); if (st === 'dash')","if (st === 'atk') sfx.swing(); if (st === 'guard') { f.pf = 0; f.gt = 0; } if (st === 'stag') { f.sl = 1.15; sfx.crack(); } if (st === 'dash')"),
# the friend's own machine keeps count of his guard: here a blow on it only shows
("const block = (f, o, dmg, push, heavy, quiet) => {","const block = (f, o, dmg, push, heavy, quiet) => { if (N && !o.player) { const d3 = b.copy(push).normalize(); o.bub.hit(-d3.x, -d3.y * .5, -d3.z); mid(o, a); a.addScaledVector(d3, -.9); o.gt = .26; fx.ring(a, form(o).c, heavy ? 4 : 2.2, c2b.copy(d3), .26); if (!quiet) { sfx.guard(); stop = heavy ? .07 : .03; } return true; }"),
("fight = { p: S.hero, e: S.foe, a: S.ar, lv: .5, mf: 9, ef: 1, mu: 'duel' };","fight = { p: S.hero, e: S.foe, a: S.ar, lv: .5, mf: 9, ef: 1, mu: 'duel', tough: 1.15 };"),
("const s = new T.Sprite(new T.SpriteMaterial({ color: '#24102c', depthTest: false }));","const bb = makeBubble(g); bb.m.visible = true; bb.m.frustumCulled = true; const s = new T.Sprite(new T.SpriteMaterial({ color: '#24102c', depthTest: false }));"),
("H3('التحكّم'), choice('عصا الحركة'","H3('الصعوبة'), choice('قوّة الوحوش والخصوم', 'hd', HARD.map((h, i) => [i, h.n]), v => setHard(v)), H3('التحكّم'), choice('عصا الحركة'"),
])
print('ok')
