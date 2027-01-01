from ed4 import ed
P='/home/claude/g3/rpg.js'
s=open(P).read()
i=s.index("      else { f.air += dt; mo.top = Math.max(mo.top || 0, f.p.y); mo.brk = mo.piv = 0; const held = B.chg"); j=s.index("    else { f.run = 0; f.auraK = null; sprint = 0; mo.brk = mo.piv = 0;",i)
new="""      else { f.air += dt; mo.brk = mo.piv = 0; const held = B.chg; let s = 0; f.run = 0;
        if (!wing.on && held && know('fly') && f.air > .26 && f.v.y < 6.5 && stam > 8 && !rm) { wing.start(f, f.air < .7, cc.c); if (!save.fl) { save.fl = 1; note({ k: 'أنت تطير!', n: 'العصا توجّهك حيث تنظر', s: 'انظر إلى أعلى لتصعد وإلى أسفل لتنقضّ. «اندفاع» للسرعة، و«هبوط» لتنزل، وضغطتان على القفز تُنهيان الطيران.', ic: 'fly', c: '#9fe8ff', now: 1 }); } }
        if (wing.on) { fly = true; mo.top = f.p.y; const wd = know('wind'), o = wing.step(f, dt, { m, x: wx / (m || 1), z: wz / (m || 1), fw: -mv.y / (m || 1), pitch, up: held, down: B.grd, fast: mo.bst && B.dodge, stam, col: cc.c, top: (1 + f.form * .05) * (wd ? 1.2 : 1), thrift: (1 - save.rk * .06) * (wd ? .6 : 1) }, ground); stam = Math.max(0, stam - o.use * dt); if (stam <= 0 && !wing.tired) { wing.tired = true; toast('خارت قواك. ستنزلق حتّى تهبط'); } s = o.S; mo.sp = s; lx = o.lx; lz = o.lz;
          const h = Math.hypot(wing.d.x, wing.d.z), aimed = foes && tgt && tgt.st !== 'die' && s < 5; if (h > .15 || aimed) { const w = aimed ? Math.atan2(tgt.p.x - f.p.x, tgt.p.z - f.p.z) : Math.atan2(wing.d.x, wing.d.z); mo.hd += wrap(w - mo.hd) * (1 - Math.exp(-dt * 12)); f.dir.set(Math.sin(mo.hd), 0, Math.cos(mo.hd)); }
          f.clip = f.st === 'shot' ? null : wing.tired ? 'glide' : o.clip; f.ct = null; f.auraK = s > 21 ? .85 : .32; if (mo.ab > 0) melee(); }
        else { mo.top = Math.max(mo.top || 0, f.p.y); f.v.y -= (f.v.y > 2 ? held ? 23 : 42 : f.v.y > -2 ? 19 : 33) * dt; f.v.y = Math.max(f.v.y, -34); const top = Math.max(7.6, Math.min(13, mo.sp)), k = m > .05 ? 20 * dt : 5 * dt; const tx = wx * top - f.v.x, tz = wz * top - f.v.z, q = Math.hypot(tx, tz) || 1; if (m > .05 || q < 3) { f.v.x += tx / q * Math.min(q, k); f.v.z += tz / q * Math.min(q, k); }
          s = Math.hypot(f.v.x, f.v.z); mo.sp = s; if (s > .8 && m > .05) { const df = wrap(Math.atan2(f.v.x, f.v.z) - mo.hd), dh = clamp(df, -8 * dt, 8 * dt); mo.hd += dh; lz = clamp(-dh / dt * .05, -.5, .5); f.dir.set(Math.sin(mo.hd), 0, Math.cos(mo.hd)); } f.clip = f.st === 'shot' ? null : f.jc && f.air < (f.jc === 'jump2' ? .8 : 1.1) ? f.jc : 'fall'; f.ct = f.clip === 'fall' ? null : f.air; f.auraK = null; if (mo.ab > 0) melee(); if (mo.jb > 0 && mo.co > 0) jump(); } } }
"""
s=s[:i]+new+s[j:]
open(P,'w').write(s)
ed(P,[
("const jump = () => { const f = hero;","const jump = () => { const f = hero; if (wing.on) { const n = clock.value; if (n - (mo.tp || -9) < .3 && f.st === 'idle') { wing.stop(); f.air = 1.2; f.jc = null; } mo.tp = n; return; }"),
("    else { f.run = 0; f.auraK = null; sprint = 0; mo.brk = mo.piv = 0;","    else { f.run = 0; f.auraK = null; sprint = 0; mo.brk = mo.piv = 0; if (wing.on) { wing.S = Math.min(wing.S, 4); wing.vy = 0; wing.d.copy(f.dir); if (f.st !== 'dive') fly = true; mo.top = f.p.y; }"),
("mo.sp = 0; if (!f.gr) f.v.y -= 24 * dt; if (f.t > .30) E.set(f, 'idle'); }","mo.sp = 0; if (!f.gr) { if (wing.on) f.v.y *= k; else f.v.y -= 24 * dt; } if (f.t > .30) E.set(f, 'idle'); }"),
("const fl = floor(f.p.x, f.p.z); if (f.p.y <= fl || was &&","const fl = floor(f.p.x, f.p.z); if (wing.on && f.p.y <= fl + .02 && f.st !== 'dive' && !B.grd && !wing.tired && vy > -8) { f.p.y = fl + .5; if (wing.d.y < .08) { wing.d.y = .08; wing.d.normalize(); } } if (f.p.y <= fl || was &&"),
("if (f.v.y < 0) f.v.y = 0; if (!was) { land1(f, vy); mo.top = fl; }","if (f.v.y < 0) f.v.y = 0; if (wing.on) { const s = wing.S; wing.stop(); mo.sp = Math.min(12, s); if (s > 8 && m > .4) mo.run2 = 1; } if (!was) { land1(f, vy); mo.top = fl; }"),
("  const wakeNow = (i, then) => { const f = hero, S = E.stage(); if (S.on) return; still(f);","  const wakeNow = (i, then) => { const f = hero, S = E.stage(); if (S.on) return; wing.stop(); still(f);"),
("const put = (x, z) => {","const put = (x, z) => { wing.stop();"),
# camera follows the flight
("else if (E.cfg.ac && sp > 1.2 && Math.abs(E.mv.x) > .12)","else if (wing.on && wing.S > 4) { const h = Math.hypot(wing.d.x, wing.d.z); if (h > .2) { const w = Math.atan2(-wing.d.x, -wing.d.z), q = Math.atan2(Math.sin(w - yT), Math.cos(w - yT)), fw = Math.hypot(E.mv.x, E.mv.y) < .1 || E.mv.y < .2 ? 1 : .15; yT += q * (1 - Math.exp(-dt * (.6 + wing.S * .045) * fw * (E.cfg.ac ? 1 : .3))); } } else if (E.cfg.ac && sp > 1.2 && Math.abs(E.mv.x) > .12)"),
("if (sp > 6 && dragT < -1.5) pT += ((hero.gr ? .20 : .30) - pT) * dt * .5; }","if (sp > 6 && dragT < -1.5 && !wing.on) pT += ((hero.gr ? .20 : .30) - pT) * dt * .5; else if (wing.on && dragT < -2.4 && wing.S > 6 && foes === 0) pT += (.17 - pT) * dt * .35; }"),
("(hero.gr ? 4.9 + Math.min(12, sp) * .13 : 6.6)","(wing.on ? 6.0 + Math.min(40, wing.S) * .115 : hero.gr ? 4.9 + Math.min(12, sp) * .13 : 6.4)"),
("(1 - Math.exp(-dt * (hero.gr ? 15 : 6.5)));","(1 - Math.exp(-dt * (hero.gr ? 15 : wing.on ? 11 : 6.5)));"),
("fov = 50 + clamp(sp - 8, 0, 8) * 1.35 +","fov = 50 + (wing.on ? clamp(wing.S - 7, 0, 30) * .62 : clamp(sp - 8, 0, 8) * 1.35) +"),
("E.shake(); cam.lookAt(camL); E.rolled();","E.shake(); cam.lookAt(camL); E.rolled(); if (!wing.on) wing.cam *= Math.exp(-dt * 5); if (!busy && Math.abs(wing.cam) > .001) cam.rotateZ(wing.cam);"),
# a friend sees the lean too
("r3(f.aim.x), r3(f.aim.y), r3(f.aim.z)] }, true); }","r3(f.aim.x), r3(f.aim.y), r3(f.aim.z), r3(f.m.lean.x), r3(f.m.lean.y)] }, true); }"),
("g.aim.set(d[18] || 1, d[19] || 0, d[20] || 0); }","g.aim.set(d[18] || 1, d[19] || 0, d[20] || 0); co.lx = +d[21] || 0; co.lz = +d[22] || 0; }"),
("g.m.dim = .42; if (g.p.distanceToSquared(cam.position) < 25600)","g.m.dim = .42; g.m.tilt(co.lx || 0, co.lz || 0, dt); if (g.p.distanceToSquared(cam.position) < 25600)"),
("const wrap = v => Math.atan2(Math.sin(v), Math.cos(v)), ground =","const ground ="),
("  const free = f => f.st === 'idle'","  const wrap = v => Math.atan2(Math.sin(v), Math.cos(v)), CDB = 13;\n  const free = f => f.st === 'idle'"),
("let foes_","let foes_") if False else ("  const heroStepWrap = dt => {","  let foe0 = 0, rm = null; // how many were awake a moment ago; the memory he walks in, when there is one\n  const heroStepWrap = dt => { foe0 = foes;"),
("  const tick = (dt, active) => {","  const tick = (dt, active) => {"),
])
s=open(P).read()
# foes is reset before the wrap: remember it first
s=s.replace("foes = 0; heroStepWrap(dt); };","foe0 = foes; foes = 0; heroStepWrap(dt); };").replace("const heroStepWrap = dt => { foe0 = foes; const zk","const heroStepWrap = dt => { const zk")
# the declarations must come before their first use
s=s.replace("  let foe0 = 0, rm = null; // how many were awake a moment ago; the memory he walks in, when there is one\n","")
s=s.replace("  const lods = [], mobs = [],","  let foe0 = 0, rm = null; // how many were awake a moment ago; the memory he walks in, when there is one\n  const lods = [], mobs = [],",1)
open(P,'w').write(s); print('ok4')
