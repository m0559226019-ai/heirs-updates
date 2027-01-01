from ed30 import E
E('g3/hand.js',[
("const SK = ['shot', 'beam', 's1', 's2', 's3'], OUT = { 1: [90, 90], 2: [90, 140], 3: [90, 172], 4: [92, 202], 5: [92, 214] };",
 "const SK = ['shot', 'beam', 's1', 's2', 's3'], SLOT = [[268, 52], [257, 121], [222, 181], [168, 225]], USE = { 2: [1, 2], 3: [1, 2, 3], 4: [0, 1, 2, 3] }; // where the open skills lie: outside the other buttons, so nothing is covered"),
("let fan = false, fanT = 0,","let fan = false, fanT = 0, war = 0, kept = false,"),
("B.classList.toggle('fan', v); if (!v) heat(null); }","B.classList.toggle('fan', v); document.body.classList.toggle('fanned', v); if (!v) heat(null); }"),
("act(k); fanT = 5; if (k !== 'shot') open(false); }","act(k); fanT = 5; }"),
("if (fan) fanT = k === 'shot' ? 5 : .06; }, true);","fanT = 5; }, true);"),
("was = fan && fanT > .1; far = 0;","was = fan; far = 0;"),
("if (u === 'pointercancel') return open(false); if (k) { pick(k); open(false); } else if (far > 22 || was) open(false); });",
 "if (u === 'pointercancel') return was || open(false); if (k) { pick(k); if (!was) open(false); return; } if (far > 22 || was) open(false); kept = fan; });"),
("C.classList.add('on'); open(false); clearTimeout(tm);","C.classList.add('on'); clearTimeout(tm);"),
("sync(dt, { calm, full, up }) {","sync(dt, { calm, full, up, fight }) {"),
("const all = SK.filter(k => !(d && k === 'shot') && !$(k).hidden), f","let all = SK.filter(k => !(d && k === 'shot') && !$(k).hidden); if (all.length > 4) all = all.slice(-4); const f"),
("const [a0, a1] = OUT[all.length] || [0, 0]; for (const q of SK)","const at = USE[all.length] || []; for (const q of SK)"),
("if (i < 0) continue; const an = (all.length > 1 ? a0 + (a1 - a0) * i / (all.length - 1) : a0) * Math.PI / 180, r = 108; e.style.setProperty('--fx', 116 - Math.cos(an) * r - 28 + 'px'); e.style.setProperty('--fy', 116 + Math.sin(an) * r - 28 + 'px'); }",
 "if (i < 0 || all.length < 2) continue; const [x, y] = SLOT[at[i]]; e.style.setProperty('--fx', x - 28 + 'px'); e.style.setProperty('--fy', y - 28 + 'px'); }"),
("      if (fan && (fanT -= dt) < 0) open(false);","      // in a fight the skills stay open until he closes them; a few quiet seconds later they fold by themselves, and the next fight finds them as he left them\n      { const w0 = war > 0; war = d || fight ? 5 : Math.max(0, war - dt); if (war > 0 && !w0 && kept) open(true); if (w0 && war <= 0) fanT = .5; }\n      if (fan && war <= 0 && (fanT -= dt) < 0) open(false);"),
])
E('g3/hand.js',[("e.classList.toggle('solo', i >= 0 && all.length === 1);","e.classList.toggle('solo', i >= 0 && all.length === 1); e.classList.toggle('spare', i < 0);")])
E('g3/rpg.js',[
("E.hand(dt, { calm: !(foes || mo.war > 0 || wing.on || pro),","E.hand(dt, { fight: foes > 0, air: wing.on, calm: !(foes || mo.war > 0 || wing.on || pro),"),
("const fast = m > .6 && (mo.run2 || E.cfg.as && sprint > 1.1 && !foes) && stam > 1; if (fast && foes) stam -= dt * 9;",
 "if (stam <= 1) mo.tired = 1; else if (stam > 26) mo.tired = 0; const rn = !!E.cfg.rn && m > .1, fast = (rn || m > .6 && mo.run2) && !mo.tired; mo.fast = fast; if (fast && foes) stam -= dt * 9;"),
("let to = m < .06 || stuck ? 0 : m < .5 ? 1.3 + m * 2.4 : fast ? 12 : 4.2 + (m - .5) * 6.6;","let to = m < .06 || stuck ? 0 : fast ? 12 : rn ? 7.5 : m < .5 ? 1.3 + m * 2.4 : 4.2 + (m - .5) * 6.6;"),
("f.st === 'idle' && !mo.run2 ? 24 : 5))","f.st === 'idle' && !mo.run2 && !(mo.fast && foes) ? 24 : 5))"),
("s: 'اركض نحو الدخان. كلّما دفعتَ العصا أكثر ازددتَ سرعة'","s: 'اذهب نحو الدخان. المس زرّ «جري» مرّةً فتركض مهما حرّكتَ العصا قليلًا'"),
])
E('g3/game.js',[
("tk: 1, fw: 1 }; try","tk: 1, fw: 1, rn: 0 }; try"),
("choice('عَدْوٌ تلقائي', 'as', yn), ",""),
("const hand = makeHand({","// one touch and he runs, however little the stick is pushed; another touch and he walks again\nconst runTo = v => { cfg.rn = v ? 1 : 0; $('run').classList.toggle('yes', !!v); $('run').setAttribute('aria-pressed', !!v); }; runTo(cfg.rn); $('run').addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); startAudio(); sfx.ui(); runTo(!cfg.rn); keepCfg(); buzz(12); if (inWorld) rpg.toast(cfg.rn ? 'الجري مفعّل' : 'عُدتَ إلى المشي', 1100); });\nconst hand = makeHand({"),
])
s=open('g3/game.js',encoding='utf8').read()
a="if (e.code === 'KeyT') return strip(!stripOn);";assert s.count(a)==1
s=s.replace(a,a+" if (e.code.startsWith('Shift') && mode === 'world') return $('run').dispatchEvent(new Event('pointerdown'));");open('g3/game.js','w',encoding='utf8').write(s)
E('index.src.html',[('<div id="pad"><div id="nub"></div></div>','<div id="pad"><div id="nub"></div></div><button id="run" aria-label="جري" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="14.800" cy="4.300" r="2"/><path d="M13.200 8.200L9.400 9.600 7.800 12.600M13.200 8.200l2.300 3.600 3.500.8M13.200 8.200l-1.600 5.200 3.200 2.800-.6 5M11.300 14l-1.900 3.300-4.400.5"/></svg><span>جري</span></button>')])
s=open('ui.css',encoding='utf8').read()
import re
a=".few #btns.fan #chg,.few #btns.fan #cor,.few #btns.fan #ult,.few #btns.fan #grd,.few #btns.fan.duel #shot{opacity:0;pointer-events:none}\n";assert s.count(a)==1
s=s.replace(a,"")
s+='''.few #btns .spare{display:none!important}.few #btns.duel #shot.spare{display:grid!important}
.few.fanned #wh #use{right:calc(316px*var(--bs,1) + var(--sr))}
#run{display:none;position:fixed;left:158px;bottom:78px;width:54px;height:54px;border-radius:50%;place-content:center;justify-items:center;touch-action:none;border:1.5px solid var(--gold);background:radial-gradient(circle at 50% 26%,#3b3268d0,#0f0d20e0 74%);opacity:var(--op,.9);padding:0}
.world #run{display:grid}#run svg{width:25px;height:25px;fill:none;stroke:#ffeec4;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}#run circle{fill:#ffeec4;stroke:none}#run span{font:700 10.5px/1 Cairo,sans-serif;color:#f0e2c0}
#run.yes{border-color:#fff;background:radial-gradient(circle at 50% 26%,#b8fff2,#1fb8a4 58%,#0b4f55);box-shadow:0 0 0 2px #7ff5e655,0 0 18px #46f0d8aa}#run.yes svg{stroke:#04211f}#run.yes circle{fill:#04211f}#run.yes span{color:#04211f}
'''
open('ui.css','w',encoding='utf8').write(s)
