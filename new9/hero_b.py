"""Shihab redrawn, second idea: heir of the night. A long black coat with a tall collar, silver buckles, violet fire in the lining and in the seams. Drawn for this game only."""
from hero_a import *
import hero_a
from trim9 import cords
from cast9 import H_men, src_
BK, BK2, GR, GR2, SV, SV2, VI, VI2, VW, DP = '#1c1c26', '#0f0f16', '#4a4c5e', '#2c2d3b', '#d9deee', '#7f87a6', '#a468ff', '#5a2fd0', '#f1e4ff', '#2a1550'
def hair_b(s):
    h = H_men(s, 12, spikes=.55, puff=.010, length=1.05, crown=((30, 66, 16, 42, -6, 6, .046, .030), (20, 70, -4, 46, -24, 2, .048, .031), (10, 72, -24, 44, -44, 4, .044, .030), (-4, 70, -44, 40, -62, 0, .040, .028), (40, 64, 38, 38, 20, 10, .040, .024), (50, 62, 56, 34, 42, 2, .038, .026), (24, 74, 6, 54, -16, 20, .058, .024), (44, 70, 30, 52, 12, 24, .056, .022)))
    r = np.random.default_rng(3); L = lambda P, w, **k: h.lock(P, w, **{**dict(th=.36, n=16, peak=.38, root=.45, pw=.95), **k})
    for a0, a1, e1, l, fl, w in ((-176, -178, 44, .046, .080, .040), (150, 146, 46, .046, .086, .040), (-140, -146, 40, .044, .082, .038), (112, 108, 44, .044, .084, .036), (-104, -110, 40, .040, .078, .034), (80, 74, 46, .040, .076, .032), (-72, -78, 44, .038, .072, .030)): L([h.on(a0, 84, .026), h.on(a0, 74, .044), h.on(a1, 62, l + .010), h.on(a1, e1 + 8, l + .016), h.on(a1 + r.uniform(-4, 4), e1 - 6, fl)], w, col=int(r.integers(0, 2)))
    for sg in (-1, 1): L([h.on(sg * 66, 76, .024), h.on(sg * 66, 46, .034), h.on(sg * 72, 18, .030), h.on(sg * 74, -10, .022), h.on(sg * 68, -34, .022)], .0235, root=.4, peak=.40, n=16, th=.30, col=int(r.integers(0, 2)))
    return h
class Man(vb.Body):  # a man's build: wide ribs, straight sides, flat broad chest, thick neck, heavy arms
    def pose(s, p):
        q = super().pose(p); Y0, Y1 = s.Q['hips'][1], s.Q['neck'][1]; ix = [BI[a + b] for a in ('ar', 'fo', 'ha', 'fi', 'fj', 'tb') for b in 'LR']; tr = 1 - ss(.05, .55, p.w[:, ix].sum(1)); v = q.v.astype(np.float64); t = (v[:, 1] - Y0) / (Y1 - Y0); tr = tr * ss(1.02, .90, t) * ss(-.62, -.30, t)
        kx = np.interp(t, [-.45, -.15, .05, .20, .35, .48, .60, .74, .88, 1.], [.97, .97, 1.08, 1.20, 1.27, 1.24, 1.16, 1.07, 1.02, 1.]); v[:, 0] *= 1 + (kx - 1) * tr
        zb = np.interp(t, [.0, .20, .40, .55, .75, 1.], [0, -.006, -.014, -.014, -.008, 0]) * tr; v[:, 2] += zb * ss(.02, -.04, v[:, 2]); ax = np.abs(v[:, 0]); side = ss(.05, .11, ax) * ss(.0, .05, v[:, 2]) * np.interp(t, [.05, .25, .45, .6], [0, 1, 1, 0]); v[:, 2] += .012 * side * tr
        q.v = v.astype(F); q.n = vb.vnormals(q.v, q.t); return q
    def muscle(s, p):
        v = p.v; n = p.n; ax = np.abs(v[:, 0]); u = np.stack([ax, v[:, 1], v[:, 2]], 1); H = lambda c, r: np.exp(-((np.abs(u - np.array(c)) / np.array(r))**2.6).sum(1))
        d = .009 * H((.075, 1.315, .08), (.085, .045, .06)) + .018 * H((.135, 1.365, .0), (.05, .05, .07)) + .016 * H((.220, 1.36, .015), (.07, .05, .06)) + .012 * H((.215, 1.33, -.03), (.07, .04, .05)) + .018 * H((.115, 1.25, -.04), (.05, .10, .07)) + .022 * H((.045, 1.415, -.045), (.06, .04, .05)) + .014 * H((.37, 1.35, 0), (.07, .06, .06)) + .010 * H((.06, .44, -.06), (.05, .09, .05)) + .010 * H((.075, .78, .06), (.05, .14, .06)); return n * (d * s.musc)[:, None]
def make(name='shihab'):
    s = Base('C').use(); b = Man(leg=1.15, torso=1.03, arm=1.07, sh=1.34, hip=.90, waist=.92, depth=1.06, thick=(1.36, 1.30, 1.10, 1.08), neck=1.26, head=.905, hand=1.13, foot=1.05, musc=1.); z = Zones(b); W, NK, CH, KN = z.W, z.NK, z.CH, z.KN; Q = b.Q
    def scar(im, gl, q): k = band((q['X'] - .043) + (q['Y'] - q['EY']) * .22, .0011, .0006) * ss(q['EY'] - .045, q['EY'] - .036, q['Y']) * ss(q['EY'] + .036, q['EY'] + .028, q['Y']) * (np.abs(q['Y'] - q['EY']) > .010) * q['fr']; return mixc(im, hexc('#c56a78'), k * .9), gl
    fo = dict(skin='#ffe2d4', hair='#17161f', under='#16151d', eye=[('#1c0a4a', '#6f35e0', '#c08aff', '#fbeeff')], pupil='slit', lw=2.2, bw=4.2, ir=1.10, lashc='#0e0c14', eh=.96, ew=1.08, tilt=.15, by=-.0078, btilt=.20, jaw=.013, jw=.12, nb=.05, eglow=.75, mark=scar)
    if name == 'mirror': fo.update(skin='#cfcbe2', hair='#d8dfee', under='#aeb6cc', eye=[('#2a2c44', '#7d88b4', '#cfe0ff', '#ffffff')], browc='#8a92ac', lashc='#1a1826')
    c = Char9(name, b, fo); reserve(c, [(600, 420), (820, 520), (420, 420), (560, 300), (1080, 520), (400, 620), (400, 620), (300, 640), (420, 860), (420, 860), (300, 640), (420, 120)]); put_face(c, s, fo); FT_, FB = Folds(s, 'tops'), Folds(s, 'bottoms'); P = lambda f: f['pos']
    FT = lambda f: FT_(f['raw']) * (1 - ss(.02, .3, f['fill'])) * (1 - ss(.115, .150, np.abs(f['pos'][..., 0])) * ss(.30, .20, f['arm']) * ss(CH - .02, CH + .06, f['pos'][..., 1]))
    armL, armR = Limb(b, Q['arL'], Q['foL'], (0, 1, 0)), Limb(b, Q['arR'], Q['foR'], (0, 1, 0)); foL, foR = Limb(b, Q['foL'], Q['haL'], (0, 1, 0)), Limb(b, Q['foR'], Q['haR'], (0, 1, 0))
    # ---- shirt, open at the throat, two crossed straps
    tn = torso(z, W - .03, .050, 34, -.012, .03); t = shell(b, tn, lambda f, p: .0055, 0, 2, 0, pre=1); pip = cords(t, .0036, lambda V: V[:, 1] > CH + .02); t = roll_torso(t.hem(.004), CH + .03); [c.solid(k, SV2, .4) for k in pip]
    def p_sh(f, sh):
        i = Ink(GR2, sh); p = P(f); x, y, zz = p[..., 0], p[..., 1], p[..., 2]; fr = zz > 0; fold(i, FT(f), .5, .24); i
        for sg in (-1, 1): d = (x * sg) * .72 + (y - CH + .010) * .69; i.put(band(d, .0150) * fr * (y < NK - .02), BK2); i.put(band(np.abs(d) - .0128, .0010) * fr * (y < NK - .02), SV2, .5)
        return i
    c.add(t, p_sh, (600, 420, 0)); fzc = float(max(p_[2] for p_ in t.v[(np.abs(t.v[:, 0]) < .03) & (np.abs(t.v[:, 1] - CH + .010) < .03)])); g0 = np.array([0, CH - .010, fzc + .006])
    c.solid(plate(poly_star(4, .050, .30, 90), g0, 'chest', (0, .05, 1), .010), SV, .8); c.solid(plate(poly_star(4, .034, .34, 135), g0 + [0, 0, .002], 'chest', (0, .05, 1), .008), SV2, .8); c.solid(gem(g0 + [0, 0, .011], .0150, 'chest', (0, .05, 1), 1.2), VI, 0, 1.)
    # ---- slim trousers, boots to the knee with buckles
    ln_ = legs(z, .72); lg = shell(b, ln_, lambda f, p: .0085 + .007 * ss(.02, .2, f['leg']) * ss(.66, .42, f['leg']), 1, 2, .006); a_, b_ = split(lg, lg.v[:, 0].astype(float)); tr = []
    for q, k, sg in ((a_, 'L', 1), (b_, 'R', -1)): L = Limb(b, Q['th' + k], Q['sh' + k], (sg, 0, 0), .16, side=sg); q = roll_limb(q, L); q.uv[:, 0] = q.uv[:, 0] * .485 + (.0 if sg > 0 else .515); tr.append(q)
    lg = join(tr); c.add(lg, lambda f, sh: fold(Ink('#262731', sh).grad(ss(.05, .75, f['leg']) * .5, BK2), FB(f['raw']), .5, .26), (820, 520, 1))
    sh_ = s.p['shoes'].copy(); v = b.warp(sh_.v.astype(np.float64), sh_.w); shp = Part(v, sh_.t, sh_.uv, sh_.w, None, {'raw': sh_.v.copy(), 'pos': v.astype(F)}); lo = b.body.v[:, 1].min(); shp.v[:, 1] += (lo - shp.v[:, 1].min()); shp.v[:, 0] = np.sign(shp.v[:, 0]) * (Q['ftL'][0] + (np.abs(shp.v[:, 0]) - Q['ftL'][0]) * .90); shp.f['pos'] = shp.v.copy(); shp.n = vb.vnormals(shp.v, shp.t)
    def p_sho(f, sh_p): T = s.tx['shoes'].astype(F); g = crisp(T[..., :3].mean(2), sh_p[1], sh_p[0]); i = Ink(BK, sh_p); y = P(f)[..., 1] - lo; i.col = hexc(BK) * np.clip((g - 26) / 50, .5, 1.2)[..., None]; i.put(ss(.028, .024, y), BK2); i.put(band(y - .029, .0014), VI, 0, .9); zz = P(f)[..., 2] - Q['ftL'][2]; i.put(ss(.122, .127, zz + .25 * (y - .05)) * ss(.031, .035, y), SV2, .85); return i
    c.add(shp, p_sho, (420, 420, 2))
    bt = shell(b, lambda f, p: np.minimum((f['leg'] - .545) * .5, (.955 - f['leg']) * .5) - 9 * (f['isleg'] < .3), lambda f, p: .0150 + .006 * ss(.64, .54, f['leg']), 1, 3, .010, pre=1); a_, b_ = split(bt, bt.v[:, 0].astype(float)); tr = []
    for q, k, sg in ((a_, 'L', 1), (b_, 'R', -1)): L = Limb(b, Q['sh' + k], Q['ft' + k], (sg, 0, .0), .13, side=sg); q = roll_limb(q, L); q.uv[:, 0] = q.uv[:, 0] * .485 + (.0 if sg > 0 else .515); tr.append(q)
    bt = join(tr)
    def p_bt(f, sh_p):
        i = Ink(BK, sh_p); l = f['leg']; an = np.degrees(f['an']); i.grad(ss(.6, .95, l) * .6, BK2); i.dark(ss(.3, .9, np.sin(l * 140)) * ss(.84, .93, l), .3)
        for y0 in (.62, .70, .78): i.put(band(l - y0, .0120, .0012), BK2); i.put(band(np.abs(l - y0) - .0110, .0010, .0006), SV2, .6); i.put((np.maximum(np.abs(an) / 9., np.abs(l - y0) / .0155) < 1) * (np.maximum(np.abs(an) / 6., np.abs(l - y0) / .0085) > 1), SV, .9)
        return i
    c.add(bt, p_bt, (560, 300, 3))
    def hoop(L9, t0, t1, cap, gap, w): T9, Q9 = np.meshgrid(np.linspace(t0, t1, 4), np.linspace(-np.pi, np.pi, 33), indexing='ij'); r9 = np.minimum(L9.rad(T9, Q9), cap) + gap + .004 * np.sin((T9 - t0) / (t1 - t0) * np.pi); return grid(L9.at(T9, Q9, r9), w, L9.A)
    for k9 in 'LR': G9 = Limb(b, Q['sh' + k9], Q['ft' + k9], (0, 0, 1), .11, 30, 24); c.add(hoop(G9, .040, .072, .062, .022, {'sh' + k9: 1.}), lambda f, q: Ink(SV2, q).put(ss(.24, .16, np.minimum(f['V'], 1 - f['V'])), SV), (260, 40)); pt = G9.plate(-.050, .085, 46, .012, {'sh' + k9: 1.}, 13, 9, (.002, .003), .014, lambda x: .060 * np.abs(x)**1.4, lambda x: .060 * (1 - np.abs(x)) - .034); armor(c, pt, lambda f, sh: Ink(GR, sh).grad(f['V'] * .7, GR2).put(ss(.0085, .0075, f['e']), SV, .8).put(ss(.001, -.001, S4(f['S'], f['L'] - np.ptp(f['L']) * .45, .030)), VI, 0, 1.), (120, 130), ('#d9deee', .8), .006, BK2)
    # ---- the coat: black, fitted, long; seams that glow
    op = lambda y: np.interp(y, [W - .04, W + .06, CH, NK - .03, NK + .06], [20, 21, 27, 40, 62]); ct = torso(z, W - .055, .0, 40, -.004, .13, opened=op); bc = shell(b, ct, lambda f, p: .0170 + .010 * ss(CH + .06, W + .12, p.v[:, 1]) + .010 * ss(.05, .3, f['isarm']), 1, 5, 0, pre=1); [c.solid(k, SV, .7) for k in cords(bc, .0056, lambda V: (V[:, 1] > W - .02) & (np.abs(V[:, 0]) < .115) & (V[:, 2] > .012))]; [c.solid(k, BK2) for k in cords(bc, .0050, lambda V: (np.abs(V[:, 0]) >= .115))]; bc = roll_torso(bc.hem(.006), CH + .03)
    def p_coat(f, sh_p):
        i = Ink(BK, sh_p); p = P(f); x, y, zz = p[..., 0], p[..., 1], p[..., 2]; a = np.degrees(np.abs(np.arctan2(x, zz))); fold(i, FT(f), .5, .30); i.grad(ss(CH, W - .05, y) * .5, BK2); ed = (a - np.interp(y, [W - .04, W + .06, CH, NK - .03, NK + .06], [20, 21, 27, 40, 62])) * .0021; fr = (zz > -.02) * (np.abs(x) < .17) * ss(NK + .02, NK, y)
        i.put(ss(.0070, .0060, ed) * fr, SV, .8); i.put(band(ed - .0130, .0012) * fr, SV2, .6); i.put(band(np.abs(x) - .110 + .12 * (y - W), .0014) * (y < CH + .02), VI, 0, .8)
        for k in range(4): yb = W + .010 + .045 * k; i.put(ss(.0062, .0052, np.hypot(ed - .028, y - yb)) * fr, SV, .9)
        bk = zz < 0; yc = CH + .020; X = np.where(bk, -x, 9.); i.put(ss(.0012, -.0012, S4(X, (y - yc) * .62, .078)), VI, 0, 1.); i.put(ss(.0012, -.0012, S4(X * 1.7, (y - yc), .078)) * .0 + band(np.hypot(X, y - yc) - .050, .0016), VI, 0, .9); i.put(ss(.0012, -.0012, S4(X * .7071 - (y - yc) * .7071, X * .7071 + (y - yc) * .7071, .046)), VW, 0, 1.); return i
    c.add(bc, p_coat, (1080, 520, 4))
    def slv(side, a1, L1): q = shell(b, arms(.105, a1, side), lambda f, p: .030 - .008 * ss(.12, .30, f['arm']) + .008 * ss(.12, .30, f['arm']) * ss(.62, .40, f['arm']) + .006 * ss(a1 - .22, a1, f['arm']) + .0030 * np.sin(f['arm'] * 60 + 2 * np.arctan2(p.v[:, 2], p.v[:, 1])) * ss(.2, .5, f['arm']), 1, 2, .008, pre=1); return roll_limb(q, L1)
    def p_slv(f, q): i = Ink(BK, q); a = f['arm']; i.grad(ss(.25, .95, a) * .4, BK2); fold(i, FT(f), .5, .30); i.put(band(f['an'], .020, .010) * ss(.18, .22, a), VI, 0, .8); return i
    c.add(slv(-1, .90, armR), p_slv, (400, 620, 5)); c.add(slv(1, .90, armL), p_slv, (400, 620, 6))
    for L9, k9 in ((foR, 'R'), (foL, 'L')):
        w9 = {'fo' + k9: 1.}; cf = L9.plate(.095, .205, 179., .0310, w9, 27, 7, (.012, .000), .0, lambda x: .020 * np.abs(x)**2, None); armor(c, cf, lambda f, q: Ink(DP, q).grad(f['V'] * .7, VI2).put(ss(.0085, .0075, f['e']), SV, .8), (240, 110), ('#d9deee', .8), .005, BK2)
        for tt in (.012, .046): c.add(hoop(L9, tt, tt + .018, .050, .030, w9), lambda f, q: Ink(BK2, q).put(ss(.26, .18, np.minimum(f['V'], 1 - f['V'])), SV2, .7), (240, 24))
    gl = shell(b, arms(.885, 1.02), lambda f, p: .0075, 0, 2, .006, pre=1); c.add(gl, lambda f, q: Ink(BK2, q).put(ss(.0050, .0040, f['e']), SV2, .5), (420, 120, 11))
    # tall collar
    a = np.radians(np.linspace(38, 322, 37)); t_ = np.linspace(0, 1, 8); A_, T_ = np.meshgrid(a, t_); d_ = np.abs(np.degrees(A_) - 180); hh = .112 * ss(142, 112, d_) + .016; rr = .090 + .016 * ss(60, 120, d_) + .040 * T_**1.3 + .020 * T_**2 * ss(90, 130, d_); Y_ = NK - .022 - .046 * ss(74, 130, d_) + hh * T_; col_ = grid(np.stack([np.sin(A_) * rr * 1.06, Y_, np.cos(A_) * rr * 1.08 + Q['neck'][2] - .006], -1), {'chest': 1.}, (0, NK, Q['neck'][2]))
    def p_col(f, q): i = Ink(BK, q); e = np.minimum(f['eu'], f['e1']); i.put(ss(.0068, .0058, e), SV, .8); i.put(band(e - .0125, .0011), SV2, .6); return i
    bk, rm = backing(col_, .006); c.add(col_, p_col, (420, 100)); c.solid(bk, VI2, 0, .25, ink=0.); c.solid(rm, SV, .8, ink=.6)
    # ---- belts and chain
    rad = Rad([b.body, lg, t, bc]); b1 = belt(b, rad, W + .012, .046, .003, .012); c.add(b1, lambda f, q: Ink(BK2, q).put(ss(.13, .08, np.minimum(f['V'], 1 - f['V'])), SV2, .6), (560, 40)); rad2 = Rad([b.body, lg, t, bc, b1]); b2 = belt(b, rad2, W - .034, .032, .003, .010, tilt=-.034); c.add(b2, lambda f, q: Ink(BK, q).put(ss(.0062, .0050, np.hypot((f['S'] % .034) - .017, (f['V'] - .5) * .032)), SV, .9), (520, 32)); fz = float(rad2(W + .01, 0.)) + .014
    c.solid(plate([(-.040, .026), (.040, .026), (.046, 0), (.040, -.026), (-.040, -.026), (-.046, 0)], (0, W + .012, fz), 'hips', d=.012), SV, .9); c.solid(gem((0, W + .012, fz + .010), .0135, 'hips', h=1.), VI, 0, 1.)
    ch_ = [np.array([np.sin(np.radians(q)) * (float(rad2(W - .05, np.radians(q))) + .016), W - .030 - .075 * np.sin(np.pi * k / 8), np.cos(np.radians(q)) * (float(rad2(W - .05, np.radians(q))) + .016)]) for k, q in enumerate(np.linspace(22, 96, 9))]; c.solid(tube([tuple(p_) for p_ in ch_], .0036, 'hips', 6, 24), SV, 1.)
    # ---- the tails: long and black, their lining and hems a violet fire
    def fire(v, u, k=1.): n1 = np.sin(u * 23 + 3 * np.sin(u * 7)) * .5 + np.sin(u * 51 + 1.3) * .28 + np.sin(u * 11 + .6) * .4; return ss(.0, .10, v - (.80 + .085 * n1) * k), ss(.0, .06, v - (.89 + .075 * n1) * k)
    def p_tail(f, q):
        i = Ink(BK, q); u, v, S_, L_ = f['U'], f['V'], f['S'], f['L']; i.grad(ss(.1, .7, v) * .7, BK2); dr = drape(u, v, 2.1, .8); i.dark(ss(.1, 1., -dr), .45); i.grad(ss(.4, 1., dr) * .35, GR); f1, f2 = fire(v, u); i.put(f1, VI2, 0, .45); i.put(f2, VI, 0, .9); i.put(ss(.95, 1., v) * f2, VW, 0, 1.); e = np.minimum(u, 1 - u) * np.ptp(S_); i.put(ss(.0068, .0058, e) * ss(.86, .72, v), SV, .8)
        bk = f['back'] > .5; j = Ink(DP, q); j.grad(ss(.0, .9, v), VI2); j.dark(ss(.2, 1., dr), .35); j.put(f2, VI, 0, .9); i.col = np.where(bk[..., None], j.col, i.col); i.m = np.where(bk, 0, i.m); i.g = np.where(bk, np.maximum(j.g, .20), i.g); return i
    for n, a0, a1, y1, tip, sz in (('c0', 23, 84, KN - .06, lambda u: -.16 * u - .02 * np.sin(u * 15), (300, 640, 7)), ('c1', 87, 175, KN - .34, lambda u: -.10 * (1 - np.abs(u - .55)) - .025 * np.sin(u * 17), (420, 860, 8)), ('c2', 185, 273, KN - .34, lambda u: -.10 * (1 - np.abs(u - .45)) - .025 * np.sin(u * 17 + 2), (420, 860, 9)), ('c3', 276, 337, KN - .06, lambda u: -.16 * (1 - u) - .02 * np.sin(u * 15), (300, 640, 10))): p, ch = panel(b, rad, n, a0, a1, W - .030, y1, (.006, .135), (1.7, .015), 17, 16, 4, tip=tip, wide=.22); c.add(twosided(p), p_tail, sz, ch=ch)
    # ---- shoulders: one tall guard on the right with three blades, a strap on the left
    def dome(L, R, t0, t1, ph, w, nu=19, nv=10, tip0=None, tip1=None):
        X, V = np.meshgrid(np.linspace(-1, 1, nu), np.linspace(0, 1, nv)); q = np.radians(ph) * X; a0 = t0 + (tip0(X) if tip0 else 0); e = t1 + (tip1(X) if tip1 else 0); T = np.radians(a0 + (e - a0) * V); return grid(L.A + L.o * .004 + L.d[None, None] * (np.sin(T) * R)[..., None] + (L.o[None, None] * np.cos(q)[..., None] + L.f[None, None] * np.sin(q)[..., None]) * (np.cos(T) * R)[..., None], w, L.A)
    R0_ = float(armR.rad(np.array(.02), np.array(0.))) + .060; ar = lambda k: {'arR': k, 'clR': 1 - k}
    def p_g(f, sh): i = Ink(GR, sh); i.m[:] = .55; i.grad(f['V'] * .7, GR2); i.put(ss(.0085, .0075, f['e']), SV, .9); i.put(band(np.abs(f['S']) - .30 * np.ptp(f['S']) * (1 - f['V'] * .5), .0014) * ss(.012, .014, f['e']), VI, 0, .9); return i
    armor(c, dome(armR, R0_, -38, 36, 78, ar(.35), tip0=lambda x: 24 * np.abs(x)**1.6, tip1=lambda x: 24 * (1 - np.abs(x)) - 8), p_g, (260, 200), ('#d9deee', .9), .008, BK2)
    for k, (t0, t1, g, ph) in enumerate(((.052, .132, .046, 74), (.106, .182, .038, 66))): armor(c, armR.plate(t0, t1, ph, g, ar(.75 + .12 * k), 17, 6, (.012, .014), .003, lambda x: .018 * np.abs(x)**1.5, lambda x: .060 * (1 - np.abs(x)) - .020), p_g, (210, 96), ('#d9deee', .9), .007, BK2)
    for k, (q9, ln) in enumerate(((-26, .085), (4, .120), (34, .090))): cq = np.radians(q9); cn = nrm((armR.o * np.cos(cq) + armR.f * np.sin(cq))[None])[0]; cc = armR.A + armR.o * .004 + cn * (R0_ - .006) - armR.d * .010; dr_ = nrm((cn * .72 - armR.d * .70 + np.array([0, .25, 0]))[None])[0]; c.solid(plate([(-.018, -.010), (0, -.020), (.018, -.010), (.010, ln * .55), (0, ln), (-.010, ln * .55)], cc, 'clR', nrm((cn * .6 + armR.d * .8)[None])[0], .012, tuple(dr_), .55), SV2 if k != 1 else SV, .9)
    # ---- hair, ear
    h = hair_b(s); hw = lambda x: b.warp(np.atleast_2d(np.asarray(x, float)), np.eye(len(BN))[[BI['head']]])[0]; ea = hw([s.R[0] * 1.02, s.EY - .040, -.006 + s.C[2]]); c.solid(ring(ea, .0085, .0018, 'head', (1, 0, .2), 16, 5), SV, 1.); c.solid(gem(ea + [.001, -.022, 0], .0062, 'head', (1, 0, .3), 2.4, .7), VI, 0, 1.)
    hidden = [lambda f, p: np.where(f['isarm'] > .3, -1, tn(f, p) - .02), lambda f, p: np.where((f['isarm'] > .5), np.minimum(f['arm'] - .10, .86 - f['arm']), -1), lambda f, p: np.where(f['isleg'] > .3, np.minimum(ln_(f, p) - .012, 9), -1), lambda f, p: np.where(f['isleg'] > .3, np.minimum(f['leg'] - .58, .90 - f['leg']), -1)]
    P9 = finish(c, s, h, hidden, out='/home/claude/new9/out' + ('M' if name == 'mirror' else 'B')); return c, P9
HC = ('#08080d', '#1e1c2a', '#8f86c8', '#6a4ad0')
if __name__ == '__main__':
    import view9; view9.TIP = .55
    c, P9 = make(); sheet9(c, P9, '/tmp/ha1.png', ((0, None, None), (-.65, None, None), (2.5, None, None), (3.14, None, None)), hc=HC, W=430, H=900); head9(c, P9, '/tmp/ha2.png', (0, -.7, .9), sp=.62, dy=-.06, hc=HC)
