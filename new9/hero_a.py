"""Shihab redrawn, first idea: the comet. Clean shapes, few colours: an ink and white short coat, a bare arm where the meteor burns, and a long scarf that trails like a comet's tail. Drawn for this game only."""
from view9 import *
from wrap import *
from hero_hair import path
from trim9 import cords
INK, INK2, WH, WH2, IN, IN2, BL, TL, TW, GO, LE, LE2, ST, OR = '#232536', '#14151f', '#f4f5fb', '#c4cbe4', '#27346f', '#161d45', '#3f63c9', '#4df0e0', '#d8fffb', '#e9b45a', '#3a2c33', '#1f171d', '#8d9cc4', '#ff7a4a'
def hair_a(s, seed=8):  # brushed back off the brow into a long loose mane; every tip burns
    h = Hair9(s, seed); r = h.r; j = lambda a: r.uniform(-a, a); C, R = s.C, s.R; hl = lambda: int(r.integers(0, 2)); pl = lambda: int(r.integers(2, 4))
    def f(v, t, l): d = (v - C) / R; q = nrm(d); lift = .006 + .014 * np.sin(np.pi * np.clip(t * .9, 0, 1)) + .012 * ss(.35, .0, t); return v + q * lift[:, None]
    h.strands(s, f, pick=lambda l: abs(l.az) > 40)
    for l in h.L: l.col = pl()
    L = lambda P, w, **k: h.lock(P, w, **{**dict(th=.36, n=16, peak=.36, root=.45, pw=.92), **k})
    # over the top: broad locks from the brow line back over the crown, their ends lifting behind
    for a0, e0, am, a1, e1, l, fl, w in ((0, 60, 10, 176, 34, .050, .086, .042), (22, 58, 60, 158, 30, .050, .090, .042), (-22, 58, -60, -160, 32, .050, .088, .042), (42, 52, 82, 138, 22, .046, .094, .040), (-42, 52, -82, -140, 24, .046, .090, .040), (60, 44, 92, 120, 12, .040, .092, .036), (-60, 44, -92, -122, 14, .040, .088, .036)):
        L([h.on(a0, e0, .016), h.on(a0 * 1.1, e0 + 14, .038), h.on(am, 82, l - .012), h.on(a1, 62, l - .004), h.on(a1 + j(3), e1 + j(3), l), h.on(a1 + j(4), e1 - 14, fl)], w, col=hl(), n=20, peak=.45)
    for a1, e1, l, fl, w in ((-172, 8, .040, .092, .042), (168, 4, .040, .096, .042), (-146, 2, .038, .090, .040), (144, -2, .038, .096, .040), (-120, -6, .034, .086, .036), (118, -8, .034, .092, .036), (-100, -12, .030, .070, .032), (98, -14, .030, .076, .032)):
        L(path(h, a1, 60, a1 + j(4), e1, (.012, l, l * 1.08, l, fl)), w, col=pl())
    # the mane: long at the back, in uneven points
    c0 = C + [0, -.020, -.108]; pts = [c0, c0 + [0, -.070, -.050], c0 + [0, -.160, -.082], c0 + [0, -.250, -.096], c0 + [0, -.330, -.098], c0 + [0, -.40, -.090]]; h.chains['lh'] = pts; P0 = np.array(pts)
    for x, cut, w, zz in ((0, 1., .036, 0), (-.030, .90, .034, .004), (.032, .94, .034, .004), (-.058, .74, .032, .014), (.060, .80, .032, .014), (-.082, .56, .029, .032), (.084, .60, .029, .032), (-.016, .72, .030, -.012), (.018, .66, .030, -.012), (-.045, .52, .028, -.010), (.047, .48, .028, -.010)):
        k = lambda i, sx: P0[0] + (P0[i] - P0[0]) * cut + [x * sx, 0, zz]; L([h.on(180 - x * 620, 14, .014), h.on(180 - x * 640, -16, .034), k(1, 1.05), k(2, 1.16) + [j(.004), 0, 0], k(3, 1.20) + [j(.010), 0, 0], k(5, 1.12) + [x * .35 + j(.014), 0, -.006]], w, n=20, peak=.46, root=.55, pw=1.05, chain='lh', ref=P0[2] + [0, 0, .08], col=hl())
    # the fringe: a few long points left to fall, parted over the left eye
    for a0, e0, am, em, a1, e1, l, w in ((26, 68, 10, 44, -14, -2, .046, .028), (18, 70, -8, 46, -32, 0, .048, .030), (8, 72, -26, 44, -52, -6, .044, .029), (36, 66, 30, 40, 10, 8, .040, .022), (46, 64, 50, 36, 38, 0, .038, .026), (54, 60, 64, 30, 60, -14, .034, .025)):
        L([h.on(a0 * 1.8, 86, .030), h.on(a0 * 1.1, e0, .044), h.on(am, em, l), h.on(am * .38 + a1 * .62, em * .34 + e1 * .66, l * .84), h.on(a1, e1, l * .50)], w, root=.5, peak=.42, n=18, th=.32, col=hl())
    for sg in (-1, 1):
        L([h.on(sg * 66, 78, .024), h.on(sg * 64, 50, .036), h.on(sg * 70, 22, .034), h.on(sg * 73, -12, .026), h.on(sg * 68, -50, .024), h.on(sg * 58, -74, .032)], .0250, root=.4, peak=.40, n=18, th=.30, col=hl())
        L([h.on(sg * 86, 74, .022), h.on(sg * 82, 42, .036), h.on(sg * 88, 10, .034), h.on(sg * 92, -24, .034), h.on(sg * 96, -56, .060)], .0270, root=.4, peak=.40, n=15, th=.30, col=hl())
    return h
def S4(x, y, r, k=.10): return star4(x, y, r, k)
def cracks(pos, k=1.):  # light that breaks through the skin along the arm
    a = np.abs(nz(pos, 26, 3)); b = np.abs(nz(pos, 41, 8)); return np.maximum(ss(.10 * k, .02 * k, a), ss(.06 * k, .01 * k, b) * .7)
def make(name='shihab'):
    s = Base('C').use(); b = vb.Body(leg=1.13, torso=1.02, arm=1.05, sh=1.20, hip=.92, waist=.92, depth=1.02, thick=(1.20, 1.10, 1.06, 1.02), neck=1.10, head=.93, hand=1.04, musc=.75); z = Zones(b); W, NK, CH, KN = z.W, z.NK, z.CH, z.KN; Q = b.Q
    fo = dict(skin='#ffe6d6', hair='#1a1c30', under='#1b1c2a', eye=[('#062a3a', '#0b93a8', '#4df0e0', '#eafffb')], pupil='star', lw=2.3, bw=3.0, ir=1.16, lashc='#12101c', eh=1.20, ew=1.10, tilt=.12, by=-.0060, btilt=.15, jaw=.010, jw=.02, nb=.05, eglow=.55)
    c = Char9(name, b, fo); reserve(c, [(600, 420), (820, 560), (420, 420), (560, 280), (1040, 460), (420, 580), (480, 780), (480, 780), (400, 620), (400, 600), (300, 440), (640, 120), (640, 120)]); put_face(c, s, fo); FT_, FB = Folds(s, 'tops'), Folds(s, 'bottoms'); FT = lambda f: FT_(f['raw']) * (1 - ss(.02, .3, f['fill'])) * (1 - ss(.115, .150, np.abs(f['pos'][..., 0])) * ss(.30, .20, f['arm']) * ss(b.Q['chest'][1] - .02, b.Q['chest'][1] + .06, f['pos'][..., 1])); P = lambda f: f['pos']
    armL, armR = Limb(b, Q['arL'], Q['foL'], (0, 1, 0)), Limb(b, Q['arR'], Q['foR'], (0, 1, 0)); foL, foR = Limb(b, Q['foL'], Q['haL'], (0, 1, 0)), Limb(b, Q['foR'], Q['haR'], (0, 1, 0))
    # ---- a close sleeveless top, ink, with one line of light down the middle
    tn = torso(z, W - .03, .0, 40, .060, .03); t = shell(b, tn, lambda f, p: .0050, 0, 2, .006, pre=1); t = roll_torso(t, CH + .03)
    def p_top(f, sh):
        i = Ink(INK, sh); p = P(f); x, y, zz = p[..., 0], p[..., 1], p[..., 2]; fr = zz > 0; fold(i, FT(f), .5, .20); i.grad(ss(CH, W, y) * .5, INK2); i.put(band(np.abs(x) - .050 - .10 * np.clip(CH - y, -.1, .2), .0016) * fr * (y < NK - .02), '#4a5078'); i.put(band(x, .0022) * fr * (y < NK + .05), TL, 0, .9); i.put(ss(.0050, .0040, f['e']), WH, 0); i.put(band(y - NK - .012, .0022) , TL, 0, .7); return i
    c.add(t, p_top, (600, 420, 0))
    # ---- wide trousers that close under the knee
    ln_ = legs(z, .70); lg = shell(b, ln_, lambda f, p: .008 + .036 * ss(.0, .24, f['leg']) * ss(.655, .50, f['leg']) + .010 * ss(.30, .46, f['leg']) * ss(.64, .54, f['leg']) + .004 * np.sin(np.arctan2(p.v[:, 2], np.abs(p.v[:, 0]) - .09) * 5 + f['leg'] * 9) * ss(.2, .5, f['leg']), 1, 3, .008); a_, b_ = split(lg, lg.v[:, 0].astype(float)); tr = []
    for q, k, sg in ((a_, 'L', 1), (b_, 'R', -1)): L = Limb(b, Q['th' + k], Q['sh' + k], (sg, 0, 0), .18, side=sg); q = roll_limb(q, L); q.uv[:, 0] = q.uv[:, 0] * .485 + (.0 if sg > 0 else .515); tr.append(q)
    lg = join(tr)
    def p_lg(f, sh):
        i = Ink('#30344c', sh); i.grad(ss(.10, .8, f['leg']) * .6, '#1d2032'); fold(i, FB(f['raw']), .42, .20); an = f['an']; i.dark(ss(.35, 1., np.sin(an * 5 + f['leg'] * 9 + 1.2)) * ss(.2, .5, f['leg']), .30); d = np.degrees(np.abs(an)); il = ss(.3, .5, f['isleg']); i.put(ss(15, 14, d) * il, WH); i.put(ss(5.6, 5.0, d) * il, IN2); i.put(ss(.0055, .0045, f['e']), TL, 0, .5); return i
    c.add(lg, p_lg, (820, 560, 1))
    # ---- tall soft boots with white guards
    sh_ = s.p['shoes'].copy(); v = b.warp(sh_.v.astype(np.float64), sh_.w); shp = Part(v, sh_.t, sh_.uv, sh_.w, None, {'raw': sh_.v.copy(), 'pos': v.astype(F)}); lo = b.body.v[:, 1].min(); shp.v[:, 1] += (lo - shp.v[:, 1].min()); shp.v[:, 0] = np.sign(shp.v[:, 0]) * (Q['ftL'][0] + (np.abs(shp.v[:, 0]) - Q['ftL'][0]) * .92); shp.f['pos'] = shp.v.copy(); shp.n = vb.vnormals(shp.v, shp.t)
    def p_sho(f, sh_p): T = s.tx['shoes'].astype(F); g = crisp(T[..., :3].mean(2), sh_p[1], sh_p[0]); i = Ink(INK, sh_p); y = P(f)[..., 1] - lo; i.col = hexc(INK) * np.clip((g - 26) / 50, .55, 1.15)[..., None]; i.put(ss(.030, .026, y), WH); i.put(band(y - .030, .0016), TL, 0, .8); zz = P(f)[..., 2] - Q['ftL'][2]; i.put(ss(.118, .124, zz + .25 * (y - .05)) * ss(.032, .036, y), WH); return i
    c.add(shp, p_sho, (420, 420, 2))
    bt = shell(b, lambda f, p: np.minimum((f['leg'] - .625) * .5, (.955 - f['leg']) * .5) - 9 * (f['isleg'] < .3), lambda f, p: .0175 + .013 * ss(.72, .62, f['leg']), 1, 3, .010, pre=1); a_, b_ = split(bt, bt.v[:, 0].astype(float)); tr = []
    for q, k, sg in ((a_, 'L', 1), (b_, 'R', -1)): L = Limb(b, Q['sh' + k], Q['ft' + k], (sg, 0, .0), .13, side=sg); q = roll_limb(q, L); q.uv[:, 0] = q.uv[:, 0] * .485 + (.0 if sg > 0 else .515); tr.append(q)
    bt = join(tr)
    def p_bt(f, sh_p):
        i = Ink(INK, sh_p); l = f['leg']; i.grad(ss(.65, .95, l) * .5, INK2); i.dark(ss(.3, .9, np.sin(l * 130)) * ss(.82, .93, l), .35); i
        for y0 in (.735, .835): i.put(band(l - y0, .011, .0012), WH); i.put(band(l - y0, .0022, .001), TL, 0, .9)
        return i
    c.add(bt, p_bt, (560, 280, 3))
    # ---- the short coat: white, square at the shoulders, open; black inside, one great star behind
    op = lambda y: np.interp(y, [W + .02, W + .10, CH, NK - .03, NK + .06], [44, 38, 32, 44, 66]); ct = torso(z, W + .045, .0, 40, .030, .13, opened=op); bc = shell(b, ct, lambda f, p: .020 + .012 * ss(W + .10, CH, p.v[:, 1]) * ss(NK, CH + .06, p.v[:, 1]) + .016 * ss(W + .16, W + .04, p.v[:, 1]) + .012 * ss(.05, .3, f['isarm']), 1, 5, 0, pre=1); pip = cords(bc, .0052, lambda V: V[:, 1] > W + .05); bc = roll_torso(bc.hem(.006), CH + .03); [c.solid(k, WH, .15) for k in pip]; _ = (lambda *a: 0)(bc, CH + .03)
    def p_coat(f, sh_p):
        i = Ink(WH, sh_p); p = P(f); x, y, zz = p[..., 0], p[..., 1], p[..., 2]; e = f['e']; fold(i, FT(f), .34, .02); i.grad(ss(CH, W + .04, y) * .22, WH2); a = np.degrees(np.abs(np.arctan2(x, zz)))
        ed = (a - np.interp(y, [W + .02, W + .10, CH, NK - .03, NK + .06], [44, 38, 32, 44, 66])) * .0024; fr = (zz > -.02) * (np.abs(x) < .17); i.put(ss(.030, .0290, ed) * fr, INK); i.put(band(ed - .0350, .0016) * fr, TL, 0, .7); sm = band(np.abs(x) - .105 + .10 * (y - W) * .5, .0012); i.put(sm * (y < CH + .05), '#aab2cf')
        bk = zz < 0; yc = CH + .035; X = np.where(bk, -x, 9.); st = S4(X, y - yc, .088); i.put(ss(.0012, -.0012, st), IN); i.put(ss(.0012, -.0012, S4(X, y - yc, .052)), TL, 0, 1.); r = np.hypot(X, y - yc); i.put(band(r - .072, .0026), IN); i.put(ss(.0016, -.0016, np.abs(X * .5 + (y - yc) * .0 - .0) * 0 + S4(X * .7071 - (y - yc) * .7071, X * .7071 + (y - yc) * .7071, .054)), IN)
        i.put(ss(.0010, -.0010, np.maximum(np.abs(X) - .0030 * np.clip((yc - .09 - y) / .10, 0, 1), y - yc + .09)) * bk, IN); return i
    c.add(bc, p_coat, (1040, 460, 4))
    rh = Rad([b.body, lg, t, bc]); c.add(belt(b, rh, W + .058, .036, -.002, .011, az0=45, az1=315), lambda f, q: Ink(INK, q).put(band(f['V'] - .82, .05, .02), TL, 0, .7), (500, 36))
    # right sleeve, pushed up to the forearm, black cuff; the left ends at the shoulder
    def slv(side, a0, a1, L1, puff, flare):
        q = shell(b, arms(a0, a1, side), lambda f, p: .034 - .008 * ss(.12, .30, f['arm']) + puff * ss(.12, .30, f['arm']) * ss(a1 + .04, a1 - .24, f['arm']) + flare * ss(a1 - .16, a1, f['arm']) + .0035 * np.sin(f['arm'] * 66 + 2 * np.arctan2(p.v[:, 2], p.v[:, 1])) * ss(a1 - .36, a1 - .05, f['arm']), 1, 2, 0, pre=1); [c.solid(k, INK2) for k in cords(q, .0050, lambda V: np.abs(V[:, 0]) > abs(Q['foL'][0]) - .03)]; return roll_limb(q.hem(.006), L1)
    def p_slv(cuff):
        def pt(f, q): i = Ink(WH, q); a = f['arm']; i.grad(ss(.2, .9, a) * .24, WH2); fold(i, FT(f), .38, .02); i.put(ss(cuff + .0006, cuff - .0006, f['e']) * (a > .3), INK); i.put(band(f['e'] - cuff - .006, .0016) * (a > .3), TL, 0, .7); st = S4(f['an'] * .055, f['t'] - .085, .026); i.put(ss(.001, -.001, st) * (a < .4), IN); return i
        return pt
    c.add(slv(-1, .105, .80, armR, .022, .014), p_slv(.030), (420, 580, 5))
    def p_cap(f, q): i = Ink(WH, q); fold(i, FT(f), .3, .02); return i
    ring_ = lambda f, q: Ink(INK, q).put(band(f['V'] - .5, .10, .03), TL, 0, .8)
    def hoop(L9, t0, t1, cap, gap, w): T9, Q9 = np.meshgrid(np.linspace(t0, t1, 4), np.linspace(-np.pi, np.pi, 33), indexing='ij'); r9 = np.minimum(L9.rad(T9, Q9), cap) + gap + .004 * np.sin((T9 - t0) / (t1 - t0) * np.pi); return grid(L9.at(T9, Q9, r9), w, L9.A)
    for k9 in 'LR': G9 = Limb(b, Q['sh' + k9], Q['ft' + k9], (0, 0, 1), .11, 30, 24); c.add(hoop(G9, .100, .124, .056, .033, {'sh' + k9: 1.}), lambda f, q: Ink(WH, q).put(band(f['V'] - .5, .10, .03), TL, 0, .8), (260, 36))
    # ---- the right hand in a glove, the left one bare under a ring of star metal
    gl = shell(b, arms(.885, 1.02, -1), lambda f, p: .0075, 0, 2, .006, pre=1); c.add(roll_limb(gl, foR), lambda f, q: (lambda i: i.put(ss(.0060, .0050, f['e']), WH).put(band(f['arm'] - .94, .004, .001), TL, 0, .8))(Ink(INK, q)), (300, 130))
    def steel(f, sh): i = Ink('#e8ecf8', sh); i.m[:] = .25; e = f['e']; i.grad(f['V'] * .35, ST); i.put(ss(.0072, .0064, e), INK); i.put(band(np.abs(f['S']) - np.ptp(f['S']) * .22, .0016) * ss(.012, .014, e), TL, 0, 1.); return i
    fw = {'foL': 1.}; armor(c, foL.plate(.115, .225, 172, .0150, fw, 25, 7, (.004, .006), .0, None, lambda x: .020 * (1 - np.abs(x)) - .010), steel, (260, 120), ('#232536', 0.), .005, INK2)
    # shoulder of the burning arm: one clean plate in two leaves
    def dome(L, R, t0, t1, ph, w, nu=19, nv=10, tip0=None, tip1=None):
        X, V = np.meshgrid(np.linspace(-1, 1, nu), np.linspace(0, 1, nv)); q = np.radians(ph) * X; a0 = t0 + (tip0(X) if tip0 else 0); e = t1 + (tip1(X) if tip1 else 0); T = np.radians(a0 + (e - a0) * V); return grid(L.A + L.o * .004 + L.d[None, None] * (np.sin(T) * R)[..., None] + (L.o[None, None] * np.cos(q)[..., None] + L.f[None, None] * np.sin(q)[..., None]) * (np.cos(T) * R)[..., None], w, L.A)
    R0_ = float(armL.rad(np.array(.02), np.array(0.))) + .058; ar = lambda k: {'arL': k, 'clL': 1 - k}
    def p_dome(f, sh): i = Ink(IN, sh); i.m[:] = .2; e = f['e']; i.grad(f['V'] * .6, IN2); i.put(ss(.0100, .0090, e), WH); st = S4(f['S'], f['L'] - np.ptp(f['L']) * .55, .040); i.put(ss(.001, -.001, st), TL, 0, 1.); return i
    armor(c, dome(armL, R0_, -38, 38, 80, ar(.35), tip0=lambda x: 24 * np.abs(x)**1.6, tip1=lambda x: 22 * (1 - np.abs(x)) - 8), p_dome, (270, 200), ('#f4f5fb', 0.), .008, INK2); armor(c, armL.plate(.062, .150, 74, .040, ar(.8), 17, 6, (.010, .012), .003, lambda x: .018 * np.abs(x)**1.5, lambda x: .046 * (1 - np.abs(x)) - .018), p_dome, (210, 100), ('#f4f5fb', 0.), .007, INK2)
    # ---- belts: one straight, one hanging
    rad = Rad([b.body, lg, t]); b1 = belt(b, rad, W + .010, .050, .003, .012)
    def p_b1(f, q): i = Ink(INK, q); v = np.minimum(f['V'], 1 - f['V']); i.put(ss(.13, .08, v), WH); return i
    c.add(b1, p_b1, (600, 44)); rad2 = Rad([b.body, lg, t, b1]); b2 = belt(b, rad2, W - .050, .030, .004, .010, tilt=.036); c.add(b2, lambda f, q: (lambda i: i.put(ss(.0066, .0054, np.hypot((f['S'] % .038) - .019, (f['V'] - .5) * .030)), GO, 1))(Ink(LE, q)), (560, 32)); fz = float(rad2(W + .01, 0.)) + .014
    c.solid(plate(poly_star(4, .046, .34, 90), (0, W + .010, fz), 'hips', d=.012), WH, .2); c.solid(gem((0, W + .010, fz + .010), .0150, 'hips', h=1.), TL, 0, 1.)
    pa = np.radians(74); pr = float(rad2(W - .07, pa)) + .012; pp = np.array([np.sin(pa) * pr, W - .085, np.cos(pa) * pr]); pn = (np.sin(pa), 0, np.cos(pa)); c.solid(plate([(-.038, .040), (.038, .040), (.042, -.034), (.026, -.048), (-.026, -.048), (-.042, -.034)], pp, 'hips', pn, .040), LE, 0); c.solid(plate([(-.042, .044), (.042, .044), (.040, .006), (0, -.010), (-.040, .006)], pp + np.array(pn) * .022, 'hips', pn, .012), LE2, 0); c.solid(gem(pp + np.array(pn) * .034 + [0, .004, 0], .008, 'hips', pn, 1.), GO, 1.)
    # ---- a half skirt of night from the right hip round the back, dark above, a sky below
    r_ = np.random.default_rng(3); STARS = [(r_.uniform(.05, .95), r_.uniform(.45, .97), r_.uniform(.003, .012)) for _ in range(90)]
    def night(f, q, top=IN2, end=BL, tip='#46c8e8'):
        i = Ink(top, q); u, v, S_, L_ = f['U'], f['V'], f['S'], f['L']; i.grad(ss(.25, .85, v), end); i.grad(ss(.72, 1.05, v) * .8, tip); st = np.zeros(q)
        for cx, cy, r0 in STARS: st = np.maximum(st, ss(.0014, -.0006, star4((u - cx) * np.ptp(S_), (v - cy) * np.ptp(L_), r0, .14)))
        i.put(st, TW, 0, .8); return i, u, v, S_, L_
    def p_tail(f, q):
        i, u, v, S_, L_ = night(f, q); e = np.minimum(np.minimum(u, 1 - u) * np.ptp(S_), (1 - v) * np.ptp(L_)); i.dark(ss(.2, 1., -drape(u, v, 2.1, .8)), .32); i.put(ss(.0120, .0110, e), WH); bk = f['back'] > .5; j = Ink(INK, q); j.grad(v * .4, IN); i.col = np.where(bk[..., None], j.col, i.col); i.g = np.where(bk, 0, i.g); return i
    for n, a0, a1, y1, tip, sz in (('c1', 150, 226, KN - .22, lambda u: -.20 * (1 - np.abs(u - .5) * 1.2), (400, 620, 8)), ('c2', 230, 306, KN - .10, lambda u: -.22 * (1 - u), (400, 600, 9)), ('c0', 92, 146, KN - .02, lambda u: -.16 * u, (300, 440, 10))): p, ch = panel(b, rad2, n, a0, a1, W - .015, y1, (.008, .125), (1.4, .014), 15, 14, 4, tip=tip, wide=.24); c.add(twosided(p), p_tail, sz, ch=ch)
    # ---- the scarf: two loose turns at the neck and two long tails, the comet itself
    def turn(R0, Y0, H, th, ph, tl):
        a = np.linspace(-np.pi, np.pi, 49); m = np.linspace(0, 2 * np.pi, 15); A, M = np.meshgrid(a, m, indexing='ij'); fr = .5 + .5 * np.cos(A); rr = R0 + .018 * fr + (th + .004 * np.sin(A * 3 + ph)) * np.cos(M) + .0045 * np.sin(M * 4 + A * 2 + ph) ; yy = Y0 - tl * fr + (H + .006 * np.sin(A * 2 + ph)) * np.sin(M) + .0040 * np.sin(M * 5 + A * 3); P_ = np.stack([np.sin(A) * rr * 1.10, yy, np.cos(A) * rr * 1.04 + Q['neck'][2] + .004], -1); return grid(P_.transpose(1, 0, 2), {'chest': .7, 'neck': .3}, (0, 0, 0)), P_
    def p_sc(f, q): i = Ink(IN, q); fold_ = np.sin(f['V'] * 26 + np.sin(f['S'] * 30) * 1.1); i.dark(ss(.2, 1., fold_), .34); i.grad(ss(.4, 1., -fold_) * .5, BL); return i
    for kk, (R0, Y0, H, th, ph, tl) in enumerate(((.118, NK + .002, .040, .034, 0., .030), (.104, NK + .046, .034, .030, 2., .014))):
        g, P_ = turn(R0, Y0, H, th, ph, tl); ce = P_.mean(1)[:, None]; n_ = vb.vnormals(g.v, g.t); ref = np.repeat(np.stack([np.sin(np.linspace(-np.pi, np.pi, 49)) * R0 * 1.1, np.full(49, Y0), np.cos(np.linspace(-np.pi, np.pi, 49)) * R0 + Q['neck'][2]], 1)[None], 15, 0).reshape(-1, 3)
        if (n_ * (g.v - ref)).sum() < 0: g.t = g.t[:, ::-1]; n_ = -n_
        g.n = n_.astype(F); c.add(g, p_sc, (640, 120, 11 + kk))
    for k, (x0, w0, y1, w1, z1, xo) in enumerate(((.085, .036, .30, .125, -.74, .16), (.045, .034, .54, .105, -.92, -.02))):
        n = 13; u = np.linspace(-1, 1, n); tp = np.stack([x0 + u * w0, NK + .020 - .010 * u**2 + .012 * k, np.full(n, Q['neck'][2] - .150 - .006 * k)], 1); p, ch = cape2(b, 'sk'[k] + 'c', tp, y1, w1, z1, 2, 6, 24, (1.2, .020), .03, lambda q: -.10 * (1 - np.abs(q))); V_ = p.f['V']; p.v[:, 0] += (xo * V_**1.2).astype(F); p.f['pos'] = p.v.copy()
        ch = {a_: np.stack([q[:, 0] + xo * np.linspace(0, 1, len(q))**1.2, q[:, 1], q[:, 2]], 1) for a_, q in ch.items()}
        def p_sk(f, q):
            i, u, v, S_, L_ = night(f, q, IN, BL, TL); i.grad(ss(.80, 1.02, v), TW); i.g = np.maximum(i.g, ss(.62, 1., v) * .75); i.dark(ss(.2, 1., -drape(u, v, 1.4, .3)) * ss(.9, .6, v), .30); e = np.minimum(f['eu'], 9); i.put(ss(.0060, .0052, e) * ss(.75, .55, v), WH); return i
        c.add(p, p_sk, (480, 780, 6 + k), ch=ch, par='chest')
    kn = np.array([.066, NK + .012, Q['neck'][2] - .140]); c.solid(gem(kn + [0, 0, -.022], .0190, 'chest', (0, .1, -1), 1.), TL, 0, 1.); c.solid(ring(kn + [0, 0, -.018], .026, .006, 'chest', (0, .1, -1), 22, 7), WH, .2)
    pz = np.array([-.052, NK - .036, Q['neck'][2] + .158]); c.solid(plate(poly_star(4, .034, .26, 90), pz, 'chest', (-.35, .1, 1), .010), WH, .3); c.solid(gem(pz + [-.002, 0, .008], .0100, 'chest', (-.35, .1, 1), 1.), TL, 0, 1.)
    # ---- hair and the ring at the ear
    h = hair_a(s); hw = lambda x: b.warp(np.atleast_2d(np.asarray(x, float)), np.eye(len(BN))[[BI['head']]])[0]; ea = hw([s.R[0] * 1.02, s.EY - .040, -.006 + s.C[2]]); c.solid(plate(poly_star(4, .014, .3, 90), ea + [.002, -.026, 0], 'head', (1, 0, .3), .004), TL, 0, .9); c.solid(ring(ea, .0080, .0016, 'head', (1, 0, .2), 16, 5), WH, .4)
    def burn(i, f, cl):  # the meteor's arm
        a = f['arm']; on = (P(f)[..., 0] > 0) * ss(.10, .16, a) * (f['isarm'] > .4); k = cracks(P(f)); i.grad(on * ss(.16, .62, a) * .94, '#1a2350'); i.put(k * on * ss(.14, .40, a), TL, 0, 1.); i.put(ss(.035, .0, np.abs(nz(P(f), 26, 3))) * on * ss(.14, .5, a) * .8, TW, 0, 1.)
    hidden = [lambda f, p: np.where(f['isarm'] > .3, -1, tn(f, p) - .02), lambda f, p: np.where((f['isarm'] > .5) & (p.v[:, 0] < 0), np.minimum(f['arm'] - .10, .74 - f['arm']), -1), lambda f, p: np.where(f['isleg'] > .3, np.minimum(ln_(f, p) - .012, 9), -1), lambda f, p: np.where(f['isleg'] > .3, np.minimum(f['leg'] - .64, .90 - f['leg']), -1)]
    P9 = finish(c, s, h, hidden, body_paint=burn, out='/home/claude/new9/outA'); return c, P9
HC = ('#0a0c18', '#20264a', '#6f8ff0', '#35e6e0')
if __name__ == '__main__':
    import view9; view9.TIP = .95
    c, P9 = make(); sheet9(c, P9, '/tmp/ha1.png', ((0, None, None), (-.65, None, None), (2.5, None, None), (3.14, None, None)), hc=HC, W=430, H=900); head9(c, P9, '/tmp/ha2.png', (0, -.7, .9), sp=.62, dy=-.06, hc=HC)
