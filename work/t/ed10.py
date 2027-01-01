from ed4 import ed
ed('/home/claude/g3/game.js',[
("import { sfx, startAudio,","import { link, newCode } from './net.js';\nimport { sfx, startAudio,"),
# rules of a shared duel
("const hurt = (o, dmg, push, heavy, quiet) => { const kick = push;","let N = null; // the shared duel, when there is one: each phone rules its own fighter, and blows travel between them\nconst hurt = (o, dmg, push, heavy, quiet, far) => { const kick = push; if (N && o.player && !far) return false;"),
("  dmg *= form(f).m / (1 + o.form * .1) * (o.player ? (.5 + lv * .65) / (fight.pow || 1) : fight.pow || 1); o.hp = Math.max(0, o.hp - dmg);","  if (!far) dmg *= form(f).m / (1 + o.form * .1) * (N ? 1 : o.player ? (.5 + lv * .65) / (fight.pow || 1) : fight.pow || 1); if (N && !far) N.tell('h', [+dmg.toFixed(2), +kick.x.toFixed(1), +kick.y.toFixed(1), +kick.z.toFixed(1), heavy ? 1 : 0, quiet ? 1 : 0]); o.hp = Math.max(N && !o.player ? .5 : 0, o.hp - dmg);"),
("if (o.hp <= 0) ko(f, o);\n  return true;","if (o.hp <= 0) { if (N) N.tell('k'); ko(f, o); }\n  return true;"),
("if (f.player && o.st === 'atk' && o.t < atkT(o)[0] && dist() < 4) { slowP = .55;","if (f.player && o.st === 'atk' && o.t < atkT(o)[0] && dist() < 4) { slowP = N ? 0 : .55;"),
("if (f.player && o.d.sp === 'beam'","if (!N && f.player && o.d.sp === 'beam'"),
("if (f.d.sp === 'beam') { if (o.d.sp === 'beam'","if (f.d.sp === 'beam') { if (!N && o.d.sp === 'beam'"),
("const transform = f => { const o = foe(f), i = f.form + 1; if (mode !== 'play') return;","const transform = (f, far) => { const o = foe(f), i = Math.min(f.maxForm, f.form + 1); if (mode !== 'play') return; if (N && !far) N.tell('f');"),
("const lv = fight.lv, d = k * form(f).m / (1 + o.form * .1) * (o.player ? (.5 + lv * .65) / (fight.pow || 1) : fight.pow || 1); o.hp = Math.max(0, o.hp - d);","const lv = fight.lv, d = k * form(f).m / (1 + o.form * .1) * (N ? 1 : o.player ? (.5 + lv * .65) / (fight.pow || 1) : fight.pow || 1); o.hp = Math.max(N && !o.player ? .5 : 0, o.hp - d);"),
("const finale = f => { const o = foe(f); if (mode !== 'play' || f.ul < 100 || !(free(f) || f.st === 'shot')) return; f.ul = 0;","const finale = (f, far) => { const o = foe(f); if (mode !== 'play' || !far && (f.ul < 100 || !(free(f) || f.st === 'shot'))) return; if (N && !far) N.tell('u'); f.ul = 0;"),
("if (o.hp <= 0) ko(f, o); }); };","if (o.hp <= 0) { if (N) N.tell('k'); ko(f, o); } }); };"),
("brain(dt); if (mode === 'play') step(P, dt); if (mode === 'play') step(B, dt);","if (N) N.before(dt); else brain(dt); if (mode === 'play') step(P, dt); if (mode === 'play') { step(B, dt); if (N) N.after(dt); }"),
("  const end = () => { if (w && ctx.world) return ctx.next();","  const end = () => { if (N) return N.over(w); if (w && ctx.world) return ctx.next();"),
("ui('or', async () => { const x = ctx,","ui('or', async () => { if (N) return N.again(); const x = ctx,"),
("ui('om', () => ctx.world ? ctx.back() : home());","ui('om', () => N ? N.quit() : ctx.world ? ctx.back() : home());"),
("ui('quit', () => ctx && ctx.world ? ctx.back() : home());","ui('quit', () => N ? N.quit() : ctx && ctx.world ? ctx.back() : home());"),
("/* settings */\nconst skinUi","""/* duels over the internet */
const STS = ['idle', 'charge', 'dash', 'atk', 'hurt', 'fly', 'beamup', 'beam', 'shot', 'cine'], r2 = v => Math.round(v * 100) / 100;
const makeShared = (L, host, hero, ar) => {
  const S = { L, host, hero, ar, foe: null, mine: 0, hers: 0, wins: [0, 0], q: [], seq: 0, seen: -1, out: 0, tg: null, tv: V(), age: 0, last: '' };
  S.tell = (k, d) => L.send(d === undefined ? { k } : { k, d });
  S.state = () => { const f = P; L.send({ k: 's', n: S.seq++, a: [r2(f.p.x), r2(f.p.y), r2(f.p.z), r2(f.v.x), r2(f.v.y), r2(f.v.z), r2(f.dir.x), r2(f.dir.z), STS.indexOf(f.st), r2(f.t), f.combo, f.fin || 's', f.alt ? 1 : 0, f.form, r2(f.hp), Math.round(f.en), Math.round(f.core), Math.round(f.ul), f.inv > 0 || mode !== 'play' ? 1 : 0, r2(f.aim.x), r2(f.aim.y), r2(f.aim.z), f.hv || ''] }, true); };
  S.hear = m => { if (N !== S) return; switch (m.k) {
    case 'bye': return S.lost('bye');
    case 'hi': S.foe = CH[m.d.h] ? m.d.h : 'kusuf'; if (!host) { S.ar = AR[m.d.a] ? m.d.a : 'desert'; S.tell('hi', { h: S.hero, a: S.ar }); } return S.begin();
    case 'on': S.hers = 1; return S.go && S.go();
    case 'r': S.want = 1; $('os').textContent = S.rs ? '' : 'خصمك يطلب نِزالًا آخر.'; return S.rs && S.begin();
    case 's': if (m.n > S.seen || m.n < S.seen - 200) { S.seen = m.n; S.take(m.a); } return;
    case 'h': if (mode === 'play' && m.d.length === 6 && m.d.every(Number.isFinite)) hurt(P, clamp(m.d[0], 0, 40), V(clamp(m.d[1], -50, 50), clamp(m.d[2], -50, 50), clamp(m.d[3], -50, 50)), !!m.d[4], !!m.d[5], true); return;
    case 'k': if (mode === 'play') { B.hp = 0; ko(P, B); } else if (mode === 'scene') S.q.push('k'); return;
    case 'u': case 'f': S.q.push(m.k); return; } };
  S.take = a2 => { if (!B || !['play', 'scene'].includes(mode) || a2.length < 23 || !a2.slice(0, 11).every(Number.isFinite)) return; const f = B, st = STS[a2[8]] || 'idle'; S.tg = S.tg || V(); S.tg.set(a2[0], a2[1], a2[2]); S.tv.set(a2[3], a2[4], a2[5]); S.age = 0; if (mode !== 'play') return; if (f.p.distanceTo(S.tg) > 6 && st !== 'dash' && st !== 'fly') { f.p.copy(S.tg); if (st === 'idle') { mid(f, a); fx.shock(a, '#ffffff', 1.4, .2); sfx.blink(); } }
    f.combo = a2[10] | 0; f.fin = String(a2[11]); f.alt = !!a2[12]; f.hv = ['hurtA', 'hurtB', 'hurtC'].includes(a2[22]) ? a2[22] : 'hurtA'; f.hp = clamp(a2[14], .5, 100); f.en = a2[15]; f.core = a2[16]; f.ul = a2[17]; f.inv = a2[18] ? .25 : 0; const fresh = st !== f.st || a2[9] < f.t - .2;
    if (fresh && st !== 'cine') { const k = st + ':' + f.combo; if (st === 'shot') { f.st = 'idle'; f.en = 50; const al = f.alt; f.alt = !al; shoot(f); f.alt = al; } else { set(f, st); if (st === 'atk') sfx.swing(); if (st === 'dash') { sfx.dash(); mid(f, a); fx.ring(a, form(f).c, 2.6, f.dir, .3); } if (st === 'beamup') { sfx.gather(); say(f.d.spn, 900); } if (st === 'beam') { f.n = 0; f.aim.set(a2[19], a2[20], a2[21]).normalize(); sfx.beam(); } } f.t = clamp(a2[9], 0, 3); if (st === 'atk' && f.t > atkT(f)[0]) f.hit = 0; }
    if (f.form !== a2[13] && a2[13] >= 0 && a2[13] <= f.maxForm && !S.q.length && (S.fw = (S.fw || 0) + 1) > 20) { f.form = a2[13]; f.m.setForm(f.form); S.fw = 0; } };
  S.before = dt => { if (S.q.length) { const k = S.q.shift(); if (k === 'u') finale(B, 1); else if (k === 'f') transform(B, 1); else if (k === 'k') { B.hp = 0; ko(P, B); } } };
  S.after = dt => { if (!S.tg || mode !== 'play') return; S.age += dt; a.copy(S.tv).multiplyScalar(Math.min(S.age, .12)).add(S.tg); const d = B.p.distanceTo(a); B.p.lerp(a, d > 9 ? 1 : 1 - Math.exp(-dt * (d > 2 ? 22 : 15))); if (B.st !== 'atk') B.v.copy(S.tv); };
  S.beat = dt => { S.out -= dt; if (S.out <= 0 && P && ['play', 'scene', 'end'].includes(mode)) { S.out = L.direct ? 1 / 30 : 1 / 12; S.state(); } else if (S.out < -1) { S.out = 0; S.tell('z'); } };
  S.begin = async () => { S.want = S.rs = 0; S.hers = 0; S.tg = null; S.seen = -1; S.q.length = 0; $('lm').textContent = 'يجري تجهيز النِّزال…'; $('load').hidden = false; $('net').hidden = true; await need([S.hero, S.foe]); if (N !== S) return; fight = { p: S.hero, e: S.foe, a: S.ar, lv: .5, mf: 9, ef: 1, mu: 'duel' }; setup(S.hero, S.foe, S.ar); P.maxForm = CH[S.hero].forms.length - 1; B.maxForm = CH[S.foe].forms.length - 1; if (!host) { P.p.x = 4; B.p.x = -4; P.dir.x = -1; B.dir.x = 1; } ctx = { sp: P, tune: 'duel' }; ambience(AMB[S.ar] || {}); for (const q of [P, B]) q.p.y = ground(q.p.x, 0); open(''); mode = 'wait'; S.go = () => { if (!S.mine || !S.hers || mode !== 'wait') return; $('load').hidden = true; S.go = null; begin(); }; S.mine = 1; S.tell('on'); S.go(); };
  S.over = w => { S.wins[w ? 0 : 1]++; ctx.sp = w ? P : B; ctx.over = 1; mode = 'talk'; open('over'); $('ot').textContent = w ? 'النصر' : 'الهزيمة'; $('os').textContent = S.want ? 'خصمك يطلب نِزالًا آخر.' : `النتيجة: أنت ${S.wins[0]} وخصمك ${S.wins[1]}`; $('on').hidden = true; $('om').textContent = 'مغادرة الغرفة'; };
  S.again = () => { if (S.rs) return; S.rs = 1; S.tell('r'); if (S.want) return S.begin(); $('os').textContent = 'في انتظار موافقة خصمك…'; };
  S.quit = () => { N = null; L.leave(); home(); };
  S.lost = why => { if (N !== S) return; N = null; L.leave(); const alone = !S.foe; $('load').hidden = true; home(); lobby(); netSay(why === 'bye' ? 'غادر خصمك الغرفة.' : why === 'relay' ? 'تعذّر الوصول إلى خادم الربط. تحقّق من اتصالك بالإنترنت، ثمّ حاول مجددًا.' : alone ? 'لم نستطع الوصول إلى خصمك. حاولا مجددًا.' : 'انقطع الاتصال بخصمك.'); };
  return S; };
const netSay = t => { $('ntT').textContent = t; }, chips = l => $('ntF').replaceChildren(...l), chip = (t, fn) => { const x = document.createElement('button'); x.className = 'chip'; x.textContent = t; x.onclick = () => { sfx.ui(); fn(); }; return x; }, wide = (t, fn, main) => { const x = document.createElement('button'); x.textContent = t; x.className = main ? 'main' : 'sub'; x.onclick = () => { startAudio(); sfx.ui(); fn(); }; return x; };
const lobby = () => { open('net'); netSay('تنازل صديقًا على هاتفٍ آخر: يفتح أحدكما غرفةً ويرسل رمزها إلى الآخر.'); $('ntC').hidden = $('ntI').hidden = true; $('ntF').style.display = ''; chips(Object.keys(CH).map(k => { const x = document.createElement('button'), g = document.createElement('img'); x.className = 'face'; x.setAttribute('aria-label', CH[k].n); g.src = face(k); g.alt = ''; x.append(g); x.style.setProperty('--k', CH[k].forms[0].c); x.setAttribute('aria-pressed', sel.p === k); x.onclick = () => { sel.p = k; sfx.ui(); lobby(); }; return x; })); $('ntB').replaceChildren(wide('افتح غرفة', hostRoom, 1), wide('ادخل برمز', askCode), wide('رجوع', home)); };
const joinUp = (code, host) => { const S = makeShared(null, host, sel.p, sel.a); if (N) N.quit(); N = S; let ref = null; S.L = null; link(code, host, { say: s => { if (N !== S) return; if (s === 'open') netSay(host ? 'أرسل هذا الرمز إلى صديقك، وانتظر دخوله:' : 'يجري البحث عن الغرفة…'); if (s === 'found') netSay('وُجد خصمك. يجري وصل الهاتفين…'); if ((s === 'direct' || s === 'relay') && host) S.tell('hi', { h: S.hero, a: S.ar }); }, word: m => S.hear(m), lost: w => S.lost(w) }).then(l => { ref = l; if (N !== S) return l.leave(); LK.set(S, l); }).catch(() => S.lost('relay')); };
const LK = new WeakMap();
const cancelRoom = () => { const S = N; N = null; const l = S && LK.get(S); l && l.leave(); lobby(); };
const hostRoom = () => { const code = newCode(); netSay('يجري فتح الغرفة…'); $('ntC').textContent = code; $('ntC').hidden = false; chips([]); $('ntB').replaceChildren(wide('إلغاء', cancelRoom)); joinUp(code, true); };
const askCode = () => { netSay('اكتب الرمز المكوّن من ستة أرقام:'); $('ntC').hidden = true; const i = $('ntI'); i.hidden = false; i.value = ''; chips([]); const on = () => { const c = i.value.replace(/[٠-٩]/g, d => '٠١٢٣٤٥٦٧٨٩'.indexOf(d)).replace(/\\D/g, ''); if (c.length !== 6) return netSay('الرمز ستة أرقام.'); i.blur(); i.hidden = true; netSay('يجري البحث عن الغرفة…'); $('ntB').replaceChildren(wide('إلغاء', cancelRoom)); joinUp(c, false); }; $('ntB').replaceChildren(wide('دخول', on, 1), wide('رجوع', lobby)); i.focus(); };
ui('onl', () => lobby());

/* settings */
const skinUi"""),
])
s=open('g3/game.js').read()
# the link arrives after the shared duel is made
s=s.replace("S.tell = (k, d) => L.send(","const Q0 = { send() { }, leave() { }, direct: false }, lk = () => LK.get(S) || Q0; L = { send: (d, q) => lk().send(d, q), leave: () => lk().leave(), get direct() { return lk().direct; } };\n  S.tell = (k, d) => L.send(")
s=s.replace("let ref = null; S.L = null; link(","link(").replace(".then(l => { ref = l; if (N !== S)",".then(l => { if (N !== S)")
s=s.replace("if ((s === 'direct' || s === 'relay') && host) S.tell(","if ((s === 'direct' || s === 'relay') && host) setTimeout(() => S.tell(").replace("a: S.ar }); }, word:","a: S.ar }), 0); }, word:")
s=s.replace("const S = { L, host, hero, ar,","const S = { host, hero, ar,")
s=s.replace("const c2w = new T.Color('#ffffff'), frame = t =>","const c2w = new T.Color('#ffffff'); setInterval(() => { if (N && document.hidden) N.tell('z'); }, 1500); const frame = t =>")
s=s.replace("const tick = dt => { time.value += dt;","const tick = dt => { time.value += dt; if (N) N.beat(dt);",1)
s=s.replace("if (on('opts')) return $('opX').click();","if (on('opts')) return $('opX').click(); if (on('net')) { if (N) return cancelRoom(); return home(); }")
s=s.replace("window.G = { act,","window.G = { act, N: () => N, lobby, hostRoom, joinUp, sel,")
open('g3/game.js','w').write(s)
