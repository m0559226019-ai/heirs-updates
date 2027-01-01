from ed4 import ed
R='/home/claude/g3/rpg.js'; G='/home/claude/g3/game.js'; I='/home/claude/index.src.html'; U='/home/claude/ui.css'; S='/home/claude/g3/saga.js'
ed(S,[("export const migrate = s => { if (s.sv === 3) return s;","export const migrate = s => { if (s.sv === 3) return s; if (s.at > 0) s.ov = { fin: s.sv === 2 ? s.q >= V5.length : s.q >= OLD.length, lv: s.lv || 1 };")])
ed(R,[
("const gain = x => { save.xp += x;","const gain = x => { if (save.dx > 0) x *= 2; save.xp += x;"),
("if (!pro && !rm) save.hr = (save.hr + dt / 38) % 24;","if (!pro && !rm) save.hr = (save.hr + dt / 38) % 24; if (save.dx > 0 && active && !busy && !pro) { save.dx -= dt; if (save.dx <= 0) { save.dx = 0; toast('انتهت الخبرة المضاعفة'); } }"),
("$('pn').textContent = `${f.d.n} · ${RANKS[save.rk].n}","{ const e = $('dx'), t = save.dx > 0 ? `خبرة ×2 · ${save.dx / 60 | 0}:${String(save.dx % 60 | 0).padStart(2, '0')}` : ''; if (e.textContent !== t) e.textContent = t; } $('pn').textContent = `${save.tt ? 'العائد ' : ''}${f.d.n} · ${RANKS[save.rk].n}"),
("if (co) { const t = toneOf(1); hero.m.dye(t.d, t.c); }","dress();"),
("const mateOff = () => {","const dress = () => { if (!hero) return; if (co) { const t = toneOf(1); hero.m.dye(t.d, t.c); } else if (save.gs) hero.m.dye('#e0a01c', '#ffc93c'); else hero.m.dye(null); };\n  const mateOff = () => {"),
("bare = () => { if (hero) hero.m.dye(null); E.TELL.sweep(1); };","bare = () => { setTimeout(dress, 0); E.TELL.sweep(1); };"),
("forms: () => forms1(),","old: () => save.ov || null, renew(kind) { const o = save.ov || {}, hr = save.hr; this.anew(); save.dx = 1800; if (o.fin) { save.tt = 1; save.gs = 1; } if (kind === 'form') { const q = MAIN.findIndex(q => q.lv >= 11), rk = 2, lv = 11; Object.assign(save, { pro: 1, q, lv, rk, form: FORM_AT[rk], up: { a: 3, h: 3, e: 1, s: 1 }, gl: 260, eat: 5, sh: [0, 1, 2], hr: 9, tell: 1, fl: 0 }); save = grown(save, save); save.at = Date.now(); } try { localStorage.setItem(K, JSON.stringify(save)); } catch (e) { } if (cloud) cloud.set({ j: JSON.stringify({ ...save, at: Date.now() }) }).catch(() => { }); }, forms: () => forms1(),"),
("fx.clear(); store(); known = null; fresh1(); },","fx.clear(); store(); known = null; fresh1(); dress(); if (save.tell) { save.tell = 0; store(); setTimeout(() => { if (E.live() && !busy) openLog('tale'); }, 1600); } },"),
("head('الأبطال')); for (const id of heroes())","head('الأبطال')); if (save.tt) l.push(row('الوشاح الذهبيّ', save.gs ? 'ترتديه الآن. اضغط لتخلعه' : 'مكافأة من أنهى الحكاية القديمة. اضغط لترتديه', () => { save.gs = save.gs ? 0 : 1; dress(); store(); openBag(); }, 0, !!save.gs)); for (const id of heroes())"),
])
ed(G,[
("ui('go', enter);","""const oldSave = () => { const o = rpg.old(); sheet('حكايةٌ جديدة', `${o.fin ? 'أنهيتَ الحكاية القديمة.' : 'لديك حفظٌ من الإصدار السابق.'} القصّة الآن كُتبت من جديد: ثمانية عشر فصلًا ومهامّ لم ترَها، والقوّة كلّها أُعيد وزنها. اختر من أين تبدأ:`, [card('من البداية (الأنسب)', `ترى القصّة كاملةً من أوّل مشهد. لك خبرةٌ مضاعفة نصف ساعة${o.fin ? '، ولقب «العائد» والوشاح الذهبيّ' : ''}`, () => { rpg.renew('new'); enter(); }, 0, true), card('من بعد التحوّل الأوّل', 'المستوى 11 وقوّةٌ تناسب مكانك في القصّة، مع ملخّصٍ مكتوب لما فات وخبرةٍ مضاعفة نصف ساعة', () => { rpg.renew('form'); enter(); })], home); };
ui('go', () => rpg.old() ? oldSave() : enter());"""),
("$('go').textContent = rpg.begun() ? 'متابعة المغامرة'","$('go').textContent = rpg.old() ? 'ابدأ الحكاية الجديدة' : rpg.begun() ? 'متابعة المغامرة'"),
("$('gs').textContent = rpg.begun() ?","$('gs').textContent = rpg.old() ? 'القصّة كُتبت من جديد وصارت أطول وأوضح. اختر من أين تبدأ.' : rpg.begun() ?"),
])
s=open(I).read(); s=s.replace('<div id="stw">','<div id="dx"></div><div id="stw">',1); open(I,'w').write(s)
u=open(U).read(); u+="\n#dx{position:absolute;right:130px;top:62px;font:700 13.5px/1.2 Cairo,sans-serif;color:#ffd35c;text-shadow:0 1px 2px #000,0 0 6px #000}#dx:empty{display:none}\n"; open(U,'w').write(u)
