L='g3/land.js';s=open(L).read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90]);s=s.replace(a,b)
r("import { makeGrove } from './grove.js';","import { makeGrove } from './grove.js';\nimport { Kit, BUILD, LAND, STY, archMat, nightGlow } from './arch.js';")
r("const hm = makePlain(6), towns = [],","const hm = makePlain(6), hr = makePlain(2, { sc: 1 }), am = archMat(), towns = [], raise = (f, st, seed, x, y, z, ry, s = 1) => { const K = new Kit(), wh = st ? f(K, st, rng(seed)) : f(K), g = K.geo(), m = new T.Mesh(g, am); m.position.set(x, y, z); m.rotation.y = ry; m.scale.setScalar(s); m.userData.r = g.boundingSphere.radius; castShadow(m, false); G.add(m); towns.push(m); if (K.F.P.length) { const q = new T.Mesh(K.geo(true), am); m.add(q); m.userData.fine = q; } return wh; }, footing = (x, z, ry, w, d) => { const r0 = Math.min(w, d) / 2 + .25, e = Math.max(0, w / 2 + .25 - r0), n = e > .4 ? 2 : 1; for (let i = 0; i < n; i++) { const t = n === 1 ? 0 : i ? e : -e; solid(x + Math.cos(ry) * t, z - Math.sin(ry) * t, r0, 9); } },")
r("add = (parts, x, y, z, ry = 0) => { const m = new T.Mesh(merge(parts), hm);","add = (parts, x, y, z, ry = 0, mt = hr) => { const m = new T.Mesh(merge(parts), mt);")
a=s.index("s = .95 + r() * .25; stand(st.roof === 'tent' ? 'house3'");b=s.index("solid(x, z, 3.1 * s, 7); }",a)+len("solid(x, z, 3.1 * s, 7); }")
s=s[:a]+"s = .96 + r() * .10, ry = Math.atan2(p.x - x, p.z - z); if (k === 'abbey' && (i === 1 || i === 2)) continue; const y9 = Math.min(landY(x, z), landY(x + 3, z), landY(x - 3, z), landY(x, z + 3), landY(x, z - 3)), kd = ROWS[k][i % ROWS[k].length], wh = raise(BUILD[kd], STY[k], 11 + i * 97 + k.length * 7, x, y9 - .05, z, ry, s); footing(x, z, ry, (wh ? wh[0] : 3.4) * s, (wh ? wh[1] : 3.4) * s); }"+s[b:]
r("const many = { post: [], wallp: [], bed: [] }","const ROWS = { nag3: ['a', 'c', 'b', 'a', 'b', 'c'], caravan: ['a', 'b', 'wind', 'a'], port: ['c', 'a', 'b', 'c'], camp: ['c', 'b', 'c'], abbey: ['b', 'c', 'c', 'c', 'b'], lastfire: ['b', 'c'] }, many = { post: [], bed: [] }")
r("{ stand('manor', MM, x, landY(x, z) - .25, z, Math.atan2(p.x - x, p.z - z), 1.12); solid(x, z, 5.2, 11); }","{ const ry = Math.atan2(p.x - x, p.z - z); raise(BUILD.manor, STY[k], 7, x, Math.min(landY(x, z), landY(x + 5, z), landY(x - 5, z), landY(x, z + 5), landY(x, z - 5)) + .1, z, ry); footing(x, z, ry, 12, 10.5); }")
r("if (big !== undefined && st.roof !== 'tent')","if (big !== undefined && k !== 'abbey')")
r("stand('gate', MM, x, landY(x, z) - .35, z, Math.atan2(Math.cos(an), Math.sin(an)), 1.15); for (const s2 of [-1, 1]) solid(x - Math.sin(an) * 3.9 * s2, z + Math.cos(an) * 3.9 * s2, 1.7, 8);","raise(BUILD.gate, STY[k], 3, x, landY(x, z) - .1, z, Math.atan2(Math.cos(an), Math.sin(an))); for (const s2 of [-1, 1]) solid(x - Math.sin(an) * 3.95 * s2, z + Math.cos(an) * 3.95 * s2, 1.85, 9);")
r("many.wallp.push([x, landY(x, z) - .35, z, Math.atan2(Math.cos(q), Math.sin(q)), 1.12]);","(WL[k] = WL[k] || []).push([x, landY(x, z) - .1, z, Math.atan2(Math.cos(q), Math.sin(q))]);")
r("  for (const k in many) if (many[k].length)","  for (const k in WL) { const K = new Kit(), cx = PL[k].x, cz = PL[k].z; for (const q of WL[k]) K.at(q[0] - cx, q[1], q[2] - cz, q[3], K2 => BUILD.wall(K2, STY[k])); const g = K.geo(), m = new T.Mesh(g, am); m.position.set(cx, 0, cz); m.userData.r = g.boundingSphere.radius; castShadow(m, false); G.add(m); towns.push(m); }\n  for (const k in many) if (many[k].length)")
r("const HP = {","const WL = {}, HP = {")
r("{ stand('watch', MM, x, landY(x, z) - .4, z, Math.atan2(p.x - x, p.z - z), 1.05); solid(x, z, 2.1, 12); }","{ raise(BUILD.watch, STY[k], 5, x, landY(x, z) - .2, z, Math.atan2(p.x - x, p.z - z)); solid(x, z, 2.5, 12); }")
# landmarks
a=s.index("  { const t = []; for (let i = 0; i < 7; i++) t.push([cyl(10 - i * 1.05");b=s.index("solid(PL.tower.x, PL.tower.z, 11.5, 90); }")+len("solid(PL.tower.x, PL.tower.z, 11.5, 90); }")
s=s[:a]+"  raise(LAND.tower, null, 0, ...at('tower'), 0); solid(PL.tower.x, PL.tower.z, 13.4, 96); solid(PL.tower.x, PL.tower.z + 11.4, 4.2, 12);"+s[b:]
a=s.index("  add([[cyl(2.8, 4.6, 34, 10), '#d8f0f2'");b=s.index("solid(PL.light.x, PL.light.z, 5, 40);")+len("solid(PL.light.x, PL.light.z, 5, 40);")
s=s[:a]+"  raise(LAND.light, null, 0, ...at('light'), 0); solid(PL.light.x, PL.light.z, 8.2, 40);"+s[b:]
a=s.index("  add([...[-1, 1].flatMap(s => [[box(4, 20, 4)");b=s.index("PL.abbey.x, PL.abbey.y, PL.abbey.z + 30);")+len("PL.abbey.x, PL.abbey.y, PL.abbey.z + 30);")
s=s[:a]+"  raise(LAND.abbey, null, 0, PL.abbey.x, PL.abbey.y, PL.abbey.z + 27, Math.PI); for (const dz of [18.5, 24.5, 30.5, 34.5]) solid(PL.abbey.x, PL.abbey.z + dz, 6.6, 16); for (const s2 of [-1, 1]) solid(PL.abbey.x + 6.2 * s2, PL.abbey.z + 16.8, 2.5, 30);"+s[b:]
a=s.index("  add(Array.from({ length: 11 }, (_, i) => [cone(2.2, 14");b=s.index("...at('heart'));")+len("...at('heart'));")
s=s[:a]+"  raise(LAND.heart, null, 0, ...at('heart'), 0);"+s[b:]
r("q.visible = d < reach * 1.15; q.lv","q.visible = d - (q.userData.r > 40 ? 480 : q.userData.r || 0) < reach * 1.15; if (q.userData.fine) q.userData.fine.visible = d - Math.min(16, q.userData.r) < 34 * lodK; q.lv")
r("const nt = LIGHT.night;","const nt = LIGHT.night; nightGlow(nt);")
open(L,'w').write(s)
