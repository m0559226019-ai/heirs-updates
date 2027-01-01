from ed4 import ed
ed('/home/claude/g3/rpg.js',[
 ("import { castShadow, dropShadow, retire } from './gfx.js';","import { castShadow, dropShadow, retire, clock } from './gfx.js';\nimport { MARK } from './forms.js';"),
 ("  let sc = null; const follow = () => { if (!sc) return;","  let sc = null, mkT = 0; const follow = dt => { if (!sc) return; for (const q of [...mobs]) if (q.st === 'die') mobStep(q, dt);"),
 ("const frame = (dt, t, vd) => { follow();","const frame = (dt, t, vd) => { follow(dt);"),
])
ed('/home/claude/g3/game.js',[
 ("stage: () => stage, direct: fn => { after = fn; },","stage: () => stage, direct: fn => { after = () => { fn(); document.body.classList.remove('film'); }; }, gauge, who: who3,"),
 ("who3('pf', P.id); who3('bf', B.id);","who3('pf', P.id); who3('bf', B.id); $('bm').hidden = false;"),
])
s=open('/home/claude/ui.css').read(); a=".world #hud{justify-content:flex-start}"; assert s.count(a)==1; s=s.replace(a,a+".world #bs{padding-right:0}"); open('/home/claude/ui.css','w').write(s)
