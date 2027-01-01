from ed30 import E
import re
# ---- page: the left hand gets its own arc
p='index.src.html'; t=open(p).read()
wak=re.search(r'<button id="wak".*?</button>',t,re.S).group(0); run=re.search(r'<button id="run".*?</button>',t,re.S).group(0); cor=re.search(r'<button id="cor".*?</button>',t,re.S).group(0); skl=re.search(r'<button id="skl".*?</button>',t,re.S).group(0); eat='<button id="eat">تمر</button>'
for s in (wak,run,cor,skl,eat): assert t.count(s)==1,s[:40]; t=t.replace(s,'')
cor=cor.replace('aria-label="الشحن والتحوّل"','aria-label="شحن"')
eat='<button id="eat" aria-label="تمر"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 9.500c3.600 0 5.500 2.600 5.500 5.800S15.600 21.500 12 21.500s-5.500-3-5.500-6.200S8.400 9.500 12 9.500zM12 9.500V6.500M12 6.500C10 3 6.500 2.800 4.500 4.300 6.500 6.800 9.500 7.300 12 6.500zM12 6.500c2-3.500 5.500-3.700 7.500-2.200-2 2.500-5 3-7.500 2.200zM10 13.500v4.200M14 13.500v4.200"/></svg><span>تمر</span><b id="eatN"></b></button>'
a='<div id="pad"><div id="nub"></div></div>'; assert t.count(a)==1
t=t.replace(a,a+'<div id="lft">'+eat+run+cor+wak+'</div>'); open(p,'w').write(t)
# ---- the date button shows only a number now
E('g3/rpg.js',[("$('eat').textContent = `تمر ${save.eat} من ${dates()}`;","if ($('eatN').textContent !== '' + save.eat) { $('eatN').textContent = save.eat; $('eat').classList.toggle('off', save.eat < 1); }"),
("const r = Math.round((cds[id] || 0) / q.cd * 100); if (e.dataset.r !== '' + r) { e.dataset.r = r; e.style.setProperty('--r', r); }","const r = Math.round((cds[id] || 0) / q.cd * 100), sc = Math.ceil(cds[id] || 0) || ''; if (e.dataset.r !== '' + r) { e.dataset.r = r; e.style.setProperty('--r', r); e.classList.toggle('cd', r > 0); } if (e.dataset.s !== '' + sc) e.dataset.s = sc;"),
("E.ring('beam', (cds.beam || 0) / CDB);","E.ring('beam', (cds.beam || 0) / CDB, cds.beam);"),
("e.dataset.id = id; e.innerHTML = icon(q.ic) + '<span>' + q.n.split(' ')[0] + '</span>'; }","e.dataset.id = id; e.style.setProperty('--c', q.c || '#8fdcff'); e.innerHTML = icon(q.ic) + '<span>' + q.n.split(' ')[0] + '</span>'; }"),
])
E('g3/game.js',[
("const ring1 = (id, k) => { const r = Math.round(clamp(k, 0, 1) * 100), e = $(id); if (e.dataset.r !== '' + r) { e.dataset.r = r; e.style.setProperty('--r', r); e.classList.toggle('cd', r > 0); } };","const ring1 = (id, k, s) => { const r = Math.round(clamp(k, 0, 1) * 100), e = $(id), sc = Math.ceil(s || 0) || ''; if (e.dataset.r !== '' + r) { e.dataset.r = r; e.style.setProperty('--r', r); e.classList.toggle('cd', r > 0); } if (e.dataset.s !== '' + sc) e.dataset.s = sc; };"),
("try { Object.assign(cfg, JSON.parse(localStorage.getItem('wsh_cfg') || '{}')); } catch (e) { }","try { Object.assign(cfg, JSON.parse(localStorage.getItem('wsh_cfg') || '{}')); } catch (e) { } cfg.fw = 1;"),
("Math.min(cfg.bs, (H - 26) / (cfg.fw ? 286 : 252)).toFixed(3)","Math.min(cfg.bs, (H - 28 - Math.min(106, H * .3)) / 198).toFixed(3)"),
("choice('الأزرار على الشاشة', 'fw', [[1, 'قليلة'], [0, 'كلّها']]), ",""),
])
t=open('g3/game.js').read(); i=t.index("const hand = makeHand({"); print(t[i:i+700])
i=t.index("const eq = slots(fight && fight.eq)"); print(t[i:i+900])
