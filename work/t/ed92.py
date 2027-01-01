import sys; sys.path.insert(0,'/home/claude')
from ed30 import E
G='/home/claude/g9/'
# ---- game.js: acted scenes, names with a role
E(G+'game.js',[
("import { makeCut } from './cut.js';","import { makeCut } from './cut.js';\nimport { makeActs } from './acts.js';\nimport { PLAYS } from './plays.js';\nimport { label } from './who.js';"),
("const film = async make => { GU.fade.value = 1; if (make) {","const play = async (name, lines, q = 0) => { if (!PLAYS[name] || cut || !inWorld) return false; try { await film(makeActs(PLAYS[name], lines || [], w => label(w, q)), 1); return true; } catch (e) { console.error('scene ' + name, e); if (cut) { try { cut.end(); } catch (e2) { } cut = null; } rpg.hide(false); $('film').hidden = true; document.body.classList.remove('film'); GU.fade.value = 0; mode = 'world'; return false; } };\nconst film = async (make, act = 0) => { GU.fade.value = 1; if (act) $('lm').textContent = 'لحظة…'; else if (make) {"),
("cut = (make || makeCut)({ galaxy: rpg.galaxy(),  speech,","cut = (make || makeCut)({ galaxy: act ? null : rpg.galaxy(), scaleOf: id => (NPC[id.slice(2)] || {}).s || 1, speech,"),
("await need(cut.names, k => { $('lm').textContent = `يجري تجهيز الافتتاحية… ${Math.round(k * 100)}%`; });","if (!cut.names.every(has)) $('load').hidden = false; await need(cut.names, k => { $('lm').textContent = act ? 'لحظة…' : `يجري تجهيز الافتتاحية… ${Math.round(k * 100)}%`; });"),
("filmOnly = 0; await film(only === 2 ? makeTidings : null); if (only) return home();","filmOnly = 0; await film(only === 2 ? makeTidings : null); if (only !== 2) await play('night'); if (only) return home();"),
("const [w, s] = lines[li], who2 = CH[w] || NPC[w] || (NPC['f_' + w]); $('tw').textContent = who2 ? who2.n : WHO[w] || '';","const [w, s] = lines[li], lb = label(w, rpg && inWorld ? rpg.save().q : 0); $('tw').textContent = lb ? lb[0] : ''; $('tr').textContent = lb && lb[1] || '';"),
("NPC['f_' + w] ? null : NPC[w] ? 'n_' + w :","NPC['f_' + w] ? null : NPC[w] && !NPC[w].md ? 'n_' + w :"),
("$('tw').style.color = CH[w] ? CH[w].forms[0].c : w === 'me' ? '#4fead6' : '#ffd35c';","$('tw').style.color = lb && lb[2] || '#ffd35c';"),
("spawn, drop, show, say, bam, talk, set, open,","spawn, drop, show, say, bam, talk, play, set, open,"),
])
# ---- cut.js: the opening tells only of the star, the heirs and the land. The guardian waits for the lighthouse.
s=open(G+'cut.js',encoding='utf8').read()
i=s.index("    { d: 6.5, hr: 1, cap: [[.3, 2.7, 'وكان للنجم حارسٌ واحد.']"); j=s.index("    { d: 5.6, hr: 1, cap: [[.4, 4.6, 'حتّى جاءت"); s=s[:i]+s[j:]
i=s.index("    { d: 6.6, hr: 0, mu: 'void', cap: [[.2, 2.6, 'أمّا الحارس…"); j=s.index("  ];\n  const next = ()"); s=s[:i]+s[j:]
s=s.replace("return { names: ['kusuf', 'shihab', 'nowara', 'saqr', 'sakhr', 'ramad', 'n_borai', mobModel('shade', 'hush')]","return { names: ['shihab', 'nowara', 'saqr', 'sakhr', 'ramad']")
open(G+'cut.js','w',encoding='utf8').write(s)
# ---- cast.js: a face held for a scene, a mouth that speaks in any pose
E(G+'cast.js',[
("else if (e === 4) t = { blink: bl, joy: .8 };","else if (e === 4) t = { blink: bl, joy: .8 }; if (this.say && e !== 3) { this.lip += dt * 10; t.open = Math.max(0, Math.sin(this.lip) * .5 + Math.sin(this.lip * 1.73) * .35 + .12) * .75; } if (this.ex) { const x = EX[this.ex]; if (x) for (const k in x) t[k] = Math.max(t[k] || 0, x[k]); }"),
("/* a move is a list of","const EX = { sad: { bsad: .9, blink: .12 }, joy: { joy: .85 }, ang: { ang: .5, bang: .9 }, wow: { open: .30, bsad: .25 }, cry: { bsad: 1, blink: .42, shout: .12 }, off: { blink: .30 } }; // faces of the acted scenes\n/* a move is a list of"),
])
# ---- mobs.js: people who walk, and people without a light
E(G+'mobs.js',[
("export const makeNpc = id => { const A = new Actor('n_' + id); A.play(id.length % 2 ? 'rest2' : 'rest', 1); return { root: A.root, A, anim(t, talk, dt) { A.play(talk ? 'talk' : id.length % 2 ? 'rest2' : 'rest'); A.pose(t, dt); A.mood(dt);","export const makeNpc = id => { const A = new Actor('n_' + id), ph = Math.random() * 9; A.play(id.length % 2 ? 'rest2' : 'rest', 1); return { root: A.root, A, anim(t, talk, dt, run = 0) { A.play(talk ? 'talk' : run || id.length % 2 === 0 ? 'rest' : 'rest2'); A.pose(t + ph, dt, run); A.mood(dt);"),
])
# ---- saga.js: words after a step, and which steps are acted
E(G+'saga.js',[
("import { RETELL } from './tale9.js';","import { RETELL } from './tale9.js';\nimport { STAGED } from './plays.js';"),
("if (k === 'p') s.pre = l; else if","if (k === 'x') s.x = l; else if (k === 'p') s.pre = l; else if"),
("if (m = l.match(/^#(\\d+)([pqd]?)$/))","if (m = l.match(/^#(\\d+)([pqdx]?)$/))"),
("if (m[2] && m[2] !== 'd' && s.k","if ((m[2] === 'p' || m[2] === 'q') && s.k"),
("retell(RETELL); for","retell(RETELL); for (const k in STAGED) { const [q, s] = k.split(':'); if (MAIN[q] && MAIN[q].s[+s]) MAIN[q].s[+s].play = STAGED[k]; else ODD.push('stage ' + k); } for"),
])
