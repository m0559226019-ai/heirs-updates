"""Shihab, third design: heir of the meteor. Ivory coat over midnight blue, worked in gold; a half mantle with the star chart, a star-metal arm. Drawn for this game only."""
from view9 import *
from wrap import *
from hero_hair import shihab_hair
IV, IV2, NV, NV2, BK, GO, GOl, CR, CR2, TL, ST, ST2, LE, LE2 = '#f3ece0', '#cfc6d4', '#26325f', '#141a3a', '#1a1b28', '#e0ac50', '#ffe2a0', '#a82c3e', '#6a1728', '#59f0dc', '#46587f', '#7d93c4', '#33262f', '#1d151c'
def make(name='shihab', fo2=None, pal=None):
    s = Base('C').use(); b = vb.Body(leg=1.07, torso=1.03, arm=1.04, sh=1.24, hip=.97, waist=1.02, depth=1.08, thick=(1.24, 1.18, 1.12, 1.08), neck=1.16, head=.96, hand=1.05, musc=.55); z = Zones(b); W, NK, CH, KN = z.W, z.NK, z.CH, z.KN; Q = b.Q
    fo = dict(skin='#ffe4d2', hair='#1c1c2a', under='#1b1c2a', eye=[('#06222e', '#0f7f8c', '#46dccb', '#e6fff6')], pupil='star', lw=1.6, bw=2.6, ir=1.10, lashc='#120e18', eh=.90, ew=1.03, tilt=.07, by=-.0055, btilt=.10, jaw=.007, jw=.06, nb=.06); fo.update(fo2 or {})
    c = Char9(name, b, fo); reserve(c, [(640, 440), (820, 560), (420, 420), (660, 300), (1160, 560), (400, 600), (400, 350), (900, 760), (540, 160), (270, 380), (340, 580), (340, 580), (270, 380)]); put_face(c, s, fo); FT, FB = Folds(s, 'tops'), Folds(s, 'bottoms'); P = lambda f: f['pos']; armL, armR = Limb(b, Q['arL'], Q['foL'], (0, 1, 0)), Limb(b, Q['arR'], Q['foR'], (0, 1, 0)); foL, foR = Limb(b, Q['foL'], Q['haL'], (0, 1, 0)), Limb(b, Q['foR'], Q['haR'], (0, 1, 0))
    def steel(star=0., rim=.0072, vein=0.):
        def pt(f, sh):
            i = Ink(ST, sh); i.m[:] = .80; e, S_, L_ = f['e'], f['S'], f['L']; i.grad(ss(.0, 1., f['V']) * .6, '#28345a'); i.grad(ss(.3, .0, f['V']) * .35, ST2); lt, _ = star8(S_, L_, .036, .055); i.put(lt * ss(rim + .008, rim + .012, e) * .26, ST2, .9); i.put(ss(rim + .0007, rim - .0007, e) + band(e - rim - .0042, .0009), GO, 1)
            if star: y = L_ - np.ptp(L_) * .52; i.put(ss(.0010, -.0010, starN(S_, y, star, 8, .42)), GO, 1); i.put(ss(.0010, -.0010, starN(S_, y, star * .60, 8, .46)), NV2, .4); i.put(ss(.0010, -.0010, starN(S_, y, star * .40, 4, .28)), TL, 0, 1.)
            if vein: i.put(band(np.abs(S_) - np.ptp(S_) * .20 - .006 * np.sin(L_ * 90), .0012, .0008) * ss(rim + .006, rim + .010, e), TL, 0, vein)
            return i
        return pt
    # ---- vest: midnight blue, high collar, gold fastenings
    tn = torso(z, W - .03, .010, 40, .046, .06); t = shell(b, tn, lambda f, p: .0060 + .003 * ss(NK - .01, NK + .05, p.v[:, 1]), 0, 2, .006, pre=1); t = roll_torso(t, CH + .03)
    def p_vest(f, sh):
        i = Ink(NV, sh); p = P(f); x, y, zz = p[..., 0], p[..., 1], p[..., 2]; e = f['e']; fr = zz > 0; i.grad(ss(CH + .05, W, y) * .55, NV2); fold(i, FT(f['raw']), .5, .22); i.put(ss(.0060, .0048, e) * (y > NK - .04), GO, 1); i.put(band(e - .0100, .0010) * (y > NK - .02), GO, 1)
        i.put(band(x, .0135) * fr * (y < NK), NV2); i.put((band(np.abs(x) - .0142, .0011) + ss(.0056, .0044, np.hypot(x, (y - .012) % .036 - .018))) * fr * (y < NK - .004), GO, 1); u = np.arctan2(x, zz + .018) * .066; q = .024; X = (u / q) % 1 - .5; Y = (y - NK - .020) / q; i.put(ss(.03, -.03, np.hypot(X, Y) - .40 * (.55 + .45 * np.abs(((np.arctan2(Y, X) / (np.pi / 4)) % 1) * 2 - 1))) * (y > NK - .004) * ss(.012, .014, e), GO, 1)
        ln, st = star8(np.arctan2(x, zz) * .15, y, .040, .045); i.put(ln * (y < NK - .01) * ss(.018, .022, np.abs(x)) * .30, '#5a6cae'); return i
    c.add(t, p_vest, (640, 440, 0))
    # ---- trousers
    ln_ = legs(z, .72); lg = shell(b, ln_, lambda f, p: .0075 + .008 * ss(.02, .2, f['leg']) * ss(.66, .42, f['leg']), 1, 2, .006); a_, b_ = split(lg, lg.v[:, 0].astype(float)); tr = []
    for q, k, sg in ((a_, 'L', 1), (b_, 'R', -1)):
        L = Limb(b, Q['th' + k], Q['sh' + k], (sg, 0, 0), .16, side=sg); q = roll_limb(q, L); q.uv[:, 0] = q.uv[:, 0] * .485 + (.0 if sg > 0 else .515); tr.append(q)
    lg = join(tr)
    def p_lg(f, sh):
        i = Ink('#2b2e44', sh); i.grad(ss(.05, .75, f['leg']) * .55, '#191b2b'); fold(i, FB(f['raw']), .62, .30); an = np.degrees(f['an']); il = ss(.35, .6, f['isleg']); i.put(ss(9.5, 8.5, np.abs(an)) * il, NV); i.put(band(np.abs(an) - 9.8, .9, .5) * il, GO, 1); q = (f['t'] / .034) % 1 - .5; i.put(ss(.16, .10, np.abs(q) + np.abs(an) / 26) * il, GO, 1); return i
    c.add(lg, p_lg, (820, 560, 1))
    # ---- boots: the sample's sole and foot under our own shaft, cuff and greave
    sh_ = s.p['shoes'].copy(); v = b.warp(sh_.v.astype(np.float64), sh_.w); shp = Part(v, sh_.t, sh_.uv, sh_.w, None, {'raw': sh_.v.copy(), 'pos': v.astype(F)}); lo = b.body.v[:, 1].min(); shp.v[:, 1] += (lo - shp.v[:, 1].min()); shp.v[:, 0] = np.sign(shp.v[:, 0]) * (Q['ftL'][0] + (np.abs(shp.v[:, 0]) - Q['ftL'][0]) * .90); shp.f['pos'] = shp.v.copy(); shp.n = vb.vnormals(shp.v, shp.t); ty = shp.v[:, 1].max()
    def p_sho(f, sh_p):
        T = s.tx['shoes'].astype(F); g = crisp(T[..., :3].mean(2), sh_p[1], sh_p[0]) if T.ndim == 3 else T; i = Ink(LE, sh_p); y = P(f)[..., 1] - lo; g = np.clip((g - 26) / 50, .45, 1.12); i.col = hexc(LE) * g[..., None]; i.put(ss(.034, .030, y), '#120d12'); i.put(band(y - .034, .0022), GO, 1); zz = P(f)[..., 2] - Q['ftL'][2]; toe = ss(.128, .134, zz + .25 * (y - .05)) * ss(.034, .038, y); i.put(toe, ST, .85); i.put(band(zz + .25 * (y - .05) - .131, .0030, .001) * ss(.034, .038, y), GO, 1); return i
    c.add(shp, p_sho, (420, 420, 2))
    bt = shell(b, lambda f, p: np.minimum((f['leg'] - .52) * .5, (.955 - f['leg']) * .5) - 9 * (f['isleg'] < .3), lambda f, p: .0150 + .008 * ss(.62, .52, f['leg']) + .004 * ss(.88, .95, f['leg']), 1, 3, .008, pre=1); a_, b_ = split(bt, bt.v[:, 0].astype(float)); tr = []
    for q, k, sg in ((a_, 'L', 1), (b_, 'R', -1)): L = Limb(b, Q['sh' + k], Q['ft' + k], (sg, 0, .0), .13, side=sg); q = roll_limb(q, L); q.uv[:, 0] = q.uv[:, 0] * .485 + (.0 if sg > 0 else .515); tr.append(q)
    bt = join(tr)
    def p_bt(f, sh_p):
        i = Ink(LE, sh_p); l = f['leg']; an = np.degrees(f['an']); i.grad(ss(.6, .95, l) * .6, LE2); i.dark(ss(.2, .9, nz(P(f), 30, 4)) * ss(.75, .93, l), .42); i.dark(ss(.3, .9, np.sin(l * 150)) * ss(.84, .93, l), .3); i.put(band(np.abs(an) - 14, 1.2, .8), GO, 1); i.put(ss(.0065, .0052, f['e']) * (l < .7), GO, 1)
        for y0 in (.70, .80): i.put(band(l - y0, .010, .0012), LE2); i.put(band(np.abs(l - y0) - .0095, .0012, .0008), GO, 1); i.put(ss(5.5, 4.5, np.abs(an)) * band(l - y0, .008, .001), GO, 1)
        return i
    c.add(bt, p_bt, (660, 300, 3))
    for sg, k in ((1, 'L'), (-1, 'R')):
        G = Limb(b, Q['sh' + k], Q['ft' + k], (sg * .16, 0, 1), .13, 30, 24, sg); sw = {'sh' + k: 1.}
        def p_cuff(f, q): i = Ink(NV, q); e = f['e']; i.grad(f['V'] * .5, NV2); kasab(i, f['S'], f['e1'], .030, IV, '#c98f34'); i.put(ss(.0055, .0045, e), GO, 1); return i
        cf = G.plate(-.045, .040, 176, .0215, sw, 27, 6, (.010, .004), .002, lambda x: .030 * np.abs(x)**1.5 - .012 * (1 - np.abs(x)), lambda x: .026 * (1 - np.abs(x)) - .010); armor(c, cf, p_cuff, (300, 100), ('#e0ac50', 1.), .005, CR2)
        armor(c, G.plate(.062, .372, 44, .0140, sw, 13, 12, (.005, .009), .003, lambda x: .060 * np.abs(x)**1.5, lambda x: .050 * (1 - np.abs(x)) - .030), steel(0, vein=.9), (130, 230)); armor(c, G.plate(-.080, .070, 42, .0260, sw, 13, 9, (.002, .003), .014, lambda x: .060 * np.abs(x)**1.4, lambda x: .056 * (1 - np.abs(x)) - .034), steel(.020), (120, 140))
    # ---- the coat: ivory, open over the vest, its facings embroidered
    op = lambda y: np.interp(y, [W - .04, W + .06, CH, NK - .03, NK + .06], [17, 19, 25, 40, 62]); ct = torso(z, W - .055, .0, 40, .030, .10, opened=op); bc = shell(b, ct, lambda f, p: .0170 + .010 * ss(W + .10, CH, p.v[:, 1]) * ss(NK, CH + .06, p.v[:, 1]) + .010 * ss(W + .05, W - .06, p.v[:, 1]) + .010 * ss(.05, .3, f['isarm']), 1, 5, .010, pre=1); bc = roll_torso(bc, CH + .03)
    def p_coat(f, sh_p):
        i = Ink(IV, sh_p); p = P(f); x, y, zz = p[..., 0], p[..., 1], p[..., 2]; e = f['e']; a = np.degrees(np.abs(np.arctan2(x, zz))); i.grad(ss(CH, W - .05, y) * .30, IV2); fold(i, FT(f['raw']), .26, .04); edge = (a - np.interp(y, [W - .04, W + .06, CH, NK - .03, NK + .06], [17, 19, 25, 40, 62])) * .0021; fr = (zz > -.02) * ss(NK + .02, NK + .0, y) ; kasab(i, y, np.where(fr > .5, np.maximum(edge, 0), 9), .042, NV)
        bk = zz < 0; ycb = CH + .02; X = np.where(bk, -x, 9); chart(i, X, y - ycb, .088, .95); i.put(band(np.abs(X) - .004, .0012) * ss(ycb - .10, ycb - .11, y) * bk, GO, 1); sm = band(np.abs(np.abs(X) - .098 + .25 * (y - W) * .5), .0011) * bk * (y < CH - .02); i.put(sm, '#b9a98f'); return i
    c.add(bc, p_coat, (1160, 560, 4))
    # collar, standing at the back
    a = np.radians(np.linspace(46, 314, 33)); t_ = np.linspace(0, 1, 7); A_, T_ = np.meshgrid(a, t_); d_ = np.abs(np.degrees(A_) - 180); hh = .086 * ss(136, 92, d_) * (1 - .12 * ss(60, 0, d_)) + .016; rr = .088 + .014 * ss(60, 120, d_) + .034 * T_**1.3; Y_ = NK - .018 - .046 * ss(74, 130, d_) + hh * T_; col_ = grid(np.stack([np.sin(A_) * rr * 1.06, Y_, np.cos(A_) * rr * 1.08 + Q['neck'][2] - .006], -1), {'chest': 1.}, (0, NK, Q['neck'][2]))
    def p_col(f, q): i = Ink(IV, q); i.grad(f['V'] * .25, IV2); e = np.minimum(f['eu'], f['e1']); kasab(i, f['S'], e, .036, NV); return i
    bk, rm = backing(col_, .005); c.add(col_, p_col, (420, 90)); c.solid(bk, NV, 0, ink=0.); c.solid(rm, GO, 1., ink=.6)
    # ---- sleeves: full on the right, to the elbow on the left
    def slv(side, a1, L1, L2, flare):
        q = shell(b, arms(.055, a1, side), lambda f, p: .0150 + .012 * ss(.12, .30, f['arm']) * ss(.62, .40, f['arm']) + flare * ss(a1 - .22, a1, f['arm']) + .0030 * np.sin(f['arm'] * 60 + 2 * np.arctan2(p.v[:, 2], p.v[:, 1])) * ss(.2, .5, f['arm']), 1, 2, .008, pre=1); return roll_limb(q, L1)
    def p_slv(cuff):
        def pt(f, q):
            i = Ink(IV, q); a = f['arm']; i.grad(ss(.25, .95, a) * .32, IV2); fold(i, FT(f['raw']), .32, .05); i.put(band(a - .20, .010, .0012), NV); i.put(band(np.abs(a - .20) - .0098, .0012, .0008), GO, 1); kasab(i, f['an'] * .052, f['e'] * (a > .4) + 9 * (a <= .4), cuff, NV); return i
        return pt
    c.add(slv(-1, .93, armR, foR, .010), p_slv(.052), (400, 600, 5)); c.add(slv(1, .52, armL, foL, .012), p_slv(.034), (400, 350, 6))
    # ---- gloves and arms of star metal
    gl = shell(b, arms(.90, 1.14), .0036, 0, 0, .004); c.add(gl, lambda f, q: Ink('#1c1a24', q), 'S') if False else None
    fw = {'foL': 1.}; armor(c, foL.plate(-.070, .040, 82, .0260, {'foL': .7, 'arL': .3}, 15, 8, (.012, .002), .008, lambda x: -.056 * (1 - np.abs(x))**1.2, lambda x: .012 * (1 - np.abs(x))), steel(.022), (170, 140)); armor(c, foL.plate(.015, .150, 162, .0185, fw, 23, 8, (.010, .001), .002, None, lambda x: .024 * np.maximum(0, 1 - 2.4 * np.abs(x))), steel(0, vein=1.), (240, 120)); armor(c, foL.plate(.122, .246, 166, .0130, fw, 23, 7, (.010, .009), .0, None, lambda x: .040 * np.maximum(0, 1 - 2.6 * np.abs(x)) - .004), steel(.018), (240, 120))
    # ---- sash, belt, the hanging astrolabe
    rad = Rad([b.body, lg, t, bc]); sa = belt(b, rad, W + .004, .094, .003, .014)
    def p_sash(f, q): i = Ink(CR, q); v = f['V']; u = f['S']; i.dark(ss(.15, .9, np.sin(v * 21 + np.sin(u * 11) * 1.8)), .42); i.grad(ss(.4, .95, np.sin(v * 21 + np.sin(u * 11) * 1.8 + 2.6)) * .4, '#d8566a'); i.put(ss(.085, .058, np.minimum(v, 1 - v)), GO, 1); return i
    c.add(sa, p_sash, (640, 72)); rad2 = Rad([b.body, lg, t, bc, sa]); cl = belt(b, rad2, W - .030, .034, .002, .010, tilt=.010); c.add(cl, lambda f, q: (lambda i: i.put(ss(.20, .12, np.minimum(f['V'], 1 - f['V'])), GO, 1).put(ss(.0074, .0060, np.hypot((f['S'] % .034) - .017, (f['V'] - .5) * .034)), GO, 1).put(ss(.0034, .0022, np.hypot((f['S'] % .034) - .017, (f['V'] - .5) * .034)), TL, 0, .5))(Ink(LE2, q)), (560, 32)); fz = float(rad2(W - .01, 0.)) + .016
    c.solid(plate(poly_star(8, .050, .70, 90), (0, W - .008, fz), 'hips', d=.012), GO, 1.); c.solid(plate(poly_star(8, .034, .56, 112.5), (0, W - .008, fz + .010), 'hips', d=.006), NV2, .4); c.solid(gem((0, W - .008, fz + .014), .0150, 'hips', h=1.), TL, 0, 1.)
    ha = np.radians(-50); hr = float(rad2(W - .06, ha)) + .052; hn = (np.sin(ha), 0, np.cos(ha)); hp_ = np.array([np.sin(ha) * hr, W - .125, np.cos(ha) * hr]); c.solid(tube([tuple(hp_ * [.86, 1, .86] + [0, .090, 0]), tuple(hp_ * [.97, 1, .97] + [0, .066, 0]), tuple(hp_ + [0, .040, 0])], .0026, 'hips', 5, 8), GO, 1.); c.solid(ring(hp_, .036, .0036, 'hips', hn, 28, 6), GO, 1.); c.solid(ring(hp_, .024, .0022, 'hips', (hn[0], .35, hn[2]), 22, 5), GO, 1.); c.solid(plate(poly_star(8, .021, .5, 90), hp_, 'hips', hn, .004), GO, 1.); c.solid(gem(hp_ + np.array(hn) * .006, .007, 'hips', hn, 1.), TL, 0, 1.)
    # ---- the tails of the coat: two long behind, two short in front, lined with crimson
    def tails(wide):
        def pt(f, q):
            i = Ink(IV, q); u, v, S_, L_ = f['U'], f['V'], f['S'], f['L']; i.grad(ss(.0, 1, v) * .30, IV2); d0 = np.minimum(u, 1 - u) * np.ptp(S_); d1 = (1 - v) * np.ptp(L_); e = np.minimum(d0, d1); dr = drape(u, v, 2.1, .8); i.dark(ss(.1, 1., -dr) , .34); i.grad(ss(.4, 1., dr) * .5, '#ffffff'); kasab(i, np.where(d1 < d0, S_, L_), e, wide, NV); bk = f['back'] > .5; j = Ink(CR, q); j.grad(v * .6, CR2); j.dark(ss(.2, 1., dr), .3); j.put(ss(.0060, .0048, e), GO, 1); i.col = np.where(bk[..., None], j.col, i.col); i.m = np.where(bk, j.m, i.m); i.g = np.where(bk, 0, i.g); i.s = np.where(bk, j.s, i.s); return i
        return pt
    for n, a0, a1, y1, tip, sz in (('c0', 24, 88, KN + .10, lambda u: -.20 * u, (270, 380, 9)), ('c1', 90, 176, KN - .24, lambda u: -.16 * (1 - np.abs(u - .55)) , (340, 580, 10)), ('c2', 184, 270, KN - .24, lambda u: -.16 * (1 - np.abs(u - .45)), (340, 580, 11)), ('c3', 272, 336, KN + .10, lambda u: -.20 * (1 - u), (270, 380, 12))): p, ch = panel(b, rad, n, a0, a1, W - .030, y1, (.006, .105), (1.7, .013), 15, 14, 4, tip=tip, wide=.20); c.add(twosided(p), tails(.040), sz, ch=ch)
    def p_tail(f, q): i = Ink(CR, q); u, v, S_, L_ = f['U'], f['V'], f['S'], f['L']; e = np.minimum(u, 1 - u) * np.ptp(S_); d = (1 - v) * np.ptp(L_); i.grad(v * .5, CR2); i.put(ss(.0050, .0038, e), GO, 1); g = ss(.105, .103, d) * ss(.012, .014, d); l_, sf = star8(S_, d, .026, .08); i.put(l_ * g, GO, 1); i.put(band(d - .106, .0020) + band(d - .010, .0030) + band(d - .116, .0010), GO, 1); i.dark(ss(.2, .9, np.sin(u * 14 + v * 3)), .28); return i
    for n, a0, a1, y1 in (('ts', -9, 10, KN + .02), ('tr', -23, -10, KN + .14)): p, ch = panel(b, rad2, n, a0, a1, W - .035, y1, (.018, .040), (1.1, .006), 7, 11, 4, tip=lambda u: -.03 * np.sin(u * np.pi), wide=.26); c.add(twosided(p), p_tail, (120, 240), ch=ch)
    # ---- a half mantle from the left shoulder across the back, the night with its star chart
    DM = Dome(b, (0, CH + .085, -.012), .285); U_, V_ = np.meshgrid(np.linspace(0, 1, 49), np.linspace(0, 1, 11)); A_ = 52 + U_ * (238 - 52); e0 = 60 - 4 * np.sin(U_ * np.pi); e1 = np.interp(A_, [52, 78, 100, 130, 180, 215, 238], [2, -6, -4, -14, -30, -20, 6]); E_ = e0 + (e1 - e0) * V_; gp = .034 + .010 * V_ + .006 * np.exp(-((A_ - 95) / 30)**2); YP = DM.at(np.radians(A_), np.radians(E_), gp); yo = DM.lay(YP)
    def p_yo(f, q):
        i = Ink(NV, q); e = np.minimum(np.minimum(f['eu'], f['e1'] * 1.), f['e0']); i.grad(f['V'] * .5, NV2); kasab(i, np.where(f['eu'] < f['e0'], f['L'], f['S']), np.minimum(f['eu'], f['e0']), .030, IV, '#c98f34'); i.put(band(f['e1'] - .006, .0025), GO, 1); i.dark(ss(.3, .9, nz(P(f), 20, 5)), .22); return i
    c.add(yo, p_yo, (540, 160, 8)); bk, rm = backing(yo, .006); c.solid(bk, NV2, 0, ink=0.); c.solid(rm, GO, 1., ink=.6)
    AY = A_[-1]; ix = np.where((AY > 84) & (AY < 236))[0]; tp = YP[-2, ix] - DM.C; tp = DM.C + tp * (1 - .010 / np.linalg.norm(tp, axis=1, keepdims=True)); tp = tp[np.argsort(tp[:, 0])]; sx = np.linspace(tp[0, 0], tp[-1, 0], 29); tp = np.stack([sx, np.interp(sx, tp[:, 0], tp[:, 1]), np.interp(sx, tp[:, 0], tp[:, 2])], 1); p, ch = cape2(b, 'm', tp, .56, .36, -.40, 4, 6, 24, (4.6, .024), .10, lambda u: -.13 * u - .02 * np.cos(u * 9))
    def p_man(f, q):
        i = Ink(NV2, q); u, v, S_, L_ = f['U'], f['V'], f['S'], f['L']; i.grad(ss(.0, .75, v), NV); i.grad(ss(.55, 1.05, v) * .75, '#1f7f8e'); d0, d1 = f['eu'], f['e1']; e = np.minimum(d0, d1); dr = drape(u, v, 2.3, .6); i.dark(ss(.05, 1., -dr), .42); i.grad(ss(.45, 1., dr) * .28, '#5a78c8'); p_ = P(f); chart(i, p_[..., 0] - .02, (p_[..., 1] - 1.02) * 1.05, .155, 1.); r = np.random.default_rng(6); st = np.zeros(q); w_ = np.maximum(f['eu'] / np.maximum(np.minimum(u, 1 - u), 1e-3), .2)
        for _ in range(110): cx, cy, r_ = r.uniform(.08, .92), r.uniform(.52, .95), r.uniform(.0025, .0095); st = np.maximum(st, ss(.0012, -.0006, star4((u - cx) * w_, (v - cy) * np.ptp(L_), r_, .14)))
        i.put(st * ss(.050, .054, e), '#fff0c8', 0, .6); kasab(i, np.where(d1 < d0, S_, L_), e, .046, IV, '#c98f34'); bk = f['back'] > .5; j = Ink(CR, q); j.grad(v * .7, CR2); j.dark(ss(.1, 1., dr), .34); j.put(ss(.0070, .0058, e), GO, 1); i.col = np.where(bk[..., None], j.col, i.col); i.m = np.where(bk, j.m, i.m); i.g = np.where(bk, 0, i.g); i.s = np.where(bk, j.s, i.s); return i
    c.add(p, p_man, (900, 760, 7), ch=ch, par='chest')
    # ---- left shoulder: a dome of star metal with falling plates and a crescent
    def dome(L, R, t0, t1, ph, w, nu=19, nv=10, tip0=None, tip1=None):
        X, V = np.meshgrid(np.linspace(-1, 1, nu), np.linspace(0, 1, nv)); q = np.radians(ph) * X; a0 = t0 + (tip0(X) if tip0 else 0); e = t1 + (tip1(X) if tip1 else 0); T = np.radians(a0 + (e - a0) * V); return grid(L.A + L.o * .004 + L.d[None, None] * (np.sin(T) * R)[..., None] + (L.o[None, None] * np.cos(q)[..., None] + L.f[None, None] * np.sin(q)[..., None]) * (np.cos(T) * R)[..., None], w, L.A)
    R0_ = float(armL.rad(np.array(.02), np.array(0.))) + .062; ar = lambda k: {'arL': k, 'clL': 1 - k}
    armor(c, dome(armL, R0_, -40, 34, 80, ar(.35), tip0=lambda x: 24 * np.abs(x)**1.6, tip1=lambda x: 12 * (1 - np.abs(x)) - 5), steel(.0), (260, 190), th=.007)
    for k, (t0, t1, g, ph) in enumerate(((.050, .124, .046, 78), (.098, .166, .038, 74), (.140, .212, .031, 70))): armor(c, armL.plate(t0, t1, ph, g, ar(.75 + .12 * k), 17, 6, (.010, .011), .003, lambda x: .018 * np.abs(x)**1.5, lambda x: .032 * (1 - np.abs(x)) - .015), steel(.0, rim=.0064), (210, 92))
    cq = np.radians(34); cn = armL.o * np.cos(cq) + armL.f * np.sin(cq); cn = nrm((cn * .90 - armL.d * .28)[None])[0]; cc = armL.A + armL.o * .004 + cn * (R0_ + .004); an = np.radians(np.linspace(-205, 25, 21)); oo = np.stack([np.cos(an) * .042, np.sin(an) * .042], 1); a2 = np.radians(np.linspace(-190, 10, 21))[::-1]; ii = np.stack([np.cos(a2) * .038, np.sin(a2) * .033 + .0095], 1); c.solid(plate(np.concatenate([oo, ii]), cc, 'clL', cn, .009, (0, 1, 0), .90), GO, 1.); c.solid(plate(poly_star(8, .022, .5, 90), cc + np.array([0, .013, 0]) + cn * .002, 'clL', cn, .006), GO, 1.); c.solid(gem(cc + np.array([0, .013, 0]) + cn * .008, .0100, 'clL', cn, 1.), TL, 0, 1.)
    # right shoulder: a small gold-edged plate with cords
    R1_ = float(armR.rad(np.array(.02), np.array(0.))) + .046; X_ = {'arR': .4, 'clR': .6}
    def p_r(f, q): i = Ink(NV, q); i.m[:] = .25; e = f['e']; kasab(i, f['S'], e, .028, NV2); l_, st = star8(f['S'], f['L'], .032, .07); i.put(l_ * ss(.031, .033, e), GO, 1); return i
    armor(c, dome(armR, R1_, -36, 34, 74, X_, tip0=lambda x: 24 * np.abs(x)**1.6, tip1=lambda x: 18 * (1 - np.abs(x)) - 8), p_r, (240, 170), th=.006); fq = lambda t, q, g: tuple(armR.A + armR.o * .004 + armR.d * t + (armR.o * np.cos(q) + armR.f * np.sin(q)) * (R1_ + g))
    zc = float(np.max(t.v[(np.abs(t.v[:, 0]) < .02) & (np.abs(t.v[:, 1] - CH - .06) < .02), 2])); G0 = np.array([0, CH + .062, zc + .012])
    # ---- the core, set in a gold star at the breast, hung on two chains
    sn_ = (0, .16, 1); c.solid(plate(poly_star(8, .040, .62, 90), G0, 'chest', sn_, .009), GO, 1.); c.solid(plate(poly_star(8, .028, .62, 112.5), G0 + [0, .001, .006], 'chest', sn_, .005), NV2, .5); c.solid(gem(G0 + [0, .001, .011], .0155, 'chest', sn_, 1.25, .75), TL, 0, 1.)
    qa, qb = np.array([-.112, CH + .118, .098]), np.array([.112, CH + .118, .098])
    for sg, q0 in ((-1, qa), (1, qb)):
        n0 = nrm(np.array([[sg * .45, .35, .82]]))[0]; near = t.v[(np.abs(t.v[:, 0] - q0[0]) < .03) & (np.abs(t.v[:, 1] - q0[1]) < .03)]; bcn = bc.v[(np.abs(bc.v[:, 0] - q0[0]) < .02) & (np.abs(bc.v[:, 1] - q0[1]) < .02)]; q0[2] = (float(bcn[:, 2].max()) if len(bcn) else float(near[:, 2].max())) + .008; c.solid(plate(poly_star(8, .024, .66, 90), q0, 'chest', n0, .007), GO, 1.); c.solid(gem(q0 + n0 * .006, .0085, 'chest', n0, 1.), CR if sg < 0 else TL, 0, .1 if sg < 0 else 1.)
        for dy in (.0, .020): c.solid(tube([tuple(q0 + n0 * .003), tuple(q0 * .55 + G0 * .45 + [0, -.020 - dy, .014]), tuple(G0 + [sg * .030, -.004 - dy * .3, .004])], .0024, 'chest', 5, 14), GO, 1.)
    for k in range(2): c.solid(tube([fq(-.040, .9, .004), fq(.004 + .012 * k, 1.12, .012), fq(.050 + .010 * k, .80 - .20 * k, .006)], .0026, 'clR', 6, 10), GO, 1.)
    # ---- clasp of the hair, a drop at the left ear
    h = shihab_hair(s); hw = lambda x: b.warp(np.atleast_2d(np.asarray(x, float)), np.eye(len(BN))[[BI['head']]])[0]; cp = h.chains['lh']; q0, q1 = hw(cp[0]), hw(cp[1]); m_ = q0 * .45 + q1 * .55; c.solid(ring(m_, .0225, .0060, 'head', tuple(nrm((q1 - q0)[None])[0]), 20, 7), GO, 1.); c.solid(gem(m_ + [0, .010, -.024], .0080, 'head', (0, .4, -1), 1.3), TL, 0, 1.)
    ea = hw([s.R[0] * 1.02, s.EY - .040, -.006 + s.C[2]]); c.solid(ring(ea, .0085, .0016, 'head', (1, 0, .2), 16, 5), GO, 1.); c.solid(gem(ea + [.001, -.022, 0], .0062, 'head', (1, 0, .3), 2.2, .7), TL, 0, .9)
    hidden = [lambda f, p: np.where(f['isarm'] > .3, -1, tn(f, p) - .02), lambda f, p: np.where((f['isarm'] > .5) & (p.v[:, 0] < 0), np.minimum(f['arm'] - .10, .86 - f['arm']), np.where((f['isarm'] > .5), np.minimum(f['arm'] - .10, .46 - f['arm']), -1)), lambda f, p: np.where(f['isleg'] > .3, np.minimum(ln_(f, p) - .012, 9), -1), lambda f, p: np.where(f['isleg'] > .3, np.minimum(f['leg'] - .60, .90 - f['leg']), -1)]
    P9 = finish(c, s, h, hidden); return c, P9
if __name__ == '__main__':
    c, P9 = make(); sheet9(c, P9, '/home/claude/new9/p.png', ((0, None, None), (-.65, None, None), (3.14, None, None)), W=560, H=1160)
    head9(c, P9, '/home/claude/new9/p2.png', (0, -.7, .9, 3.14), sp=.86, dy=-.16); cnt = {}
    for q in P9: cnt[len(q.t)] = cnt.get(len(q.t), 0) + 1
    print(sorted((len(q.t) for q in P9), reverse=True)[:24])
