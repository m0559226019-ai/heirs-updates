from ed30 import E
import re
E('g3/sound.js',[("const o = g(); o.gain.value = .86;","const o = g(); o.gain.value = .86 * vol0; gO = o;"),("export const startAudio = () =>","let gO = null, vol0 = 1; export const setVol = v => { vol0 = v * v; if (gO && A) gO.gain.setTargetAtTime(.86 * vol0, A.currentTime, .05); };\nexport const startAudio = () =>")])
h=open('index.src.html').read()
a='<div class="scr deep" id="bag" hidden>'; assert h.count(a)==1
back='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>'; x='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'
h=h.replace(a,f'''<div class="scr" id="tree" hidden><img id="trI" src="./pic/tree.webp" alt="" loading="lazy"><canvas id="trC"></canvas><div id="trN"></div><div id="trH"><img id="trF" alt=""><b id="trW"></b><span id="trL"></span><u><i id="trX"></i></u></div><button class="rb" id="trQ" aria-label="إغلاق">{x}</button><div id="trB"></div></div>
<div class="scr cos" id="pg" hidden><div class="hd"><button class="rb" id="pgQ" aria-label="رجوع">{back}</button><h2 id="pgT"></h2><div id="pgE"></div></div><div id="pgB"></div></div>
'''+a)
h=h.replace('<div class="scr deep" id="opts" hidden><h2>الإعدادات</h2><div id="opL"></div><div class="two"><button class="main" id="opX">تمّ</button></div></div>',f'<div class="scr cos" id="opts" hidden><div class="hd"><button class="rb" id="opX" aria-label="رجوع">{back}</button><h2>الإعدادات</h2><button class="gh" id="opM">إعدادات أكثر</button></div><div id="opL"></div></div>')
h=h.replace('<div class="scr deep" id="log" hidden><div class="lgH"><h2>المهامّ</h2>',f'<div class="scr cos" id="log" hidden><div class="hd lgH"><button class="rb" id="lgX" aria-label="رجوع">{back}</button><h2>المهامّ</h2>').replace('<div class="two"><button class="main" id="lgX">عودة إلى اللعبة</button></div></div>','</div>')
assert h.count('id="lgX"')==1 and h.count('id="opX"')==1 and h.count('id="opM"')==1
open('index.src.html','w').write(h)
E('g3/game.js',[
("const screens = ['log',","const screens = ['tree', 'pg', 'log',"),
("menu: () => $('bagB').click(),","menu: () => rpg.menu(),"),
])
g=open('g3/game.js').read()
i=g.index("const opts = back => {"); j=g.index("$('opX').onclick",i)
new="""// a few big choices; everything finer waits behind one more touch
const twin = (t, l, lo, hi, st) => { const e = slider(t, l[0], lo, hi, st), i = e.children[1], f = i.oninput; i.oninput = () => { f(); for (const k of l) cfg[k] = +i.value; keepCfg(); }; return e; };
const opts = (back, more) => { optBack = back; open('opts'); const H3 = t => { const h = document.createElement('h3'); h.textContent = t; return h; }, yn = [[1, 'نعم'], [0, 'لا']]; $('opM').textContent = more ? 'الأساسيّة' : 'إعدادات أكثر'; $('opM').onclick = () => { sfx.ui(); opts(back, !more); }; $('opL').className = more ? 'more' : ''; $('opL').scrollTop = 0;
  const say4 = (t, l) => { if (!rpg.begun()) return []; const b = card(t, l[0], () => l[1](b)); return [b]; };
  $('opL').replaceChildren(...(more ? [H3('الكاميرا'), slider('السرعة يمينًا ويسارًا', 'sx', .4, 2.2, .1), slider('السرعة أعلى وأسفل', 'sy', .4, 2.2, .1), slider('بُعد الكاميرا', 'cz', .75, 1.45, .05), choice('تلتفّ معك تلقائيًا', 'ac', yn), choice('عكس أعلى وأسفل', 'iy', yn), H3('التحكّم'), choice('عصا الحركة', 'js', [[1, 'تظهر حيث تلمس'], [0, 'ثابتة']]), slider('وضوح الأزرار', 'op', .35, 1, .05), slider('اهتزاز الشاشة', 'sh', 0, 1.5, .1), choice('صيحات القتال', 'vo', yn, v => voice.on(v)), choice('معدّل الإطارات', 'fr', [[60, '60'], [120, 'الأقصى']], v => pace.cap && pace.cap(v)), H3('حفظ اللعبة'), ...say4('انسخ رمز الحفظ', ['احتفظ به إن غيّرتَ جهازك', async b => { const r = await rpg.copySave(); b.lastChild.textContent = r; }]), ...(mode === 'menu' ? [] : say4('استعد لعبةً برمز', ['انسخ الرمز أوّلًا ثمّ اضغط هنا', async b => { b.lastChild.textContent = await rpg.pasteSave(); }])), ...(mode === 'menu' && rpg.begun() ? [anew()] : [])]
    : [slider('الصوت', 'vl', 0, 1, .05), choice('أصوات الكلام', 'tk', yn, v => speech.on(v)), choice('جودة الرسم', 'q', [[-1, 'تلقائيّ'], [0, 'سلسة'], [2, 'عالية'], [3, 'فائقة']], setQ), choice('الصعوبة', 'hd', HARD.map((h, i) => [i, h.n]), v => setHard(v)), twin('سرعة الكاميرا', ['sx', 'sy'], .4, 2.2, .1), slider('حجم الأزرار', 'bs', .8, 1.3, .05), choice('الاهتزاز', 'vb', yn, v => v && buzz(40))])); };
"""
g=g[:i]+new+g[j:]
g=g.replace("rn: 0 }; try","rn: 0, vl: 1 }; try",1)
a="const keepCfg = () => {"; assert g.count(a)==1; g=g.replace(a,"setVol(cfg.vl); const keepCfg = () => { setVol(cfg.vl);")
m=re.search(r"import \{([^}]*)\} from './sound.js';",g); assert m; g=g.replace(m.group(0),"import {"+m.group(1).rstrip()+", setVol } from './sound.js';")
a="if (on('opts')) return $('opX').click();"; assert g.count(a)==1; g=g.replace(a,a+" if (on('tree')) return $('trQ').click(); if (on('pg')) return $('pgQ').click();")
open('g3/game.js','w').write(g)
r=open('g3/rpg.js').read()
# the old bag, path and upgrades pages go
i=r.index("  const openUps = () => {"); j=r.index("  /* the journal:",i); r=r[:i]+"  const openUps = () => menu.go('up');\n"+r[j:]
i=r.index("  const openBag = () => {"); j=r.index("  const coRows = ",i); old=r[i:j]
new="""  const copySave = async () => { store(); const s = btoa(unescape(encodeURIComponent(JSON.stringify(save)))); try { await navigator.clipboard.writeText(s); return 'نُسخ الرمز'; } catch (e) { const q = document.createElement('textarea'); q.value = s; document.body.append(q); q.select(); const ok = document.execCommand && document.execCommand('copy'); q.remove(); return ok ? 'نُسخ الرمز' : 'لم يسمح الهاتف بالنسخ'; } };
  const pasteSave = async () => { if (rm || rf || co) return 'اخرج ممّا أنت فيه أوّلًا'; let t = ''; try { t = await navigator.clipboard.readText(); } catch (e) { t = prompt('الصق رمز الحفظ هنا') || ''; } try { const s = JSON.parse(decodeURIComponent(escape(atob(t.trim())))); if (!good(s)) throw 0; save = grown(migrate(Object.assign(fresh(), s)), s); if (save.ov) { close(); store(); E.home(); return ''; } for (const k in items) drops(k); pickHero(save.hero); lit(); chests.forEach(o => o.m.visible = true); put(...(save.pos || [6, 52])); close(); toast('استُعيدت اللعبة'); return ''; } catch (e) { return 'هذا الرمز غير صحيح'; } };
  const openBag = () => { busy = true; menu.tree(); }, openPath = () => { busy = true; menu.go('path'); };
  const seen1 = () => { const l = new Set(); for (let i = 0; i <= Math.min(save.q, MAIN.length - 1); i++) { const q = MAIN[i]; if (q.n) l.add(q.n); if (i < save.q) for (const s of q.s) if (s.n) l.add(s.n); } for (const id of save.done) { const q = SIDE.find(z => z.id === id); if (q) l.add(q.n); } return l; };
  const menu = makeMenu({ $, sfx, save: () => save, know: id => know(id), open: k => { busy = true; E.open(k); }, close: () => close(), capped: () => capped(), canUp: () => canUp(), fresh: () => SIDE.some(offerable) && !save.act.m, out: () => { store(); E.home(); }, inMemory: () => !!rm, leaveMemory: () => { close(); leave(false); }, stuck: () => { if (rf) return toast('أنهِ الاختبار أوّلًا'); close(); freeMe(); }, log: () => { openLog(save.act.m ? 'now' : 'side'); }, map: () => { openMap(); if ($('mapS').hidden) menu.shut(); }, opts: () => $('setB').click(), say: t => toast(t, 2600), buy: (k, c) => { save.gl -= c; save.up[k]++; sfx.level(); store(); }, beast: b => BEAST[b], region: q => q.gal ? 'المجرّة' : REG[q.g].n, lordLv: b => lordLv({ ...BEAST[b], beast: b }), equip: (k, id) => { const o = save.eq[k], at = save.eq.indexOf(id); if (at >= 0) save.eq[at] = at === k ? null : o; if (at !== k) save.eq[k] = id; store(); }, heroes: () => heroes(), pick: async id => { if (foes) return 'لا يتبدّل الأبطال وسط القتال'; if (!has(id)) await need([id]); pickHero(id); store(); return ''; }, scarf: () => { save.gs = save.gs ? 0 : 1; dress(); store(); }, pals: () => coRows(), forms: () => forms1().filter(f => f.i), met: k => (save.mt || []).includes(k) || Object.keys(REG).some(g => REG[g].lv + 6 <= save.lv && (FAUNA[g] || []).includes(k)), lords: () => Object.entries(LORDS).map(([b, q]) => ({ n: q.n, r: REG[q.g].n, lv: lordLv({ ...q, beast: b }), got: save.wb.includes(b) })), metPeople: seen1 });
"""
r=r[:i]+new+r[j:]
i=r.index("  // the road of power: every stage"); 
if i>0:
    j=r.index("  const coRows = "); 
    if i<j: r=r[:i]+r[j:]
r=r.replace("  const close = () => { busy = false; if (atlas) atlas.close(); store(); E.world(); };","  const close = () => { busy = false; menu.off(); if (atlas) atlas.close(); store(); E.world(); }, goBack = () => { if (menu.on && menu.on !== 'tree') { if (atlas) atlas.close(); menu.tree(); } else close(); };",1)
r=r.replace("const say5 = t => { if ($('bag').hidden) return; openBag(); $('bagT').textContent = t; }","const say5 = t => { if (menu.on !== 'net') return; menu.go2(); toast(t, 4000); }").replace("$('bagT').textContent = 'أنهِ القتال أوّلًا'","toast('أنهِ القتال أوّلًا')")
r=r.replace("$('lgX').onclick = $('upX').onclick = () => close();","$('lgX').onclick = () => { sfx.ui(); goBack(); };").replace("$('mapX').onclick = $('bagX').onclick = close; $('ptX').onclick = close;","$('mapX').onclick = () => { sfx.ui(); goBack(); };").replace("$('out').onclick = () => { store(); E.home(); };","")
r=r.replace("resume: () => close(),","resume: () => goBack(), menu: () => { if (!busy && !pro) { sfx.ui(); openBag(); } }, copySave: () => copySave(), pasteSave: () => pasteSave(),",1)
r=r.replace("import { makeRealm }","import { makeMenu } from './menu.js';\nimport { makeRealm }",1)
r=r.replace("  const calmly = fn => () => { if (rf) return $('bagT').textContent = 'أنهِ الاختبار أوّلًا'; fn(); };\n","")
r=r.replace("  const reward = m => { if (pro) return;","  const reward = m => { if (pro) return; if (!(save.mt || (save.mt = [])).includes(m.k)) save.mt.push(m.k);",1)
open('g3/rpg.js','w').write(r)
m=open('g3/menu.js').read(); m=m.replace("return { tree, go(k)","return { tree, go2() { if (where === 'net') pals(); }, go(k)"); open('g3/menu.js','w').write(m)
