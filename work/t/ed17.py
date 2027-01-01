from ed4 import ed
R='g3/rpg.js'
ed(R,[("know('fly') ? 5 + 5 * Math.sin(i * .9) + (i % 3) * 1.6 : i % 3 === 2 ? 3 : 1.7), z]); } return l; }","know('fly') ? 6 : i % 3 === 2 ? 3 : 1.7), z]); } if (know('fly')) for (let k = 0; k < 3; k++) for (let i = 1; i < l.length - 1; i++) l[i][1] = Math.max(l[i][1] - 1, (l[i - 1][1] + l[i][1] * 2 + l[i + 1][1]) / 4); return l; }"),
("r.m[0].scale.setScalar(1 + Math.sin(performance.now() * .006) * .06); r.m[1].scale.setScalar(.8);","{ const w = wing.on ? 1.55 : 1; r.m[0].scale.setScalar(w * (1 + Math.sin(performance.now() * .006) * .05)); r.m[1].scale.setScalar(.8 * w); mo.aimY = r.p[i] && Math.hypot(hero.p.x - r.p[i][0], hero.p.z - r.p[i][2]) < 60 ? r.p[i][1] - 1 : null; }"),
("< 3.7 && Math.abs(hero.p.y + 1 - q[1]) < 4.2)","< (wing.on ? 4.6 : 3.7) && Math.abs(hero.p.y + 1 - q[1]) < 4.8)"),
("up: held, down: B.grd, fast:","up: held, down: B.grd, aim: mo.aimY, fast:"),
("raceStep = dt => {","raceStep = dt => { mo.aimY = null;"),
("dbg: { ringAt,","dbg: { ringAt, LY: (x, z) => LY(x, z),")])
ed('g3/fly.js',[("if (vt > 0) vt *= room;","if (vt === 0 && i.aim != null) vt = clamp((i.aim - f.p.y) * 1.6, -6, 6); if (vt > 0) vt *= room;")])
