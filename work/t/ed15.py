from ed4 import ed
R='g3/rpg.js'
ed(R,[("s: 'انظر إلى أعلى لتصعد وإلى أسفل لتنقضّ. «اندفاع» للسرعة، و«هبوط» لتنزل، وضغطتان على القفز تُنهيان الطيران.'","s: 'تبقى على ارتفاعك ما لم تغيّره. «ارتفاع» يصعد بك، و«هبوط» ينزل بك، و«اندفاع» للسرعة. وضغطتان على «ارتفاع» تُنهيان الطيران.'"),
("n: 'العصا توجّهك حيث تنظر'","n: 'العصا تحرّكك، والارتفاع ثابت'"),
("f.v.y < 6.5 && stam > 8 && !rm)","f.v.y < 6.5 && !rm)"),
("stam = Math.max(0, stam - o.use * dt); if (stam <= 0 && !wing.tired) { wing.tired = true; toast('خارت قواك. ستنزلق حتّى تهبط'); } s = o.S;","stam = clamp(stam - o.use * dt, 0, 100); if (stam <= 0) mo.bst = false; s = o.S;"),
("if (wing.on) { wing.S = Math.min(wing.S, 4); wing.vy = 0; wing.d.copy(f.dir);","if (wing.on) { wing.h.multiplyScalar(Math.exp(-dt * 8)); wing.S = wing.h.length(); wing.vy = 0; wing.d.copy(f.dir);"),
("{ f.p.y = fl + .5; if (wing.d.y < .08) { wing.d.y = .08; wing.d.normalize(); } }","f.p.y = fl + .3;"),
("else if (wing.on && wing.S > 4) { const h = Math.hypot(wing.d.x, wing.d.z); if (h > .2) { const w = Math.atan2(-wing.d.x, -wing.d.z), q = Math.atan2(Math.sin(w - yT), Math.cos(w - yT)), fw = Math.hypot(E.mv.x, E.mv.y) < .1 || E.mv.y < .2 ? 1 : .15; yT += q * (1 - Math.exp(-dt * (.6 + wing.S * .045) * fw * (E.cfg.ac ? 1 : .3))); } } else if (E.cfg.ac && sp > 1.2 && Math.abs(E.mv.x) > .12) yT -= E.mv.x * dt * (.55 + Math.min(12, sp) * .075);","else if (E.cfg.ac && sp > 1.2 && Math.abs(E.mv.x) > .12) yT -= E.mv.x * dt * (wing.on ? .8 : .55 + Math.min(12, sp) * .075);"),
(" else if (wing.on && dragT < -2.4 && wing.S > 6 && foes === 0) pT += (.17 - pT) * dt * .35;",""),
("wing.on ? 6.0 + Math.min(40, wing.S) * .115 :","wing.on ? 6.2 + Math.min(34, wing.S) * .055 :"),
("wing.on ? 11 : 6.5)))","wing.on ? 9 : 6.5)))"),
("(wing.on ? clamp(wing.S - 7, 0, 30) * .62 :","(wing.on ? clamp(wing.S - 14, 0, 18) * .33 :"),
("if (!wing.on) wing.cam *= Math.exp(-dt * 5); if (!busy && Math.abs(wing.cam) > .001) cam.rotateZ(wing.cam); ","")])
ed('g3/grow.js',[("اضغط القفز مطوّلًا في الهواء لتطير. انظر إلى حيث تريد أن تذهب.","اضغط القفز مطوّلًا في الهواء لتطير. تبقى على ارتفاعك، وزرّا «ارتفاع» و«هبوط» يغيّرانه.")])
