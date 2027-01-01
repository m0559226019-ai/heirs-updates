import sys;sys.path.insert(0,'/home/claude')
from ed4 import ed
ed('/home/claude/g3/rpg.js',[
("push(f.p, .4);","push(f.p, .4); unstick(f, dt, m);"),
("    if (!m.big) { const sp0 = Math.hypot(m.v.x, m.v.z);","""    // a monster that runs and gets nowhere walks through what holds it
    if (m.st === 'chase' && m.mv === 1 && !m.big) { m.ks = (m.ks || 0) + dt; if (m.ks > 1.6) { m.ks = 0; if (m.kx0 !== undefined && Math.hypot(m.p.x - m.kx0, m.p.z - m.kz0) < .5) m.gh2 = 1.4; m.kx0 = m.p.x; m.kz0 = m.p.z; } } else { m.ks = 0; m.kx0 = undefined; } if (m.gh2 > 0) { m.gh2 -= dt; m.p.x += ux * dt * 2; m.p.z += uz * dt * 2; } else
    if (!m.big) { const sp0 = Math.hypot(m.v.x, m.v.z);"""),
("  const heroStepWrap = dt =>","""  // the stick is held and he does not move: something holds him, so he is set on the nearest free ground ahead
  let stk = 0, stx = 0, stz = 0; const unstick = (f, dt, m) => { if (rm || pro || m < .55 || foes > 0 && mo.sp < .5 || !['idle', 'shot'].includes(f.st) || !f.gr) { stk = 0; stx = f.p.x; stz = f.p.z; return; } stk += dt; if (stk < 1.3) return; const d = Math.hypot(f.p.x - stx, f.p.z - stz); stk = 0; stx = f.p.x; stz = f.p.z; if (d < .35 && Math.abs(f.p.x) < LIM - 4 && Math.abs(f.p.z) < LIM - 4) { for (let q = 1; q < 9; q += 1) { const x = f.p.x + look.x * q, z = f.p.z + look.z * q, [a0, b0] = freeAt(x, z, .6); if (Math.hypot(a0 - x, b0 - z) < .1) { f.p.set(a0, floor(a0, b0), b0); snap(); return; } } } };
  const freeMe = () => { for (const id in run) stopRun(id); clearMobs(); const p = hero.p, s = save.sh.map(i => shr[i]).sort((x, y) => x.p.distanceTo(p) - y.p.distanceTo(p))[0], near2 = freeAt(p.x + 3, p.z + 3, .9); s && s.p.distanceTo(p) < 60 ? put(s.p.x + 3, s.p.z + 3) : put(...near2); E.set(hero, 'idle'); hero.clip = null; toast('أُعيد كلّ شيءٍ حولك إلى مكانه. ابدأ المهمّة من أوّل طريقها'); };
  const heroStepWrap = dt =>"""),
("l.push(head('الأبطال'));","if (!rm) l.push(head('هل علق شيء؟'), row('أنا عالق، أو أحدٌ في المهمّة عالق', 'يعيد ترتيب المكان من حولك، ولا تخسر شيئًا', calmly(() => { close(); freeMe(); }))); l.push(head('الأبطال'));"),
("  const openBag = () => {","  const calmly = fn => () => { if (rf) return $('bagT').textContent = 'أنهِ الاختبار أوّلًا'; fn(); };\n  const openBag = () => {"),
])
