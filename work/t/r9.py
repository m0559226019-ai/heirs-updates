import sys,re;sys.path.insert(0,'/home/claude')
from ed4 import ed
P='/home/claude/g3/rpg.js'
s=open(P,encoding='utf8').read()
i=s.index("  const openMap = () => {");j=s.index("  const row = (t, s, fn, off, sel)")
new="""  // everything the big map can show, from the shrines to the lords
  let atlas = null, atlasIm = null; const mapIm = () => atlasIm || land.mapC, wbLeft = q => Math.max(1, Math.ceil((q.t - performance.now()) / 6e4));
  const mapPins = () => { const l = [], calm = fn => () => { if (foes || rf || rm || dead) return toast('أنهِ القتال أوّلًا'); fn(); }, tag = (p, n) => ({ go: [save.wp && save.wp[0] === p.x ? 'أزل العلامة' : 'ضع علامةً هنا', () => { save.wp = save.wp && save.wp[0] === p.x ? null : [p.x, p.z]; store(); atlas.refresh(q => q.x === p.x && q.z === p.z); }] });
    for (const n of nests) { const on = save.rk >= n.t; l.push({ x: n.p.x, z: n.p.z, r: 7, n: 'نيزكٌ نائم', c: RANKS[n.t].c, s: on ? 'أيقظه لتقاتل حرّاسه وتكسب بريقًا وخبرة' : `يستيقظ لمن بلغ مرتبة «${RANKS[n.t].n}»`, draw: (x, a2, b2, r) => dot(x, [a2, b2], r, on ? RANKS[n.t].c : '#5a5470', 1), ...tag(n.p) }); }
    for (const s of shr) { const on = save.sh.includes(s.i); l.push({ x: s.p.x, z: s.p.z, r: 11, n: `مشكاة ${PL[s.k].n}`, c: on ? '#7dffe9' : '#b8c0cc', s: on ? 'مضيئة. تنقلك إليها في لحظة' : 'ما زالت منطفئة. اذهب إليها والمسها لتضيء', draw: (x, a2, b2, r) => starI(x, a2, b2, r, on ? '#7dffe9' : '#8b94a3'), ...(on ? { go: ['انتقل إليها', calm(() => { close(); put(s.p.x + 2.6, s.p.z + 2.6); sfx.blink(); banner(PL[s.k].n, ''); })] } : tag(s.p)) }); }
    for (const q of camps) if (q.wb) { const e = RELICS.find(r => r.b === q.beast), got = save.wb.includes(q.beast), up = lordUp(q), lv = lordLv(q), c9 = GIANT[q.beast].core; l.push({ x: q.x, z: q.z, r: 12, wb: q.beast, n: q.nm, c: '#ff8d9a', t: `${lv}`, tk: .8, s: `زعيم · المستوى ${lv}${lv > save.lv + 6 ? ' (أقوى منك بكثير)' : ''}. ${got ? `ورثتَ منه «${e.n}»` : `من يهزمه يرث «${e.n}»: ${e.s}`}${up ? '' : ` يعود بعد ${wbLeft(q)} د`}`, draw: (x, a2, b2, r) => { skull(x, a2, b2, r, c9, !up); if (got) { x.beginPath(); x.arc(a2 + r * 1.05, b2 - r * 1.05, r * .55, 0, 7); x.fillStyle = '#46e08a'; x.fill(); x.strokeStyle = '#0c2a18'; x.lineWidth = r * .2; x.stroke(); x.beginPath(); x.moveTo(a2 + r * .82, b2 - r * 1.05); x.lineTo(a2 + r * 1.0, b2 - r * .85); x.lineTo(a2 + r * 1.32, b2 - r * 1.25); x.stroke(); } }, ...tag(q) }); }
    { const by = {}; for (const q of SIDE) if (offerable(q)) (by[NPC[q.n].at] = by[NPC[q.n].at] || []).push(q); for (const k in by) { const p = PL[k], x0 = p.x + 9, z0 = p.z - 9; l.push({ x: x0, z: z0, r: 11, n: 'مهمّةٌ جانبيّة تنتظرك', c: VIO, t: by[k].length > 1 ? `${by[k].length}` : '', tk: 0, s: by[k].slice(0, 3).map(q => `«${q.t}» مع ${NPC[q.n].n}`).join(' · '), draw: (x, a2, b2, r) => flag(x, [a2, b2], r, 1), go: ['افتح المهامّ', () => openLog('side')] }); } }
    for (const id in save.act) { const p = goal(id); if (!p) continue; const q = qOf(id), st = cur(id), m = id === 'm'; l.push({ x: p.x, z: p.z, r: m ? 12 : 12, main: trackId() === id, beat: 1, n: q.t, c: m ? GOLD : '#d9bcff', t: m ? 'القصّة' : '', tk: 0, s: st ? st.h : '', draw: (x, a2, b2, r) => m ? dot(x, [a2, b2], r, GOLD, 1) : flag(x, [a2, b2], r), go: save.tr === id ? ['تتبعها الآن', () => openLog('now')] : ['اتبعها', () => { save.tr = id; store(); atlas.refresh(k => k.n === q.t); }] }); }
    for (const q of here()) l.push({ x: q.g.p.x, z: q.g.p.z, r: 8, n: palOf(q), c: toneOf(q.n).c, t: palOf(q), tk: 0, s: `المستوى ${q.g.lv}`, draw: (x, a2, b2, r) => dot(x, [a2, b2], r, toneOf(q.n).c) });
    if (save.wp) l.push({ x: save.wp[0], z: save.wp[1], r: 11, up: 18, spot: 1, n: 'علامتك', c: '#6fe3ff', s: `على بُعد ${Math.round(Math.hypot(save.wp[0] - hero.p.x, save.wp[1] - hero.p.z))} م. يرشدك إليها عمود ضوءٍ أزرق`, draw: (x, a2, b2, r) => way(x, a2, b2, r), go: ['أزل العلامة', () => { save.wp = null; store(); atlas.refresh(); }] }); return l; };
  const openMap = () => { if (rm) return toast('لا خريطة للذكريات. اتبع الضوء'); if (rf) return toast('أنهِ الاختبار أوّلًا'); busy = true; store(); if (!atlas) atlas = makeAtlas({ $, E, S, img: mapIm, hero: () => hero.p, dir: () => hero.dir, regions: Object.values(REG), places: Object.values(PL), pins: mapPins, sound: () => sfx.ui(), act: { goal: () => { const id = trackId(); return id && goal(id); }, spot: (x, z) => { save.wp = [Math.round(x), Math.round(z)]; store(); atlas.refresh(q => q.spot); } } }); E.open('mapS'); atlas.open(); const n = SIDE.filter(offerable).length, up = camps.filter(q => q.wb && !save.wb.includes(q.beast)).length; $('mapQ').textContent = `${up ? `زعماء لم تهزمهم: ${up} · ` : ''}مهامّ جانبيّة: ${n} · شظايا النجم ${save.st.length} من ${stars.length} · الصناديق ${save.ch.length} من ${chests.length}`; };
"""
s=s[:i]+new+s[j:]
open(P,'w',encoding='utf8').write(s)
ed(P,[
("const M = N + 1, sx = (cx - span / 2 + S / 2) / S * M,","const im = mapIm(), M = im.width, sx = (cx - span / 2 + S / 2) / S * M,"),
("x.drawImage(land.mapC, sx, sy, sw, sw, 0, 0, w, w);","x.drawImage(im, sx, sy, sw, sw, 0, 0, w, w);"),
("if (co && co.mate) dot(x, f(co.mate.p.x, co.mate.p.z), 6, toneOf(0).c);","for (const q of camps) if (q.wb && Math.abs(q.x - hero.p.x) < 115 && Math.abs(q.z - hero.p.z) < 115) skull(x, ...f(q.x, q.z), 8, GIANT[q.beast].core, !lordUp(q)); if (save.wp) way(x, ...f(save.wp[0], save.wp[1]).map(v => clamp(v, 12, w - 12)), 6); for (const q of here()) dot(x, f(q.g.p.x, q.g.p.z).map(v => clamp(v, 8, w - 8)), 6, toneOf(q.n).c);"),
("const close = () => { busy = false; store();","const close = () => { busy = false; if (atlas) atlas.close(); store();"),
("land = await makeLand(p => {","const pic1 = fetch('./pic/atlas.webp').then(r => r.ok ? r.blob() : Promise.reject()).then(q => createImageBitmap(q)).then(q => atlasIm = q).catch(() => { }); land = await makeLand(p => {"),
("scene.add(poleM); poleM.visible = false;","scene.add(poleM); poleM.visible = false; wayM = new T.Mesh(g, poleM.material.clone()); wayM.material.color.set('#4fd0ff'); wayM.frustumCulled = false; wayM.visible = false; scene.add(wayM);"),
("let poleM = null, gateM = null;","let poleM = null, gateM = null, wayM = null;"),
("const pole = (dt, t) => { if (!poleM) return;","const pole = (dt, t) => { if (!poleM) return; { const p = !rm && !pro && !busy && save.wp, d = p ? Math.hypot(p[0] - hero.p.x, p[1] - hero.p.z) : 0; wayM.visible = !!p && d > 9; if (wayM.visible) { wayM.position.set(p[0], floor(p[0], p[1]) + 34, p[1]); wayM.material.opacity = clamp((d - 9) / 22, 0, 1) * .42; const k = clamp(d / 90, .55, 2.6); wayM.scale.set(k, 1, k); } else if (p) { save.wp = null; toast('بلغتَ علامتك'); sfx.ting(1.2); } } signStep(t);"),
("if (poleM) poleM.visible = false; if (rf)","if (poleM) poleM.visible = wayM.visible = false; if (atlas) atlas.close(); if (rf)"),
("E.show(hero, vd); steps();","E.show(hero, vd); if (mo.gone > 0) { mo.gone -= dt; hero.m.root.visible = mo.gone <= 0; } gcStep(dt); steps();"),
# hud: the purple button
("for (let i = 0; i < 2; i++) { const e = $('s' + (i + 1)), id = pro ? (pro.pulse && !i ? 'pulse' : null) : save.eq[i],","for (let i = 0; i < 3; i++) { const e = $('s' + (i + 1)), id = pro ? (pro.pulse && !i ? 'pulse' : null) : i === 2 ? save.rl : save.eq[i],"),
("skills: () => save.eq.filter(id => id && know(id)),","skills: () => [...save.eq, save.rl].filter(id => id && know(id)),"),
("eq: st.p ? [] : save.eq.filter(id => id && know(id)),","eq: st.p ? [] : [...save.eq, save.rl].filter(id => id && know(id)),"),
("dbg: { hz,","dbg: { atlas: () => atlas, LORDS, lordFell, bul, hz,"),
# the relic page of the road of power
("    $('ptL').replaceChildren(...LADDER.map(q => {","    $('ptL').replaceChildren(...[...LADDER, ...RELICS].map(q => {"),
(": q.rk !== undefined ? `يُفتح في مرتبة «${RANKS[q.rk].n}»` :",": q.rl ? `يرثها من يهزم «${BEAST[q.b].n}» في ${REG[BEAST[q.b].g].n}` : q.rk !== undefined ? `يُفتح في مرتبة «${RANKS[q.rk].n}»` :"),
("if (on && (q.k === 'skill' || q.id === 'beam'","if (on && (q.k === 'skill' || q.rl || q.id === 'beam'"),
("      if (on && q.k === 'skill') { const w","      if (on && q.rl) { const w = document.createElement('div'), x = document.createElement('button'); w.className = 'eq'; x.textContent = 'الزرّ البنفسجيّ'; x.setAttribute('aria-pressed', save.rl === q.id); x.onclick = () => { sfx.ui(); save.rl = save.rl === q.id ? null : q.id; store(); const y = $('ptL').scrollTop; openPath(); $('ptL').scrollTop = y; }; w.append(x); e.append(w); }\n      if (on && q.k === 'skill') { const w"),
])
# keys on the road: s3 act
s=open(P,encoding='utf8').read()
import re
m=re.search(r"s1: \(\) => [^\n]{0,200}",s);print(m.group(0) if m else 'no s1')
ed('/home/claude/g3/grow.js',[("export const LAD = Object.fromEntries(LADDER.map(e => [e.id, e]));","export const LAD = Object.fromEntries([...LADDER, ...RELICS].map(e => [e.id, e]));")])
g=open('/home/claude/g3/grow.js',encoding='utf8').read()
k=g.index('export const RANKS') if 'export const RANKS' in g else 0
g=g[:0]+"import { RELICS } from './relic.js';\n"+g if not g.startswith('import') else g.replace('import','import { RELICS } from \'./relic.js\';\nimport',1)
open('/home/claude/g3/grow.js','w',encoding='utf8').write(g)
