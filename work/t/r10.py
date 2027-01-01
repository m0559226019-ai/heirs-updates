import sys;sys.path.insert(0,'/home/claude')
from ed4 import ed
P='/home/claude/g3/rpg.js';Q='/home/claude/g3/game.js'
ed(P,[("s2: () => cast(save.eq[1]),","s2: () => cast(save.eq[1]), s3: () => cast(pro ? null : save.rl),"),
("cp = { x: s[1], z: s[3], r, ks: [k], n: el ? 4 : 1, lv, tmp: 'co', on: true, t: 0, ...(beast ? { beast, nm: nm || '' } : {}) };","cp = { x: s[1], z: s[3], r, ks: [k], n: el ? 4 : 1, lv, tmp: 'co', on: true, t: 0, ...(beast ? { beast, nm: nm || '', wb: LORDS[beast] ? 1 : 0 } : {}) };")])
s=open(Q,encoding='utf8').read()
ed(Q,[
("const skillD = (f, id, far) => {","""// in a duel the lords' arts strike the one who stands across
const relD = f => { const o = foe(f), at1 = p => Math.hypot(o.p.x - p.x, o.p.z - p.z), dir1 = p => { c2b.set(o.p.x - p.x, 0, o.p.z - p.z); return c2b.lengthSq() < .01 ? c2b.copy(f.dir) : c2b.normalize(); }; return {
  face(g, r) { f.aim.copy(o.p).sub(f.p).setY(0).normalize(); f.dir.copy(f.aim); return f.p.distanceTo(o.p) < r ? o : null; },
  area(p, r, dm, q = {}) { if (at1(p) > r + .9 || Math.abs(o.p.y - p.y) > 9) return; if (q.once) { if (f.hit) return; f.hit = 1; } const d = dir1(p), hv = !!(q.heavy || q.once), kb = (q.kb ?? 6) * (hv ? 1.5 : .3), v = V(d.x * kb, hv ? (q.up ?? 6) * 1.2 : 0, d.z * kb); f.combo = 1; hurt(o, dm * 1.05, v, hv, !!q.soft); if (q.hold && o.hp > 0) o.sz = 1.1; },
  pull(p, r, s) { if (at1(p) < r && at1(p) > 1.4 && o.st !== 'cine' && o.inv <= 0) { const d = dir1(p); o.v.x -= d.x * s * .35; o.v.z -= d.z * s * .35; } }, near: (p, r) => at1(p) < r ? [o] : [], guard(g, t) { f.sh = 16; f.sht = Math.min(7, t); }, heal(g, n) { f.hp = Math.min(100, f.hp + n * .35); }, open: () => f.sht > 0 && f.sh > 0,
  bullet(g, p, v, r, home, col, dm) { const q = fire(f, { r, dmg: dm * .82, home: 2.2 }); if (q) { q.p.copy(p); q.v.copy(v).multiplyScalar(1.3); } }, walk(g, s) { b.copy(o.p).sub(f.p).setY(0); if (b.lengthSq() > 3) b.normalize().multiplyScalar(s); else b.set(0, 0, 0); f.v.x = b.x; f.v.z = b.z; } }; };
const addRelics = R9 => { for (const id in R9.SK) { const q = R9.SK[id]; SKD[id] = { L: q.L, clip: q.clip, go(f) { if (!f.n) { f.rx = relD(f); f.hit = 0; } if (f.rx) q.go(f, f.rx, 1); } }; } };
const skillD = (f, id, far) => {"""),
("s2: () => fight.eq && fight.eq[1] && skillD(P, fight.eq[1]),","s2: () => fight.eq && fight.eq[1] && skillD(P, slots(fight.eq)[1]), s3: () => slots(fight.eq)[2] && skillD(P, slots(fight.eq)[2]),"),
("s1: () => fight.eq && fight.eq[0] && skillD(P, fight.eq[0]),","s1: () => slots(fight.eq)[0] && skillD(P, slots(fight.eq)[0]),"),
("s2: () => fight.eq && fight.eq[1] && skillD(P, slots(fight.eq)[1]),","s2: () => slots(fight.eq)[1] && skillD(P, slots(fight.eq)[1]),"),
("const act = k => { startAudio();","const slots = l => { const e = l || [], n = e.filter(i => !LAD[i] || !LAD[i].rl), r = e.find(i => LAD[i] && LAD[i].rl); return [n[0], n[1], r]; };\nconst act = k => { startAudio();"),
("$('shot').hidden = $('s1').hidden = $('s2').hidden = false; { const eq = fight && fight.eq || []; for (let i = 0; i < 2; i++) {","$('shot').hidden = $('s1').hidden = $('s2').hidden = $('s3').hidden = false; { const eq = slots(fight && fight.eq); for (let i = 0; i < 3; i++) {"),
(".filter(k => SKD[k]).slice(0, 2)",".filter(k => SKD[k]).slice(0, 3)"),
("'s1', 's2', 'grd', 'ki']","'s1', 's2', 's3', 'grd', 'ki']"),
("Digit2: 's2',","Digit2: 's2', Digit3: 's3',"),
("if (dr) draw(); } };","relics.frame(vd); if (dr && $('mapS').hidden) draw(); } };"),
("stage = makeStage({","relics = makeRelics({ scene, fx, sfx, punch, bam, flash: v => flash = Math.max(flash, v), ground: (x, z) => ground(x, z), title: (t, c) => say(t, 1300) }); { const fc = fx.clear; fx.clear = () => { fc(); relics.clear(); }; } addRelics(relics); stage = makeStage({"),
("world: () => { mode = 'world'; open(''); },","world: () => { mode = 'world'; open(''); }, get relics() { return relics; },"),
("import { NPC, WHO } from './story.js';","import { NPC, WHO } from './story.js';\nimport { makeRelics } from './relic.js';\nlet relics = null;"),
])
