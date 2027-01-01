from ed4 import ed
import re
T='g3/toonmat.js'
ed(T,[("defines: { ...(o.wind ? { WIND: 1 } : {}), ...(o.own ? { OWN: 1 } : {}) }","defines: { ...(o.wind ? { WIND: 1 } : {}), ...(o.own ? { OWN: 1 } : {}), ...(o.cap ? { CAP: 1 } : {}) }"),
("sc: { value: o.sc || .62 }, gl:","sc: { value: o.sc || .9 }, ti: { value: new T.Color(o.tint || '#fff') }, cap: { value: new T.Vector4(...(o.cap ? [...new T.Color(o.cap).toArray(), o.capK ?? .8] : [0, 0, 0, 0])) }, gl:"),
("uniform float ly,sc,gl;varying","uniform vec3 ti;uniform vec4 cap;uniform float ly,sc,gl;varying"),
("vec3 b=vC*HU.rgb*2.*min(1.12,.16+s.b*1.68);","vec3 b=vC*ti*HU.rgb*2.;\n  #ifdef CAP\n  float cp=smoothstep(.50,.82,N0.y+(s.b-.5)*.9+(texture2D(nz,vP.xz*.21).g-.5)*.5)*cap.a;b=mix(b,cap.rgb*(.75+.5*texture2D(nz,vP.xz*.6).r),cp);\n  #endif\n  b*=min(1.12,.16+s.b*1.68);")])
L='g3/land.js'
s=open(L).read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:80]);s=s.replace(a,b)
r("import { flora as getFlora } from './flora.js';","import { flora as getFlora, loadFlora } from './flora.js';\nimport { makeGrove } from './grove.js';\nexport { loadFlora };")
r("export const S = 1400, N = 280,","export const S = 1400, N = 560,")
r("g1: '#5c9e3e', g2: '#8cc152', rock: '#8a7a66'","g1: '#467534', g2: '#7da044', rock: '#857a6a'")
r("g1: '#d99a5b', g2: '#edbd7c', rock: '#a8553d'","g1: '#c98f58', g2: '#dfb27c', rock: '#a35f44'")
r("g1: '#6fb06a', g2: '#a5cf7c'","g1: '#568a4e', g2: '#8fb062'")
r("g1: '#a8683f', g2: '#c98b4e'","g1: '#8c6239', g2: '#b48a48'")
r("[[2, 0], [-2, 0], [0, 2], [0, -2], [4, 4], [-4, 4], [4, -4], [-4, -4]]","[[4, 0], [-4, 0], [0, 4], [0, -4], [8, 8], [-8, 8], [8, -8], [-8, -8]]")
r("Math.hypot(u, v); const ao","Math.hypot(u, v) * 2; const ao")
r("TL = 28, TC = N / TL","TL = 56, TC = N / TL")
r("for (let j = 0; j < N; j += 4) for (let i = 0; i < N; i += 4) { const p = j * M + i, q = p + 4, r = p + 4 * M; idx.push(p, r, q, q, r, r + 4); }","for (let j = 0; j < N; j += 8) for (let i = 0; i < N; i += 8) { const p = j * M + i, q = p + 8, r = p + 8 * M; idx.push(p, r, q, q, r, r + 8); }")
# plants
a=s.index("  // plants, in cells so far ones");b=s.index("  progress(.7); await new Promise")
s=s[:a]+"""  // what grows: woods and clearings, thickets, ferns by the way, broken rock on the steeps
  const flora = trunks(), wood = [], near5 = new Map(), nk = (x, z) => Math.floor(x / 6) * 9973 + Math.floor(z / 6), tooNear = (x, z, r) => { for (let i = -1; i < 2; i++) for (let j = -1; j < 2; j++) for (const q of near5.get(nk(x + i * 6, z + j * 6)) || []) if (Math.hypot(q[0] - x, q[1] - z) < r) return true; return false; }, keep = (x, z) => { const k = nk(x, z); if (!near5.has(k)) near5.set(k, []); near5.get(k).push([x, z]); };
  const steep = (x, z) => Math.hypot(landY(x + 2, z) - landY(x - 2, z), landY(x, z + 2) - landY(x, z - 2)) / 4, gapPL = (x, z) => { let d = 1e9; for (const k in PL) d = Math.min(d, Math.hypot(x - PL[k].x, z - PL[k].z) - PL[k].r * 1.05); return d; }, regOf = (x, z) => RK[D.reg[clamp(Math.round((z + S / 2) / CELL), 0, N) * M + clamp(Math.round((x + S / 2) / CELL), 0, N)]];
  const pickW = (l, u) => { let t = l.reduce((s, q) => s + q[1], 0) * u; for (const [k, w] of l) if ((t -= w) <= 0) return k; return l[0][0]; }, Q2 = rng(90210);
  for (let i = 0; i < 26000; i++) { const x = (Q2() - .5) * 1352, z = (Q2() - .5) * 1352, r1 = Q2(), r2 = Q2(), r3 = Q2(), r4 = Q2(), h = landY(x, z); if (h < 1.5) continue; const rg = regOf(x, z), W = WOODS[rg], gp = gapPL(x, z); if (gp < 7) continue; const rd = roadD(x, z), sl = steep(x, z), f = ss(.40, .60, fbm(x * .011 + 3, z * .011 - 7));
    if (sl > .62 && r1 < .30 || r1 < W.r) { if (rd < 7) continue; const s = (sl > .62 ? 1.6 + r2 * r2 * 4.2 : .5 + r2 * r2 * 1.9), k = 'crag' + (s > 2.6 ? 2 + (r3 * 3 | 0) : r3 * 4 | 0); if (tooNear(x, z, Math.min(5.5, s * 1.2 + .6)) || rd < 4 + s * 1.4 || gp < 6 + s) continue; keep(x, z); wood.push([k, x, h - s * .28, z, r4 * 6.283, s, rg, (r2 - .5) * .5, (r3 - .5) * .5]); solid(x, z, .80 * s, s * .9); continue; }
    if (r1 < W.r + W.t0 + W.t1 * f) { if (sl > .95 || rd < 6.8 || tooNear(x, z, 4.4)) continue; keep(x, z); const k = pickW(W.t, r3), s = .78 + r2 * .62; wood.push([k, x, h - .15, z, r4 * 6.283, s]); solid(x, z, .42 * s, 6); continue; }
    if (r1 < W.r + W.t0 + W.t1 * f + W.b) { if (sl > 1.1 || rd < 4.6 || !W.bs.length || tooNear(x, z, 1.7)) continue; keep(x, z); wood.push([pickW(W.bs, r3), x, h - .06, z, r4 * 6.283, .7 + r2 * .9]); continue; } }
  for (let i = 0; i < 60000; i++) { const x = (Q2() - .5) * 1340, z = (Q2() - .5) * 1340, r1 = Q2(), r2 = Q2(), h = landY(x, z), k0 = Math.round((z + S / 2) / CELL) * M + Math.round((x + S / 2) / CELL), am = D.am[k0] / 255; if (h < 1.3 || am < .16 || roadD(x, z) < 2.6) continue; const f = fbm(x * .05 + 11, z * .05); if (f < .46 - am * .10) continue; const W = WOODS[regOf(x, z)]; if (!W.f) continue; wood.push([r1 < W.f ? 'fern' : 'weed', x, h - .03, z, r2 * 6.283, .7 + r1 * .8]); }
  const STN = { valley: ['#857a6a', '#5c7a34', .75], desert: ['#b06a4a', '#d9a872', .45], coast: ['#8c948f', '#6d8a4a', .6], tower: ['#83503f', '#9a6a38', .5], frost: ['#7f90a4', '#e8f0f8', .95], void: ['#453459', '#6a4f98', .35] }, grove = makeGrove(flora, E0.rn, wood, rg => flora.rockM[rg] || (flora.rockM[rg] = makePlain(2, { sc: 1, tint: STN[rg][0], cap: STN[rg][1], capK: STN[rg][2] }))); G.add(grove.G);
  const cells = [], CS = 100, CN = S / CS, o = new T.Object3D(), Q = rng(4242), smt = {}, stoneM = (k, rg) => smt[k + rg] || (smt[k + rg] = k === 'gem' ? skin('gem', { core: GEMC[rg], pal: { 4: '#' + new T.Color(GEMC[rg]).lerp(new T.Color('#fff'), .5).getHexString(), 8: STONE[rg][0] } }) : k === 'ruin' ? skin('ruin') : skin(k, { core: GEMC[rg], pal: { 2: STONE[rg][0], 3: STONE[rg][1], 8: STONE[rg][0], 11: STONE[rg][2] } }));
  for (let ci = 0; ci < CN; ci++) for (let cj = 0; cj < CN; cj++) { const cx = -S / 2 + (ci + .5) * CS, cz = -S / 2 + (cj + .5) * CS, L = {}; for (let i = 0; i < 9; i++) { const x = cx + (Q() - .5) * CS, z = cz + (Q() - .5) * CS, r1 = Q(), r2 = Q(), r3 = Q(), h = landY(x, z); if (h < 1.7 || Math.max(Math.abs(x), Math.abs(z)) > 676 || roadD(x, z) < 6.5 || gapPL(x, z) < 6) continue; const rg = regOf(x, z), kind = pickW(FLORA[rg], r1); if (!kind || kind === '-') continue; const s = (kind === 'mesa' || kind === 'mesa2' ? .55 : .8) + r2 * .65, key = kind + '|' + rg; if (tooNear(x, z, SOLID[kind] * s + 2)) continue; keep(x, z); (L[key] = L[key] || []).push([x, h - (kind.startsWith('mesa') ? .8 : .12), z, r3 * 6.28, s]); if (SOLID[kind]) solid(x, z, SOLID[kind] * s, kind.startsWith('mesa') ? (kind === 'mesa' ? 16 : 10) * s : 6); }
    const grp = new T.Group(); grp.userData = { x: cx, z: cz, crown: [], small: [] };
    for (const k in L) { const l = L[k], [kd, rg] = k.split('|'), im = things(kd, stoneM(kd, rg), l.length); l.forEach((q, i) => { o.position.set(q[0], q[1], q[2]); o.rotation.set(0, q[3], 0); o.scale.setScalar(q[4]); o.updateMatrix(); im.setMatrixAt(i, o.matrix); }); im.computeBoundingSphere(); im.matrixAutoUpdate = false; if (im.userData.sh) im.userData.sh.boundingSphere = im.boundingSphere; grp.add(im); grp.userData.crown.push(im); } G.add(grp); cells.push(grp); }
"""+s[b:]
i=s.index("const FLORA = {");j=s.index("const SOLID = {");
s=s[:i]+"""const FLORA = { valley: [['-', 9], ['gem', .4]], desert: [['mesa', 1.0], ['mesa2', 1.4], ['gem', 1.5], ['-', 4]], coast: [['gem', 1.1], ['-', 6]], tower: [['ruin', 2.2], ['-', 5], ['gem', .4]], frost: [['gem', .9], ['-', 6]], void: [['spire', 4.4], ['gem', 2.2], ['-', 2]] };
// how a country is wooded: trees anywhere and in the woods, bushes, loose rock, what covers the ground
const WOODS = { valley: { t0: .05, t1: .42, b: .16, r: .035, f: .55, t: [['tree', 3], ['tree2', 2.4], ['tree3', 2.4], ['blossom', .7], ['blossom2', .7]], bs: [['bush', 1], ['bush2', 1]] }, desert: { t0: .012, t1: .02, b: .012, r: .12, f: 0, t: [['palm', 1]], bs: [['bush2', 1]] }, coast: { t0: .07, t1: .24, b: .13, r: .05, f: .5, t: [['palm', 5], ['tree3', 1.2]], bs: [['bush', 1], ['bush2', 1]] }, tower: { t0: .05, t1: .36, b: .04, r: .06, f: .1, t: [['red', 3], ['red2', 3]], bs: [['bush2', 1]] }, frost: { t0: .06, t1: .42, b: .01, r: .07, f: 0, t: [['pine', 3], ['pine2', 2.4]], bs: [['bush2', 1]] }, void: { t0: 0, t1: 0, b: 0, r: .11, f: 0, t: [['red', 1]], bs: [] } };
"""+s[j:]
# the mother tree
r("{ const [g, m] = flora.giant, q = new T.Mesh(g, m); q.position.set(...at('oldtree')); castShadow(q, false, m.userData.leaf); G.add(q); }","{ const [g, m] = flora.giant; for (const [g2, m2, lf] of [[g, m, m.userData.leaf], [flora.giantW, flora.trunkM, null]]) { const q = new T.Mesh(g2, m2); q.position.set(...at('oldtree')); castShadow(q, false, lf); G.add(q); } }")
a=s.index("  { const t = [[cyl(2.2, 4.6, 26, 9), '#5f4634'");b=s.index("{ const [g, m] = flora.giant;",a);s=s[:a]+"  { "+s[b:]
r("for (const c of cells) { const d = Math.hypot(c.userData.x - p.x, c.userData.z - p.z); c.visible = d < reach + 70; if (!c.visible) continue; const f = d > 120 * lodK; for (const m of c.userData.crown) { if (m.userData.g) { const g = m.userData.g[f ? 1 : 0]; if (m.geometry !== g) m.geometry = g; } else m.lv","for (const c of cells) { const d = Math.hypot(c.userData.x - p.x, c.userData.z - p.z); c.visible = d < reach + 70; if (!c.visible) continue; for (const m of c.userData.crown) { m.lv")
r("meadow.set([1, .85, .55, .28][l]);","grove.quality(l); meadow.set([1, .72, .42, .20][l]);")
r("if (n % 10 === 0) near(cam); n++;","if (n % 10 === 0) near(cam); if (n % 4 === 0) { E0.cam.getWorldDirection(gd); grove.update(cam, gd); } n++;")
r("const near = p => { for (const m of tiles)","const gd = new T.Vector3(), near = p => { for (const m of tiles)")
r("export const E0 = { cam: null };","export const E0 = { cam: null, rn: null };")
i=s.index("export const trunks = () =>");s=s[:i]+"export const trunks = () => getFlora();\n"
i=s.index("const TRUNK = {");j=s.index("const FLORA = {");s=s[:i]+s[j:]
open(L,'w').write(s)
