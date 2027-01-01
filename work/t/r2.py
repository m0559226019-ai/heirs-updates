from ed4 import ed
P='/home/claude/g3/rpg.js'
ed(P,[
# helpers
("  /* monsters */\n","  /* monsters */\n  const tagM = {}, tale = () => MAIN[Math.min(save.q, MAIN.length - 1)].lv, wild = cp => Math.max(cp.lv, Math.min(tale(), save.lv + 2) - 2 + ((cp.x * 13 + cp.z * 7 | 0) & 3)), ripe = () => save.q >= MAIN.length || tale() >= RANKS[save.rk].cap, dates = () => 5 + save.rk;\n  const label = (t, col) => { const q = document.createElement('canvas'); q.width = 256; q.height = 72; const x = q.getContext('2d'); x.font = '800 40px Cairo, Tahoma, sans-serif'; x.textAlign = 'center'; x.lineWidth = 9; x.lineJoin = 'round'; x.strokeStyle = '#160c22'; x.strokeText(t, 128, 50); x.fillStyle = col; x.fillText(t, 128, 50); const u = new T.CanvasTexture(q); u.colorSpace = T.SRGBColorSpace; return new T.SpriteMaterial({ map: u, depthTest: false, transparent: true }); };\n"),
("if (save.sh.length === 0) save.sh = [0]; makeNests(); lit();","for (const k in MODS) tagM[k] = label(MODS[k].n, MODS[k].c); if (save.sh.length === 0) save.sh = [0]; makeNests(); lit();"),
# a hit on the hero: level gap, guard, and no more free pushes
("const d = mobDm(m.lv) * m.d.dm * mul * (m.big ? 1.25 : 1) / (1 + f.form * .15); {",
 "const d = mobDm(m.lv) * m.d.dm * mul * (m.big ? 1.12 : m.el ? 1.2 : 1) * gapIn(save.lv, m.lv) / (1 + f.form * .15); if (f.st === 'guard' && onGuard(m, d / hpMax(save) * 100, x, z)) return; if (m.md === 'leech' && m.hp) m.hp = Math.min(m.mx, m.hp + m.mx * .10); {"),
("f.ul = Math.min(100, f.ul + 3); mid(f); num(a, Math.round(d), 'me');","if (mo.ulc <= 0) f.ul = Math.min(100, f.ul + 1.5); mid(f); num(a, Math.round(d), 'me');"),
("f.inv = .55; if (f.st !== 'beam'","f.inv = .5; mo.fall = 0; if (f.st !== 'beam'"),
("rvT = performance.now() + 24e4;","rvT = performance.now() + 48e4;"),
("f.en = Math.min(100, f.en + 18); E.say('مراوغة مثالية', 700);","f.en = Math.min(100, f.en + 10); E.say('مراوغة مثالية', 700);"),
("f.pd = 1; slowT = 1.1;","f.pd = 1; slowT = .85;"),
# monsters think
("const f = vic = prey(m); m.t += dt; m.fl = Math.max(0, m.fl - dt * 6); m.al -= dt;","const f = vic = prey(m); m.t += dt; m.ar -= dt; m.fl = Math.max(0, m.fl - dt * 6); m.al -= dt;"),
("reach = m.d.rng + (m.big ? m.r * 1.5 + 1 : (m.sc - 1) * 1.5), fl =","reach = m.d.rng + (m.big ? m.r * 1.5 + 1 : (m.sc - 1) * 1.5), quick = m.md === 'swift' ? 1.3 : 1, crowd = foe0 > 4 || save.lv > 22 ? 2 : 1, fl ="),
("w = m.d.w * (m.big ? 1.25 : 1), reach","w = m.d.w * (m.big ? 1.25 : m.ch ? .62 : m.md === 'swift' ? .8 : 1), reach"),
("s = m.d.sp * (m.big ? 1.15 : 1) * (m.st2 ? 1.25 : 1); if (d > want)","s = m.d.sp * (m.big ? 1.15 : 1) * (m.st2 ? 1.25 : 1) * quick; if (d > want)"),
("(o.st === 'wind' || o.st === 'strike')).length > 1) m.cd = m.t + rnd(.25, .6);","(o.st === 'wind' || o.st === 'strike')).length > crowd) m.cd = m.t + rnd(.2, .5);"),
("m.st = 'wind'; m.t = 0; m.hit = 0; m.atk = m.d.k; if (m.big) {","m.st = 'wind'; m.t = 0; m.hit = 0; m.ch = 0; m.s0 = null; m.atk = m.d.k; if (!m.big && ALT[m.k]) { const l = ALT[m.k].filter(q => m.lv >= q[1]); if (l.length && R() < .34 && (d > 3 || m.k === 'golem')) m.atk = l[R() * l.length | 0][0]; } if (m.big) {"),
("m.atk === 'nova' ? 12 : m.atk === 'leap' ? 6.5 : 0;","m.atk === 'nova' ? 12 : m.atk === 'leap' ? (m.big ? 6.5 : 2.9 * m.sc) : 0;"),
("face = m.t < w * .75; m.v.x *= .85; m.v.z *= .85;","face = m.t < w * .75; m.v.x *= .85; m.v.z *= .85; if (m.atk === 'leap' && !m.big) { const u = clamp((m.t / w - .3) / .7, 0, 1); m.s0 = m.s0 || m.p.clone(); m.p.lerpVectors(m.s0, m.w, u); m.p.y = floor(m.p.x, m.p.z) + Math.sin(u * Math.PI) * 3.2; m.v.set(0, 0, 0); }"),
("if (q === 'rain') { const n = m.st2 ? 9 : 6;","if (q === 'rain') { const n = m.big ? m.st2 ? 9 : 6 : 2 + (m.lv > 40);"),
("if (q === 'quake') { hazard(m, m.p.x, m.p.z, m.st2 ? 24 : 18, m.st2 ? 1.1 : 1.35, 1);","if (q === 'quake') { hazard(m, m.p.x, m.p.z, !m.big ? 10 : m.st2 ? 24 : 18, !m.big ? .85 : m.st2 ? 1.1 : 1.35, 1);"),
("fx.debris(b, 20, 1.3); E.bam(.6); sfx.crash(); }","fx.debris(b, m.big ? 20 : 8, m.big ? 1.3 : .8); E.bam(m.big ? .6 : .2); sfx.crash(m.big ? 1 : .5); }"),
("const n = m.big ? 9 : 1; for (let i = 0; i < n; i++)","const n = m.big ? 9 : q === 'volley' ? 3 : 1; for (let i = 0; i < n; i++)"),
("m.st = 'chase'; m.t = 0; m.cd = rnd(1, 2.3) * (m.big ? (m.st2 ? .4 : .7) : 1); } }","if (!m.big && !m.ch && m.ar <= 0 && d < 7 && (m.k === 'hound' && m.lv > 7 || m.k === 'rust' && m.lv > 13 || m.k === 'shade' && m.lv > 26 || m.el) && ['lunge', 'blink'].includes(m.atk) && R() < .5) { m.ch = 1; m.st = 'wind'; m.t = 0; m.hit = 0; m.gl = 0; } else { m.ch = 0; m.st = 'chase'; m.t = 0; m.cd = rnd(.7, 1.75) * (m.big ? (m.st2 ? .4 : .7) : m.el ? .75 : 1); } } }"),
("fx.shock(b, '#ff2f4f', 14, .8); sfx.roar(m.cp.beast.length + 1); m.m.rage(); }","fx.shock(b, '#ff2f4f', 14, .8); sfx.roar(m.cp.beast.length + 1); m.m.rage(); help(m); } if (m.big && !m.st3 && m.hp < m.mx * .25) { m.st3 = 1; help(m); }"),
("let foes_","let foes_") if False else ("  const drawMob = (m, t, dt) => {","  // a great beast calls the small ones when it is hurt\n  const help = m => { if (pro || co && !co.host || m.cp.tmp === 'rf' && m.lv < 12) return; const l = FAUNA[m.cp.r].filter(k => has(mobModel(k))), n = m.lv > 24 ? 3 : 2; if (!l.length) return; const cp = { x: m.p.x, z: m.p.z, r: m.cp.r, ks: l, n: 1, lv: Math.max(1, m.lv - 2), tmp: m.cp.tmp || 'help', on: true, t: 0 }; for (let i = 0; i < n; i++) { spawnMob(cp, R() * l.length | 0); const q = mobs.at(-1), an = i / n * 6.28 + R(); q.p.set(m.p.x + Math.cos(an) * 8, 0, m.p.z + Math.sin(an) * 8); q.p.y = floor(q.p.x, q.p.z); q.al = 99; b.copy(q.p); b.y += 1; fx.shock(b, q.d.c, 3, .5); } };\n  const drawMob = (m, t, dt) => {"),
("m.fg.scale.set(w * k, .1, 1); m.fg.center.set(.5 / k, .5); } };","m.fg.scale.set(w * k, .1, 1); m.fg.center.set(.5 / k, .5); } if (m.m.tag) { const v = m.st !== 'die' && m.p.distanceToSquared(hero.p) < 900; m.m.tag.visible = v; if (v) m.m.tag.position.set(m.p.x, m.p.y + m.h * 1.4 + 1.55 * m.sc, m.p.z); } };"),
])
s=open(P).read()
s=s.replace("save.eat = Math.min(12, save.eat + 1)","save.eat = Math.min(dates(), save.eat + 1)").replace("save.eat = Math.min(12, save.eat + 2)","save.eat = Math.min(dates(), save.eat + 2)")
open(P,'w').write(s); print('ok2', s.count('Math.min(12, save.eat'))
