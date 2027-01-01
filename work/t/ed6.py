from ed4 import ed
ed('/home/claude/g3/stage.js',[
 ("if (R() < .6) fx.flame(at(top, rnd(-1.6, .2), rnd(-1.8, 1.8), rnd(.4, 2.2)), 1.3, s.c, s.c2, .6, 2);","if (R() < .30) fx.flame(at(top, rnd(-1.8, -.6), rnd(-2.4, 2.4), rnd(-.4, 1.2)), .8, s.c, s.c2, .6, 2);"),
 ("while (s.t > 2.75 + nx * .062)","while (s.t > 2.75 + nx * .042)"),
 ("for (let i = 0; i < 4; i++) { const h = R(), r = 2.2 + h * 3.4","for (let i = 0; i < 2; i++) { const h = R(), r = 3.4 + h * 3.2"),
 (".7, 1.0, 1.9, 0, '#000000', '#e6b26a', 0, 0, 1.2, 0, 1, rnd(-.6, .6), rnd(-1, 1), .8);",".62, .8, 1.5, 0, '#000000', '#d9a55e', 0, 0, 1.2, 0, 1, rnd(-.6, .6), rnd(-1, 1), .7);"),
 ("tint('#8a5a30', '#f4d9a0', '#ffb04a', .35);","tint('#8a5a30', '#f4d9a0', '#ffb04a', .10);"),
 ("for (let j = 0; j < 10; j++) fx.puff(at(T0, rnd(-1, 1), rnd(-1, 1), rnd(.5, 2.5)), rnd(-6, 6), rnd(0, 4), rnd(-6, 6), '#e6b26a', .9, 1.8);","for (let j = 0; j < 5; j++) fx.puff(at(T0, rnd(-1, 1), rnd(-1, 1), rnd(.3, 1.2)), rnd(-8, 8), rnd(0, 2), rnd(-8, 8), '#d9a55e', .6, 1.1);"),
 ("[3.1, 4.35, u => { const h = head(o).clone(); look(at(h, -2.6 + u * .35, .7, .05), at(h, 0, 0, -.1), 42); }]","[3.1, 4.35, u => look(at(T0, -9.5 + u * 1.2, -4.2 + u * .8, .8 + u * .5), at(T0, 0, 0, 2.9), 52, .03)]"),
])
ed('/home/claude/g3/arena.js',[("  return { G, breaks,","  // while a directed scene plays, whatever stands between the eye and the fighters steps aside\n  const solid = hold.filter(o => o.geometry && o.geometry.boundingSphere && !o.isInstancedMesh && o.position.length() < 60), ab = new T.Vector3(), pt = new T.Vector3(), part = (eye, at) => { for (const o of solid) { if (!eye) { if (o.userData.off) { o.userData.off = 0; o.visible = true; } continue; } if (!o.visible && !o.userData.off) continue; const r = o.geometry.boundingSphere.radius * o.scale.x * .72; pt.copy(o.position); pt.y = Math.min(Math.max(eye.y, o.position.y), o.position.y + r * 1.6); ab.copy(at).sub(eye); const k = clamp(pt.clone().sub(eye).dot(ab) / (ab.lengthSq() + 1e-6), 0, .92); const d = pt.distanceTo(ab.multiplyScalar(k).add(eye)), off = d < r + .7; o.visible = !off; o.userData.off = off ? 1 : 0; } };\n  return { part, G, breaks,")])
ed('/home/claude/g3/game.js',[("cam.fov = W < H ? e.f * 1.25 : e.f; cam.updateProjectionMatrix(); return; } }","cam.fov = W < H ? e.f * 1.25 : e.f; cam.updateProjectionMatrix(); if (arena && !inWorld) arena.part(cam.position, camL); return; } }"),
 ("camP.copy(cam.position); end && end(); }; };","camP.copy(cam.position); arena && arena.part(null); end && end(); }; };")])
