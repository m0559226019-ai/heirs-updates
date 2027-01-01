import re
p='/home/claude/g3/game.js'; s=open(p).read()
def r(a,b,n=1):
    global s
    c=s.count(a)
    assert c>=1 if n==0 else c==n,(c,a[:90])
    s=s.replace(a,b)
r("import { skyPics } from './sky.js';","import { skyPics } from './sky.js';\nimport { makeStage } from './stage.js';\nimport { MARK, AMBI, limbs, regal } from './forms.js';")
r("pace = makePace(); let fx = null, rpg = null;","pace = makePace(); let fx = null, rpg = null, stage = null, after = null;")
# one card for the names of forms and final moves, and speed lines behind close-ups
r("let msgT; const say =","const title = (n, sub, c, c2, wk) => { const e = $('card'); e.classList.remove('on', 'wk'); if (!n) return; $('cdT').textContent = n; $('cdS').textContent = sub || ''; e.style.setProperty('--k', c); void e.offsetWidth; e.classList.toggle('wk', !!wk); e.classList.add('on'); }, rays = v => { $('lines').classList.toggle('on', !!v && !calm); };\nconst face = id => `./pic/${id}.webp`;\nlet msgT; const say =")
r("tag > 1 ? tag + ' ضربة' : ''","tag > 1 ? tag + (tag < 11 ? ' ضربات' : ' ضربة') : ''",2)
# state of a fighter
r("hp: 100, en: 50, core: 0, form: 0,","hp: 100, en: 50, core: 0, ul: 0, form: 0,")
r("m = build(id, d); scene.add(m.root); const p = V(x,","m = build(id, d); scene.add(m.root); const p = V(x,")
# blows
r("f.core = Math.min(100, f.core + dmg * 2.5); o.core = Math.min(100, o.core + dmg * 1.8);","f.core = Math.min(100, f.core + dmg * 2.5); o.core = Math.min(100, o.core + dmg * 1.8); f.ul = Math.min(100, f.ul + dmg * 1.35); o.ul = Math.min(100, o.ul + dmg * 1.0);")
r("  if (!quiet) { fx.shock(a, '#ffffff', heavy ? 4.5 : 1.3, .28);","  if (!quiet && MARK[f.id]) MARK[f.id](fx, a, c2b.copy(kick).normalize(), !!heavy, form(f).c, form(f).c2, f);\n  if (!quiet) { fx.shock(a, '#ffffff', heavy ? 4.5 : 1.3, .28);")
i=s.index("  if (o.hp <= 0) { set(o, 'fly'); mode = 'end';"); j=s.index("  return true; };",i)
s=s[:i]+"  if (o.hp <= 0) ko(f, o);\n"+s[j:]
r("const kick2 = k =>","const ko = (f, o) => { set(o, 'fly'); mode = 'end'; mt = 0; slow = .25; flash = .9; mid(o, a); fx.shock(a, form(f).c, 16, 1.2); fx.burst(a, form(f).c, 60, 24, .7, 1); sfx.boom(); who = f; if (o.player) sfx.lose(); else sting('win'); say(o.player ? 'سقطت…' : 'النصر!', 2600); };\nconst kick2 = k =>")
r("say('تفادي مثالي', 700)","say('مراوغة مثالية', 700)")
# waking and final moves are directed scenes
i=s.index("const transform = f =>"); j=s.index("const startClash = ")
s=s[:i]+"""const apart = (f, o, k) => { b.copy(o.p).sub(f.p).setY(0); if (b.length() < k) { if (b.lengthSq() < .01) b.copy(f.dir); o.p.copy(f.p).addScaledVector(b.normalize(), k); if (Math.hypot(o.p.x, o.p.z) > RAD - 1) { o.p.copy(f.p); f.p.addScaledVector(b, -k); } o.p.y = Math.max(o.p.y, ground(o.p.x, o.p.z)); f.p.y = Math.max(f.p.y, ground(f.p.x, f.p.z)); } };
const calmDown = (...l) => { shots.forEach(q => q.on = q.m.visible = false); shots = []; for (const f of l) { f.v.set(0, 0, 0); f.inv = 0; f.beam.hide(); } }, direct = (f, o, end) => { mode = 'scene'; tag = 0; $('combo').classList.remove('on'); after = () => { mode = 'play'; for (const q of [f, o]) { q.clip = null; q.ct = null; q.v.set(0, 0, 0); set(q, 'idle'); q.inv = .5; q.p.y = Math.max(q.p.y, ground(q.p.x, q.p.z)); } camP.copy(cam.position); end && end(); }; };
const transform = f => { const o = foe(f), i = f.form + 1; if (mode !== 'play') return; f.core = 0; f.hp = Math.min(100, f.hp + 16); calmDown(f, o); apart(f, o, 7); set(f, 'cine'); set(o, 'idle'); stage.wake(f, o, i, f.woke === i, () => { f.en = 100; }); f.woke = i; direct(f, o); };
const share1 = (f, o, k) => { const lv = fight.lv, d = k * form(f).m / (1 + o.form * .1) * (o.player ? (.5 + lv * .65) / (fight.pow || 1) : fight.pow || 1); o.hp = Math.max(0, o.hp - d); };
const finale = f => { const o = foe(f); if (mode !== 'play' || f.ul < 100 || !(free(f) || f.st === 'shot')) return; f.ul = 0; calmDown(f, o); apart(f, o, 8); set(f, 'cine'); set(o, 'idle'); f.p.y = ground(f.p.x, f.p.z); o.p.y = ground(o.p.x, o.p.z); let k = 24; stage.ult(f, o, () => share1(f, o, k), () => { share1(f, o, 1.5); k -= 1.5; }); direct(f, o, () => { f.p.x = clamp(f.p.x, -RAD, RAD); if (o.hp <= 0) ko(f, o); }); };
"""+s[j:]
r("say('اضغط بسرعة!', 1500)","say('اضغط بسرعة!', 1500)")
# the computer uses them too
r("  if (f.hp < 45 && f.form < f.maxForm && free(f) && f.hp > 0) return transform(f);","  if (f.hp < 45 && f.form < f.maxForm && free(f) && f.hp > 0) return transform(f);\n  if (f.ul >= 100 && free(f) && P.st !== 'fly' && R() < dt * (.35 + lv)) return finale(f);")
# time
r("music(tune()); if (inWorld) {","music(tune()); if (stage && stage.on) { if (stop > 0) { stop -= dt; return; } if (stage.step(dt)) { const k = after; after = null; k && k(); } return; } if (inWorld) {")
i=s.index("  else if (mode === 'cine') { who.t += dt;"); j=s.index("  else if (mode === 'clash') { bam(.22);",i); s=s[:i]+s[j:]
r("mode === 'cine' && mt < 1.7 ? .02 + mt * .03 : 0","0")
r("['play', 'cine', 'clash'].includes(mode)","['play', 'scene', 'clash'].includes(mode)")
r("const lens = dt => { inkT -= dt; GU.ink.value = inkT > .038 ? 1 : inkT > 0 ? 2 : 0;","const lens = dt => { inkT -= dt; GU.ink.value = inkT > .038 ? 1 : inkT > 0 ? 2 : 0; if (stage && stage.on) { split *= Math.exp(-dt * 9); GU.split.value = split; GU.blur.value = blurK = 0; GU.tm.value = time.value % 10; return; }")
r(": mode === 'cine' ? .8 : 0; if (mode !== 'cut')",": 0; if (mode !== 'cut')")
# body
r("  if (f.form && R() < .22) { mid(f, a); a.x += rnd(-.6, .6); a.y += rnd(-1, 1); a.z += rnd(-.6, .6); for (let i = 0; i < 7; i++) { a.x += rnd(-.16, .16); a.y += .11; fx.spark(a, V(), i % 2 ? '#ffffff' : form(f).c, .09, .16); } }\n","  if (dt > .001 && m.root.visible) { limbs(fx, f, dt, f.player || f.world ? 0 : 4, f.st === 'atk' || f.st === 'dash' || f.st === 'fly' && f.t < .5, form(f).c); if (f.form && AMBI[f.id]) AMBI[f.id](fx, f, f.p, form(f).c, form(f).c2, dt * 60 * (lvl > 2 ? .4 : 1)); }\n")
r("f.auraK || (f.form ? .42 : 0)","f.auraK || (f.form ? .58 : 0)")
# camera
r("cam.updateProjectionMatrix(); return; } if (inWorld) return rpg.camera(dt);","cam.updateProjectionMatrix(); return; } if (stage && stage.on) { const e = stage.view(dt); if (e) { camP.copy(e.p); camL.copy(e.l); cam.position.copy(camP); shaken(); cam.lookAt(camL); if (e.r) cam.rotateZ(e.r); rolled(); cam.fov = W < H ? e.f * 1.25 : e.f; cam.updateProjectionMatrix(); return; } } if (inWorld) return rpg.camera(dt);")
i=s.index("  else if (mode === 'cine') { const an = mt * .8 - .7"); j=s.index("  else if (mode === 'clash') { b.copy(P.p)",i); s=s[:i]+s[j:]
# bars, gauges, faces
r("const bars = {}; const bar = (i, v) => { v = Math.round(v * 2) / 2; if (bars[i] !== v) { bars[i] = v; $(i).style.transform = `scaleX(${v / 100})`; } };","const bars = {}; const bar = (i, v) => { v = Math.round(v * 2) / 2; if (bars[i] !== v) { bars[i] = v; const e = $(i), q = e.previousElementSibling; e.style.transform = `scaleX(${v / 100})`; if (q) q.style.transform = e.style.transform; } }, gauge = (id, v, col) => { v = Math.round(v); const k = id + v + col; if (bars[id] === k) return; bars[id] = k; const e = $(id); e.style.setProperty('--u', v); e.style.setProperty('--k', col); e.classList.toggle('rdy', v >= 100); }, who3 = (id, h) => { if (bars[id] !== h) { bars[id] = h; $(id).src = face(h); } };")
r("const hud = dt => { $('flash').style.opacity = flash * (calm ? .25 : .85); if (inWorld) {","const hud = dt => { $('flash').style.opacity = flash * (calm ? .25 : .85); if (stage && stage.on) { $('ctl').hidden = $('hud').hidden = $('wh').hidden = $('mark').hidden = true; document.body.classList.add('film'); return; } if (inWorld) { document.body.classList.remove('film');")
r("bar('bh', B.hp); bar('be', B.en);","bar('bh', B.hp); bar('be', B.en); who3('pf', P.id); who3('bf', B.id); gauge('pm', P.ul, form(P).c); gauge('bm', B.ul, form(B).c); gauge('ult', P.ul, form(P).c); $('form').style.setProperty('--k', form(P).c);")
r("$('lines').classList.toggle('on', !calm && (mode === 'cine' || mode === 'play' && P.st === 'dash')); document.body.classList.toggle('film', mode === 'cine');","$('lines').classList.toggle('on', !calm && mode === 'play' && P.st === 'dash'); document.body.classList.remove('film');")
r("screens = ['home', 'opts', 'tales', 'pick', 'over', 'talk', 'mapS', 'bag']","screens = ['home', 'opts', 'tales', 'pick', 'over', 'talk', 'mapS', 'bag', 'net']")
r("setup('shihab', 'shihab', 'valley'); P.p.set(0, ground(0, 0), 0);","setup('shihab', 'shihab', 'tower'); P.p.set(0, ground(0, 0), 0);")
r("rpg.begun() ? 'كمّل المغامرة' : 'ابدأ المغامرة'","rpg.begun() ? 'متابعة المغامرة' : 'ابدأ المغامرة'")
r("rpg.begun() ? 'وقفت عند: ' + rpg.name() : 'النجم الكبير اتكسر، وكل واحد لمس حتة منه ورث قوة. إلا شهاب، ورث نواة مشروخة بتكلمه.'","rpg.begun() ? 'توقّفتَ عند: ' + rpg.name() : 'انكسر النجم الأكبر، وكلُّ من لمس شظيةً منه ورث قوّة. أمّا شهاب فقد ورث نواةً مشروخة… تكلّمه.'")
r("$('chgT').textContent = v ? 'نط' : 'شحن'","$('chgT').textContent = v ? 'قفز' : 'شحن'")
r("'بيجهّز الرسومات…'","'يجري تجهيز الرسوم…'"); r("`بيجهّز الرسومات… ${","`يجري تجهيز الرسوم… ${"); r("'العالم ماقدرش يفتح على الجهاز ده. حدّث الصفحة وجرب تاني.'","'تعذّر فتح العالم على هذا الجهاز. حدِّث الصفحة وحاول مجددًا.'"); r("`بيجهّز الافتتاحية… ${","`يجري تجهيز الافتتاحية… ${"); r("`بيجهّز الأبطال… ${","`يجري تجهيز الأبطال… ${"); r("'بيجهّز المقاتلين…'","'يجري تجهيز المقاتلين…'"); r("'ملفات اللعبة ماتحملتش. اتأكد من النت وحدّث الصفحة.'","'تعذّر تحميل ملفات اللعبة. تأكّد من الاتصال ثم حدِّث الصفحة.'")
r("[[.1, 'سهل'], [.45, 'عادي'], [.95, 'صعب']]","[[.1, 'سهل'], [.45, 'متوسّط'], [.95, 'صعب']]")
# choose by face
i=s.index("const grp = (id, items, key) =>"); j=s.index("  if (P.id !== sel.p) { drop(P);",i)
s=s[:i]+"""const grp = (id, items, key, pic) => $(id).replaceChildren(...items.map(([v, n, col]) => { const x = document.createElement('button'); if (pic) { x.className = 'face'; x.setAttribute('aria-label', n); const g = document.createElement('img'); g.src = face(v); g.alt = ''; x.append(g); } else { x.textContent = n; x.className = 'chip'; } if (col) x.style.setProperty('--k', col); x.setAttribute('aria-pressed', sel[key] === v); x.onclick = () => { sel[key] = v; sfx.ui(); pick(); }; return x; })); const c = Object.entries(CH).map(([k, d]) => [k, d.n, d.forms[0].c]); grp('sp', c, 'p', 1); grp('se', c, 'e', 1); grp('sa', Object.entries(AR).map(([k, d]) => [k, d.n]), 'a'); grp('sd', [[.1, 'سهل'], [.45, 'متوسّط'], [.95, 'صعب']], 'lv'); const nm = k => `${CH[k].n} — ${CH[k].ult}`; $('spN').textContent = nm(sel.p); $('seN').textContent = nm(sel.e);
"""+s[j:]
r("say('قاتل!');","say('قاتِل!');")
# conversation with faces
r("$('tt').textContent = s; $('tw').style.color","$('tt').textContent = s; { const k = CH[w] ? w : NPC['f_' + w] ? null : NPC[w] ? 'n_' + w : w === 'me' ? 'shihab' : null, g = $('tp'); g.hidden = !k; $('talk').querySelector('.tb').classList.toggle('p', !!k); if (k) g.src = face(k); } $('tw').style.color")
r("w ? 'كسبت' : 'خسرت'","w ? 'النصر' : 'الهزيمة'"); r("w ? 'النواة بقت أقوى.' : 'اشحن وهو بعيد، واطلع وراه بالتفادي وسط ضرباته.'","w ? 'ازدادت النواة قوّة.' : 'اشحن طاقتك وهو بعيد، وراوغ أثناء ضرباته لتظهر خلفه.'"); r("ctx.world ? 'ارجع للعالم' : 'القايمة'","ctx.world ? 'عودة إلى العالم' : 'القائمة'")
r("sheet('قصص الأبطال', 'كل بطل له حكاية لوحده. خلّص الفصل عشان يفتح اللي بعده.',","sheet('قصص الأبطال', 'لكلّ بطلٍ حكايته. أنهِ الفصل لينفتح ما بعده.',")
r("card(`${CH[id].n}: ${q.t}`, `${q.intro} · خلصت ${deed.t[id] || 0} من ${q.s.length}`, () => tale(id))","withFace(card(`${CH[id].n}: ${q.t}`, `${q.intro} · أُنجز ${deed.t[id] || 0} من ${q.s.length}`, () => tale(id)), id)")
r("i < n ? 'خلصته. العبه تاني' : i === n ? `ضد ${CH[s.e].n}` : 'مقفول لحد ما تخلص اللي قبله'","i < n ? 'أُنجز. يمكنك إعادته' : i === n ? `في مواجهة ${CH[s.e].n}` : 'مغلق حتى تُنهي ما قبله'")
r("sheet('برج التحدي', `وصلت للدور ${deed.f} من 40. كل خمس أدوار فيه زعيم. اختار بطلك:`","sheet('برج التحدّي', `بلغتَ الطابق ${deed.f} من 40. في كلّ خمسة طوابق زعيم. اختر بطلك:`")
r("card(`ابدأ الدور ${deed.f}`, 'المكافأة بريق بيتضاف للمغامرة',","card(`ابدأ الطابق ${deed.f}`, 'المكافأة بريقٌ يُضاف إلى المغامرة',")
r("...Object.keys(CH).map(k => card(CH[k].n, CH[k].spn, () => { deed.h = k; keep(); tower(); }, 0, deed.h === k))","...Object.keys(CH).map(k => withFace(card(CH[k].n, `${CH[k].spn} · ${CH[k].ult}`, () => { deed.h = k; keep(); tower(); }, 0, deed.h === k), k))")
r("const sheet = (t, p, l, back) =>","const withFace = (e, k) => { const d = document.createElement('div'), g = document.createElement('img'); g.src = face(k); g.alt = ''; d.append(...e.childNodes); e.append(g, d); e.classList.add('w'); return e; };\nconst sheet = (t, p, l, back) =>")
# settings
i=s.index("yn = [[1, 'شغّال'], [0, 'مقفول']]"); j=s.index("$('opX').onclick",i)
s=s[:i]+"""yn = [[1, 'مفعّل'], [0, 'معطّل']]; $('opL').replaceChildren(H3('الكاميرا'), slider('سرعة الالتفات يمينًا ويسارًا', 'sx', .4, 2.2, .1), slider('سرعة الالتفات أعلى وأسفل', 'sy', .4, 2.2, .1), slider('بُعد الكاميرا', 'cz', .75, 1.45, .05), choice('تلتفّ الكاميرا معك تلقائيًا', 'ac', yn), choice('عكس المحور العمودي', 'iy', yn), H3('التحكّم'), choice('عصا الحركة', 'js', [[1, 'تظهر حيث تلمس'], [0, 'ثابتة']]), choice('عَدْوٌ تلقائي', 'as', yn), slider('حجم الأزرار', 'bs', .8, 1.3, .05), slider('وضوح الأزرار', 'op', .35, 1, .05), H3('الإحساس'), choice('الاهتزاز', 'vb', yn, v => v && buzz(40)), slider('اهتزاز الشاشة', 'sh', 0, 1.5, .1), H3('الرسوم'), choice('الجودة', 'q', [[-1, 'تلقائي'], [0, 'خفيفة'], [1, 'متوسّطة'], [2, 'عالية'], [3, 'فائقة']], setQ), choice('معدّل الإطارات', 'fr', [[60, '60'], [120, 'الأقصى']], v => pace.cap && pace.cap(v))); };
"""+s[j:]
# input
r("if (mode === 'clash') { clash += .075; sfx.push(clash); return; } if (mode !== 'play') return; ({","if (mode === 'clash') { clash += .075; sfx.push(clash); return; } if (mode !== 'play') return; ({ ult: () => finale(P),")
r("for (const k of ['hit', 'shot', 'dodge', 'beam', 'chg', 'form', 'up', 'dn', 'use', 'eat'])","for (const k of ['hit', 'shot', 'dodge', 'beam', 'ult', 'chg', 'form', 'up', 'dn', 'use', 'eat'])")
# prepare everything behind the loading screen
r("g.position.copy(cam.position).add(new T.Vector3(0, -40, 0)); scene.add(g); return () => { scene.remove(g); m.dispose(); }; };","const d = regal(g, 'shihab', 1, '#fff', '#fff'); d.m.visible = true; const off = stage.warm(); g.position.copy(cam.position).add(new T.Vector3(0, -40, 0)); scene.add(g); return () => { scene.remove(g); m.dispose(); off(); }; };")
r("fx = makeFx(scene, comp.bendS); rpg = makeWorld();","fx = makeFx(scene, comp.bendS); stage = makeStage({ scene, fx, sfx, U: GU, ground, bam, flash: v => flash = v, punch, buzz, title, lines: rays, calm }); rpg = makeWorld();")
r("frozen: () => stop > 0,","frozen: () => stop > 0, stage: () => stage, direct: fn => { after = fn; },")
r("tf: f => transform(f),","tf: f => transform(f), ult: f => { f.ul = 100; finale(f); }, stage: () => stage, GU,")
open(p,'w').write(s)
