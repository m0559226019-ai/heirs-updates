from ed30 import E
import re
# hand.js: listen before the buttons do, and remember a waking asked for mid-blow
E('g3/hand.js',[("  for (const k of SK) $(k).addEventListener('pointerdown', () => { if (few() && fan) { want = { k, t: .5, en: hero().en, st: hero().st }; fanT = 5; if (k !== 'shot') setTimeout(() => open(false), 60); } });",
"  B.addEventListener('pointerdown', e => { const b = e.target.closest && e.target.closest('button'), k = b && b.id; if (!few() || !SK.includes(k)) return; if (lit(k)) want = { k, t: .5, en: hero().en, st: hero().st }; if (fan) { fanT = 5; if (k !== 'shot') setTimeout(() => open(false), 60); } }, true);"),
("  const pick = k => { const f = hero(); want = { k, t: .5, en: f.en, st: f.st }; act(k);","  let rise1 = null; const pick = k => { const f = hero(); want = lit(k) ? { k, t: .5, en: f.en, st: f.st } : null; act(k);"),
("if (up.length) take(up[0].i); else","if (up.length) rise1 = { i: up[0].i, t: .8 }; else"),
("      if (want) {","      if (rise1 && ((rise1.t -= dt) < 0 || take(rise1.i))) rise1 = null;\n      if (want) {")])
E('g3/game.js',[
("import { LAD, icon } from './grow.js';","import { LAD, icon } from './grow.js';\nimport { makeHand } from './hand.js';"),
("vo: 1, tk: 1 }; try","vo: 1, tk: 1, fw: 1 }; try"),
("r.setProperty('--bs', cfg.bs); r.setProperty('--op', cfg.op); };\nskinUi();","r.setProperty('--bs', Math.min(cfg.bs, (H - 26) / (cfg.fw ? 246 : 252)).toFixed(3)); r.setProperty('--op', cfg.op); };\nskinUi(); addEventListener('resize', () => skinUi());"),
("else { const w = pillF()[q.i]; e.children[3].textContent = q.on ? 'أنت فيها الآن' : `تحتاج النواة إلى ${w.need}%. اضغط «شحن»`; stripL = 3; }","else { const w = pillF().find(z => z.i === q.i) || q; e.children[3].textContent = w.on ? 'أنت فيها الآن' : w.ok ? 'لحظة…' : `تحتاج النواة إلى ${w.need}%. اضغط «شحن» مطوّلًا`; if (w.ok && !w.on) hand.wake(q.i); stripL = w.ok && !w.on ? .8 : 3; }"),
("choice('عصا الحركة', 'js',","choice('الأزرار على الشاشة', 'fw', [[1, 'قليلة'], [0, 'كلّها']]), choice('عصا الحركة', 'js',"),
("const pill = (f, list, pw) => { pillF = list;","let pillH = null; const pill = (f, list, pw) => { pillF = list; pillH = f;"),
("// the stick appears where the thumb lands","const hand = makeHand({ $, cfg, act, btn, world: () => inWorld, mode: () => mode, strip: v => strip(v), stripOn: () => stripOn, list: () => pillF && pillF(), hero: () => pillH || P, take: i => inWorld ? rpg.shift(i) : toForm(P, i), say: s => rpg.toast(s, 2600), drag: (x, y) => rpg.drag(x, y), rot: () => rot, buzz, ui: () => { startAudio(); sfx.ui(); }, charge: on => { if (inWorld) { btn.ki = on; if (on) act('ki'); } else { charging = on; btn.chg = on; if (on) act('chg'); } } });\n// the stick appears where the thumb lands"),
("gauge, ring: ring1, pill,","gauge, ring: ring1, pill, hand: (dt, o) => hand.sync(dt, o),"),
])
s=open('g3/game.js',encoding='utf8').read()
# duel hud: after the row that settles which skills show
a="P.gb / 3); {";assert s.count(a)==1
s=s.replace(a,"P.gb / 3); hand.sync(dt, { calm: false, full: false, up: false }); {")
a="charging = false; if (!v) { $('wh').hidden = true; }";assert s.count(a)==1
s=s.replace(a,"charging = false; hand.close(); if (!v) { $('wh').hidden = true; }")
open('g3/game.js','w',encoding='utf8').write(s)
h=open('g3/hand.js',encoding='utf8').read()
h=h.replace("close() { open(false); menuTo(0); }, open,","close() { open(false); menuTo(0); want = rise1 = null; }, open, wake(i) { rise1 = { i, t: .8 }; },")
open('g3/hand.js','w',encoding='utf8').write(h)
E('g3/rpg.js',[
("f.core -= dt * WAKE[t].drain * thrift(t, top) * (mo.war > 0 ? .58 : 1.2);","f.core -= dt * (mo.war > 0 ? WAKE[t].drain * .58 * thrift(t, top) : (6.5 + 2 * t) * Math.max(.7, thrift(t, top)));"),
("if (f.st !== 'guard') f.en = Math.min(100, f.en + dt * regen(save) * (foes ? 1 : 1.7)","if (f.st !== 'guard') f.en = Math.min(100, f.en + dt * regen(save) * (foes ? 1 : f.form ? .6 : 1.7)"),
("const wakeNow = (i, then) => { const f = hero, S = E.stage(); if (S.on) return;","const wakeNow = (i, then, n = 0) => { const f = hero, S = E.stage(); if (S.on || f.st === 'cine' || dead || busy) { if (n < 40) setTimeout(() => wakeNow(i, then, n + 1), 400); else then && then(); return; }"),
("s: `سقف مستواك الآن ${nx.cap}. ازداد هجومك وصحّتك.`","s: `سقف مستواك الآن ${nx.cap}. ازداد هجومك وصحّتك.${hero.maxForm > old ? '' : nextForm()}`"),
("  const breakSeal = s =>","  const nextForm = () => { const k = FORM_AT.findIndex(v => v > FORM_AT[save.rk]); return k < 0 ? '' : ` تحوّلك التالي بعد ختم المستوى ${RANKS[k - 1].cap}.`; };\n  const breakSeal = s =>"),
("    if (!f.gr && f.p.y - floor(f.p.x, f.p.z) > 2.6 && (d > 4.2","    if (!t2 && E.cfg.fw && !pro && know('shot') && free(f) && f.en >= 5) { const t3 = lock(30); if (t3 && (f.gr || t3.p.y - f.p.y > -2.4)) return acts.shot(); } // out of reach of the fist: the same touch throws light\n    if (!f.gr && f.p.y - floor(f.p.x, f.p.z) > 2.6 && (d > 4.2"),
("E.pill(f, forms1, pro ? 0 : power1());","E.pill(f, forms1, pro ? 0 : power1()); E.hand(dt, { calm: !(foes || mo.war > 0 || wing.on || pro), full: f.hp > 88, up: canUp() });"),
("' تجدها في زرّ المهارة.'","' تجدها بين مهاراتك.'"),
])
E('g3/grow.js',[
("زرّ «طلقة»: شظيّة ضوءٍ تلاحق أقرب عدوّ.","شظيّة ضوءٍ تلاحق أقرب عدوّ. تجدها بين مهاراتك، وتنطلق وحدها إن ضربتَ وعدوّك بعيد."),
("زرّ «خاصّة»: كلّ بطلٍ وضربته. تحتاج طاقة.","لكلّ بطلٍ ضربته. تجدها بين مهاراتك باسم «خاصّة»، وتحتاج طاقة."),
("اشحن النواة ثمّ اضغط «تحوَّل» واختر الهيئة.","اضغط «شحن» مطوّلًا حتّى يصير الزرّ «تحوَّل»، ثمّ المسه. تدوم في القتال، وتخمد سريعًا بعيدًا عنه."),
("اضرب حتّى يمتلئ الإطار ثمّ اضغط «القاضية».","اضرب حتّى يمتلئ الإطار حول صورتك، ثمّ اضغط «القاضية»."),
])
E('g3/power.js',[("t: 'الهيئة الأولى. لا تستهلك النواة'","t: 'هيئتك الأولى. لا تأخذ من النواة شيئًا'")])
SVG=lambda p:f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
E('index.src.html',[
('<button id="ki" aria-label="شحن">','<button id="skl" hidden aria-label="المهارات">'+SVG('<path d="M12 2.600l1.700 4.700 4.700 1.700-4.700 1.700L12 15.400l-1.700-4.700L5.600 9l4.700-1.700z"/><path d="M18.500 14.500l.9 2.400 2.400.9-2.400.9-.9 2.400-.9-2.400-2.400-.9 2.400-.9zM6 15l.7 1.800 1.800.7-1.800.7L6 20l-.7-1.800-1.800-.7 1.800-.7z"/>')+'<span>مهارات</span><i id="skD"></i></button><button id="cor" hidden aria-label="الشحن والتحوّل">'+SVG('<path d="M12 2c4 4 6 7 6 11a6 6 0 0 1-12 0c0-2 1-4 3-5 0 2 1 3 2 3 1-3 0-6 1-9z"/><path d="M12 13.500c1.500 1.500 2 2.400 2 3.500a2 2 0 0 1-4 0c0-1.100.5-2 2-3.500z"/>')+'<span id="corT">شحن</span></button><button id="ki" aria-label="شحن">'),
('<div id="wt">','<div id="wt"><button id="mnB" aria-label="القائمة">'+SVG('<path d="M4 7h16M4 12h16M4 17h16"/>')+'</button>'),
])
c=open('ui.css',encoding='utf8').read()
c+='''
/* few buttons: what the thumb needs now, and nothing else */
:root{--sr:max(0px,calc(env(safe-area-inset-right) - 16px))}
#btns{right:calc(14px + var(--sr))}#fms{right:calc(14px + var(--sr));bottom:min(calc(268px*var(--bs,1)),calc(var(--h,400px) - 134px*var(--bs,1)))}#mini{right:calc(12px + var(--sr));pointer-events:auto}#wt{right:calc(130px + var(--sr))}
#skl,#cor,#mnB{display:none!important}
.few #btns #skl:not([hidden]),.few #btns #cor:not([hidden]),.few #wh #mnB{display:grid!important}
.few #btns #ki,.few #btns #form,.few #btns #ult:not(.rdy),.few #btns.duel #chg,.few #btns:not(.fan) .sf,.few #btns.calm #grd,.few #wh #eat.full,.few #wt:not(.open) button:not(#mnB){display:none!important}
#btns #skl{right:82px;bottom:82px;width:68px;height:68px;border-color:#9fe8ff;background:radial-gradient(circle at 50% 26%,#2f5878f0,#0f0d20ec 76%)}
#skD{display:flex;gap:3px;margin-top:3px}#skD b{width:5px;height:5px;border-radius:50%;background:#ffffff33}#skD b.y{background:#9fe8ff;box-shadow:0 0 5px #9fe8ff}
#btns #cor{right:154px;bottom:78px;width:66px;height:66px;border:0;background:conic-gradient(var(--k,#ffb45c) calc(var(--u,0)*1%),#2a2448 0);box-shadow:0 0 0 1.5px var(--gold),0 0 0 5px #0b0a1955}
#btns #cor::before{content:"";position:absolute;inset:6px;border-radius:50%;background:radial-gradient(circle at 50% 26%,color-mix(in srgb,var(--k,#ffb45c) 34%,#1a1636),#0b0a19 78%)}
#cor svg,#cor span{position:relative}#btns #cor.on{transform:scale(1.08);filter:brightness(1.35)}
#btns #cor.rdy{box-shadow:0 0 0 2px #fff,0 0 24px 5px var(--k);animation:beat .7s infinite alternate}#btns #cor.in::before{background:radial-gradient(circle at 50% 26%,color-mix(in srgb,var(--k) 72%,#fff),color-mix(in srgb,var(--k) 46%,#0b0a19) 78%)}
#btns #cor.low{animation:sos .4s infinite alternate}
.few #btns #chg{right:8px;bottom:106px}.few #btns.duel #shot{right:8px;bottom:106px;width:62px;height:62px}.few #btns #ult{right:76px;bottom:158px;width:72px;height:72px}
.few #btns.fan .sf{right:var(--fx);bottom:var(--fy);width:58px;height:58px;animation:fanin .16s cubic-bezier(.2,1.4,.4,1) both;z-index:2}.few #btns .solo{right:82px;bottom:82px;width:66px;height:66px}
.few #btns.fan #chg,.few #btns.fan #cor,.few #btns.fan #ult,.few #btns.fan #grd,.few #btns.fan.duel #shot{opacity:0;pointer-events:none}
.few #btns.fan #skl{border-color:#fff;box-shadow:0 0 0 2px #fff8,0 0 22px #9fe8ff}
.few #btns .hot{border-color:#fff;filter:brightness(1.6);scale:1.22;box-shadow:0 0 24px #fff}
@keyframes fanin{from{opacity:0;transform:translate(24px,20px) scale(.4)}}
.few #wh #use{right:calc(248px*var(--bs,1) + var(--sr));bottom:70px}
#wh #mnB{position:relative}#mnB.new::after{content:"";position:absolute;left:-2px;top:-2px;width:13px;height:13px;border-radius:50%;background:#ffd35c;border:2px solid #0b0a19}
'''
open('ui.css','w',encoding='utf8').write(c)
