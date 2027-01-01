from ed4 import ed
ed('g3/bal.js',[("export const mobDm = l => refHp(l) * Math.min(1, .55 + l * .024) * wakeDn(l) * H.dm;","// a blow that lands is meant to be felt: a light one takes about a tenth of his health, a heavy one a fifth\nconst BITE = l => 1.35 + .85 * Math.min(1, l / 12);\nexport const mobDm = l => refHp(l) * Math.min(1, .55 + l * .024) * wakeDn(l) * BITE(l) * H.dm;")])
ed('g3/rpg.js',[
("const d = mobDm(m.lv) * (m.big ? m.cp && m.cp.wb ? Math.min(.15, .062 + m.lv * .0026) : Math.min(.1, m.d.dm) : m.d.dm) * mul *","const d = mobDm(m.lv) * (m.big ? m.cp && m.cp.wb ? Math.min(.115, .05 + m.lv * .0021) : Math.min(.082, m.d.dm) : m.d.dm * (BITEK[m.atk] || 1)) * mul *"),
("const hurtHero = (m, mul, x, z) => {","const BITEK = { slam: 1.28, charge: 1.3, leap: 1.28, burrow: 1.15, shoot: .9, volley: .75, spore: .7, web: .7 }, hurtHero = (m, mul, x, z) => {"),
("f.hp -= q; }","f.hp -= q; hv = q >= 13; low(f.hp); }"),
("{ let q = d / hpMax(save) * 100; if (shT > 0)","let hv = false; { let q = d / hpMax(save) * 100; if (shT > 0)"),
("fx.burst(a, '#ff5470', 12, 7, .3); E.bam(.28); E.stop(.05); E.buzz(45); E.kick(b.set(x, 0, z), .16, 0); sfx.hit(false); f.inv = .5;","fx.burst(a, '#ff5470', hv ? 26 : 12, hv ? 11 : 7, .3); E.bam(hv ? .55 : .28); E.stop(hv ? .10 : .05); E.buzz(hv ? 90 : 45); E.kick(b.set(x, 0, z), hv ? .32 : .16, 0); if (hv) { fx.shock(a, '#ff8a70', 3.4, .3); fx.dust(b.copy(f.p), '#e9d3a6', 8); } sting(hv); sfx.hit(hv); f.inv = hv ? .85 : .5;"),
("f.v.set(x * 8.5, 2.5, z * 8.5); f.dir.set(-x, 0, -z)","f.hh = hv; f.v.set(x * (hv ? 15 : 8.5), hv ? 5.5 : 2.5, z * (hv ? 15 : 8.5)); if (hv) { f.gr = false; f.p.y += .05; } f.dir.set(-x, 0, -z)"),
("if (f.t > .30) E.set(f, 'idle'); }","if (f.t > (f.hh ? .55 : .30)) { f.hh = false; E.set(f, 'idle'); } }"),
("crowd = foe0 > 4 || save.lv > 22 ? 2 : 1","crowd = save.lv < 7 ? 1 : foe0 > 4 || save.lv > 22 ? 3 : 2"),
("m.cd = rnd(.7, 1.75) *","m.cd = rnd(.6, 1.5) *"),
("f.en -= 5 + q * .85;","f.en -= 5 + q * .55;"),
("mo.eat = 9; hero.hp = Math.min(100, hero.hp + 35);","mo.eat = 7; hero.hp = Math.min(100, hero.hp + 40); low(hero.hp);"),
("clamp(mo.eat / 9, 0, 1)","clamp(mo.eat / 7, 0, 1)"),
("r.gap = 1.1; hero.hp = Math.min(100, hero.hp + 24);","r.gap = 1.1; hero.hp = Math.min(100, hero.hp + 18);"),
("delete run[id]; hero.hp = Math.min(100, hero.hp + 24);","delete run[id]; hero.hp = Math.min(100, hero.hp + 14);"),
])
s=open('g3/rpg.js').read()
k="  const BITEK = {"
assert s.count(k)==1
s=s.replace(k,"""  // the edges of the picture redden with a blow, and beat like a heart when little life is left
  let lowK = -1; const sting = hv => { const e = $('sting'); e.style.opacity = hv ? .95 : .55; clearTimeout(sting.t); sting.t = setTimeout(() => { e.style.opacity = 0; }, hv ? 180 : 90); }, low = hp => { const k = hp > 45 || dead ? 0 : hp > 22 ? 1 : 2; if (k === lowK) return; lowK = k; $('low').dataset.k = k; $('eat').classList.toggle('call', k > 0 && save.eat > 0); };
"""+k,1)
s=s.replace("let hn = 0, warT = 0, mood = null; const hud = dt => { const f = hero;","let hn = 0, warT = 0, mood = null; const hud = dt => { const f = hero; low(f.hp); if (lowK === 2 && (warT2 -= dt) < 0) { warT2 = 1.05; sfx.beat && sfx.beat(); }",1).replace("let lowK = -1;","let lowK = -1, warT2 = 0;",1)
open('g3/rpg.js','w').write(s)
ed('index.src.html',[('<div class="scr" id="home"','<div id="low" data-k="0"></div><div id="sting"></div><div class="scr" id="home"')])
c=open('ui.css').read()
c+="""
#low,#sting{position:fixed;inset:0;pointer-events:none;z-index:1;opacity:0;background:radial-gradient(ellipse at center,transparent 52%,#a8001866 82%,#7a0010b0 100%)}
#sting{transition:opacity .28s;background:radial-gradient(ellipse at center,transparent 40%,#ff203a55 78%,#c00018b0 100%)}
#low[data-k="1"]{opacity:.45}#low[data-k="2"]{animation:lowb 1.05s infinite}@keyframes lowb{0%,60%,100%{opacity:.55}12%{opacity:1}30%{opacity:.7}40%{opacity:.95}}
#wh #eat.call{border-color:#ff8a6a;box-shadow:0 0 0 2px #ffb08a,0 0 22px #ff7a4acc;animation:eatc .8s infinite alternate}@keyframes eatc{to{transform:scale(1.10)}}
"""
open('ui.css','w').write(c)
