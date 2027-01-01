"""The Celestial Emperor: our own design. Ivory and gold over a lining of night, a rayed halo, an upright third eye."""
import sys; sys.path[:0] = ['/home/claude/new9', '/home/claude/base']
import cast9; from cast9 import *
import heroes3; from heroes3 import *
IV, IV2, NT, NT2, GD, GD2, SUN, ROSE = '#0f454a', '#08262c', '#141a3e', '#26357c', '#e0a838', '#94641e', '#ffc83c', '#7a2f6a'
def stars_(col, n, r, seed): return stars(col, n, r, seed)
def emperor():
    b = vb.Body(leg=1.30, torso=1.16, arm=1.20, sh=1.50, hip=.90, waist=.98, depth=1.06, thick=(1.22, 1.18, 1.08, 1.06), neck=1.18, bust=.1, musc=1.0, hand=1.06, foot=1.02); z = Zones(b); W, NK, CH = z.W, z.NK, z.CH
    fo = dict(skin='#e9c6a4', blush='#c8705a', eye=[('#5a2a04', '#d08a10', '#ffd84a', '#fff8d0')] * 2, pupil='star', eh=.82, ew=1.14, tilt=.12, lw=1.5, browc='#15131f', bw=2.6, lashc='#120e18', smile=-1, eglow=1.)
    c = Char('emperor', b, fo)
    sun = lambda x, y, r, n=16, k=.62: ss(.0014, -.0008, starN(x, y, r, n, k))
    # under robe of night, with stars
    in_ = torso(z, W - .03, .05, 34, .035, .10); c.add(shell(b, in_, .005, 0, 1, .006), brush(NT, (CH, W, '#0a0e26'), [(0, .008, GD, 1)], khatam(NT2, None, .034, 0, .7), (28, .22, 2)), 'A')
    ln = legs(z, .82); c.add(shell(b, ln, lambda f, p: .008 + .010 * ss(.1, .3, f['leg']) * ss(.7, .5, f['leg']), 0, 2, .006), brush('#10142e', None, [], khatam('#22307a', None, .05, 0, .5), (26, .26, 3)), 'A')
    bt = boots(b, .62, .014); c.add(bt, brush('#0b2a30', (.6, .1, IV2), [(0, .016, GD, 1), (.022, .028, GD2, 1)], lambda i, f, e: (i.put(ss(b.Q['ftL'][2] + .10, b.Q['ftL'][2] + .12, f['pos'][..., 2]) * ss(.078, .062, f['pos'][..., 1]), GD, 1), i.put(ss(.020, .015, f['pos'][..., 1]), GD2, 1), i.put(band(f['leg'] - .80, .010, .002) + band(f['leg'] - .835, .004, .0015), GD, 1)), (30, .2, 3)), 'A')
    for s in (-1, 1):
        S_ = 'L' if s > 0 else 'R'; K = b.Q['sh' + S_]
        c.solid(plate(poly_star(8, .066, .72), (K[0], K[1] + .004, K[2] + .074), 'sh' + S_, (s * .12, .1, 1), .014), GD, 1.); c.solid(gem((K[0], K[1] + .004, K[2] + .092), .020, 'sh' + S_, (s * .1, .1, 1), 1.2), SUN, 0, 1.)
        # wide sleeves close to the arm, cuffs of gold with a line of light
        c.add(shell(b, arms(.12, .70, s), lambda f, p: .010 + .012 * ss(.35, .66, f['arm']), 0, 2, .008), brush(IV, None, [(0, .010, GD, 1)], khatam('#1f7a78', None, .036, 0, .6), (40, .24, 2)), 'A')
        c.add(shell(b, arms(.62, .975, s), lambda f, p: .020 + .020 * ss(.76, .62, f['arm']) - .004 * ss(.9, .97, f['arm']), 0, 2, .010), brush(GD, None, [(0, .010, GD2, 1), (.016, .019, SUN, .2)], lambda i, f, e: (i.put(band(np.sin(f['arm'] * 80 + 3 * np.sin(f['pos'][..., 1] * 60)), .10, .06) * ss(.02, .03, e) * .8, GD2, 1), i.put(band(f['arm'] - .80, .006, .002), SUN, 0, 1.)), None, None, 1.), (240, 200))
        # shoulders: three folded wings of gold, feather over feather, light at the root
        A = b.Q['ar' + S_]; bn = 'cl' + S_
        for k in range(3):
            m = 5 - k
            for i in range(m):
                t = i / max(1, m - 1); an = np.radians(18 + 74 * t); L = .205 - .034 * k - .055 * abs(t - .45); q0 = np.array([A[0] + s * (.018 + .022 * k), A[1] + .062 + .010 * k, A[2] - .070 + .135 * t]); o = nrm(np.array([s * np.sin(an) * 1.0, .62 - .75 * t + .14 * k, (t - .5) * .95])); up = nrm(np.array([0, 1., .15]) - o * o[1]); nr = nrm(np.cross(o, np.cross(up, o)) + [s * .10, .1, 0])
                c.solid(plate([(-.013, 0), (-.026, L * .42), (-.015, L * .80), (0, L), (.015, L * .80), (.026, L * .42), (.013, 0)], q0, bn, nr, .009, o), [GD, '#fff0c8', '#c8902c'][k], [1., .25, 1.][k])
        c.solid(gem((A[0] + s * .030, A[1] + .066, A[2] + .096), .024, bn, (s * .3, .45, 1), 1.2), SUN, 0, 1.); c.solid(ring((A[0] + s * .030, A[1] + .066, A[2] + .092), .032, .0055, bn, (s * .3, .45, 1), 20, 6), GD, 1.)
    # ivory breast, a rising sun with an open eye in it
    tp = shell(b, torso(z, W + .005, .03, 36, -.045, .0), lambda f, p: .018, 0, 3, .010)
    def chest(i, f, e):
        x, y = f['pos'][..., 0], f['pos'][..., 1] - CH - .012; fr = f['pos'][..., 2] > 0; r = np.hypot(x, y); a = np.arctan2(y, x)
        i.put((np.abs(np.sin(a * 12)) > .72) * ss(.060, .066, r) * ss(.150, .138, r + .012 * np.sin(a * 12)**2) * fr, GD, 1); i.put(band(r - .058, .0035, .001) * fr, GD, 1); i.put(ss(.056, .054, r) * fr, NT); lens = np.abs(y) - .026 * np.clip(1 - (x / .046)**2, 0, 1); i.put(ss(.0010, -.0010, lens) * (np.abs(x) < .046) * fr, '#fff3c4', 0, .6); i.put(band(lens, .0022, .001) * (np.abs(x) < .049) * fr, GD, 1); i.put(ss(.0175, .0160, r) * fr, SUN, 0, 1.); i.put(ss(.0010, -.0008, np.abs(x) / .0048 + np.abs(y) / .0165 - 1) * fr, '#3a1604')
    c.add(tp, brush(IV, (CH + .1, W, '#093036'), [(0, .012, GD, 1), (.017, .020, GD2, 1)], chest, (24, .2, 4)), 'A2')
    rad = Rad([b.body, ln and tp]); bl = belt(b, rad, W - .016, .078, .004, .016); c.add(bl, brush(NT, None, [], lambda i, f, e: (i.put(ss(.15, .09, np.minimum(f['V'], 1 - f['V'])), GD, 1), i.put(ss(.0, -.10, starN(((f['S'] / .064) % 1 - .5), f['V'] - .5, .30, 8, .5)), GD, 1)), None), (420, 60)); zf = float(rad(W - .02, 0)); c.solid(plate(poly_star(16, .072, .70), (0, W - .016, zf + .014), 'hips', d=.016), GD, 1.); c.solid(gem((0, W - .016, zf + .032), .030, 'hips', h=.9), SUN, 0, 1.)
    # long ivory robe, night inside, borders of gold and a band of stars
    def hemstars(i, f, e):
        i.put(ss(.030, .034, e) * ss(.066, .062, e), NT); q = (f['S'] if 'S' in f else f['U'] * .3); i.put(ss(.0, -.08, starN((q / .034) % 1 - .5, (e - .048) / .034, .36, 8, .45)) * band(e - .048, .013, .002), SUN, .3, .35); i.put(band(e - .069, .0022, .001), GD, 1)
    rob = lined(brush(IV, (W, .20, '#07242a'), [(0, .014, GD, 1), (.020, .024, GD2, 1)], both(khatam('#1d7472', None, .070, 0, .55, lambda f, e: ss(.074, .080, e)), hemstars), None), '#a87a28')
    for n, a0, a1, y1 in (('r0', 24, 98, .15), ('r1', 94, 182, .07), ('r2', 178, 266, .07), ('r3', 262, 336, .15)): p, ch = panel(b, rad, n, a0, a1, W - .03, y1, (.010, .17), (2.0, .015), 12, 11, 4, tip=lambda u: -.06 * np.sin(u * np.pi), wide=.13); c.add(twosided(p), rob, (340, 260), ch=ch)
    ap = lined(brush(NT, (W, .4, '#0a0e28'), [(0, .012, GD, 1), (.017, .020, GD, .9)], both(stars('#ffe9a8', 34, 6, .8), lambda i, f, e: None), None), '#0a0e28')
    p, ch = panel(b, rad, 'f0', -19, 19, W - .06, z.KN - .26, (.016, .055), (1., .006), 7, 10, 3, tip=lambda u: -.11 * np.sin(u * np.pi), wide=.03); c.add(twosided(p), ap, (240, 260), ch=ch)
    # the mantle: a night sky, its edge a dawn of gold
    p, ch = cape(b, 'k', NK - .010, .030, .205, .60, b.Q['chest'][2] - .150, -.62, 4, 6, 19, 17, (4.2, .024), .07); c.add(p, lined(brush('#0e1334', (NK, .22, '#3a4cb8'), [(0, .018, GD, 1), (.024, .028, SUN, .2)], stars('#fff0b8', 90, 5, .8), None), '#1b2358'), (400, 270), ch=ch, par='chest')
    cl = shell(b, lambda f, p: np.minimum.reduce([p.v[:, 1] - (NK - .020), NK + .058 - .030 * ss(70, 20, az(p.v)) - p.v[:, 1], (az(p.v) - 26) * .002]), .016, 0, 1, .008); c.add(cl, brush(IV, None, [(0, .008, GD, 1)], None, None), (300, 150))
    for s in (-1, 1): c.solid(plate(poly_star(8, .032, .70), (s * .080, NK - .070, b.Q['chest'][2] + .142), 'chest', (s * .3, .25, 1), .010), GD, 1.); c.solid(gem((s * .080, NK - .070, b.Q['chest'][2] + .155), .013, 'chest', (s * .3, .25, 1), 1.2), SUN, 0, 1.)
    S = b.M['head'][0, 0]; hp = lambda q: (np.asarray(q) - vb.J0['head']) * S + b.Q['head']
    # a thin circlet with rays, open to the hair
    c.solid(tube([hp(on_(a, 34 - abs(a) * .12, .036)) for a in range(-120, 121, 15)], .0060, 'head', 6, 34), GD, 1.)
    for a in range(-60, 61, 15):
        L = .078 - .034 * abs(a) / 60 - (.016 if a % 30 else 0); q0 = on_(a, 35 - abs(a) * .12, .037); d = nrm(q0 - np.array([0, 1.52, -.05])); e_ = nrm(d * .45 + [0, 1., 0]); c.solid(plate([(-.007, 0), (-.009, L * .30), (0, L), (.009, L * .30), (.007, 0)], hp(q0), 'head', nrm(d - e_ * (d @ e_)), .005, e_), GD, 1.)
    # the halo: a ring behind the head and twenty four rays
    H0 = hp(np.array([0, 1.600, -.165])); R0_ = .235
    for i in range(6):  # broken in six pieces that never meet
        a0, a1 = 60 * i + 6, 60 * i + 54; P = [H0 + np.array([np.sin(np.radians(t)), np.cos(np.radians(t)), -.06 * np.cos(np.radians(t))]) * (R0_ + .010 * np.sin((t - a0) / (a1 - a0) * np.pi)) for t in np.linspace(a0, a1, 7)]
        np.cos(np.radians(60 * i + 30)) > -.95 and c.solid(tube(P, .0125, 'head', 6, 16, .35), GD, 1.); P2 = [H0 + (p - H0) * .86 + [0, 0, .006] for p in P[1:-1]]; c.solid(tube(P2, .0050, 'head', 5, 12, .3), SUN, 0, 1.)
    for i in range(24):
        an = 2 * np.pi * i / 24; o = np.array([np.sin(an), np.cos(an), -.06 * np.cos(an)]); L = .150 if i % 4 == 0 else .034; w = .0150 if i % 4 == 0 else .0060
        if o[1] < -.60: continue
        c.solid(plate([(-w * .5, 0), (-w, L * .32), (0, L), (w, L * .32), (w * .5, 0)], H0 + o * (R0_ + .006), 'head', (0, .06, 1), .006, o), GD if i % 2 == 0 else '#fff0c0', 1. if i % 2 == 0 else .2)
    for i in range(6): an = 2 * np.pi * i / 6; o = np.array([np.sin(an), np.cos(an), 0]); (o[1] > -.6) and c.solid(gem(H0 + o * R0_ + [0, 0, .010], .015, 'head', (0, 0, 1), 1.1), SUN, 0, 1.)
    return c, None, None, [lambda f, p: ln(f, p) - .014, lambda f, p: f['leg'] - .66, lambda f, p: np.where(f['isarm'] > .02, (f['arm'] - .16) * (f['arm'] < .95) - (f['arm'] >= .95), np.minimum(p.v[:, 1] - W - .03, NK - .09 - p.v[:, 1]))]
def third(im, gl, q):  # the eye of heaven stands upright on the brow
    X, Y = q['X'], q['Y'] - q['EY']; S = q['EX'] / .0385; y = (Y - .050 * S) / S; x = X / S; fr = q['Z'] > 0; hw = .0080 * np.clip(1 - (y / .0210)**2, 0, 1); d = np.abs(x) - hw; on = np.abs(y) < .0210
    rays = sum(ss(.0011, .0003, np.abs(np.abs(x) - (.0125 + .0045 * k) - .10 * np.abs(y))) * ss(.017 - .005 * k, .014 - .005 * k, np.abs(y)) for k in range(2)); im = mixc(im, hexc('#c8871c'), np.clip(rays, 0, 1) * fr * .95)
    im = mixc(im, hexc('#a8661a'), ss(.0030, .0022, d) * (np.abs(y) < .0245) * fr); im = mixc(im, hexc('#fff6cf'), ss(.0004, -.0004, d) * on * fr); r = np.hypot(x, y); im = mixc(im, hexc('#ffb81c'), ss(.0078, .0068, r) * ss(.0004, -.0004, d) * fr); im = mixc(im, hexc('#4a1a02'), ss(1.1, .9, np.abs(x) / .0016 + np.abs(y) / .0072) * fr); g = ss(.0006, -.0006, d) * on * fr
    return im, (np.maximum(gl, g) if gl is not None else gl)
def royal(s):  # drawn back from the brow, long behind, two locks before the shoulders, a short pointed beard
    h = H_long(s, 37, length=1.12, spread=.96, bangs=None, puff=.05); r = h.r
    for a in range(-84, 85, 7):
        w = .026 if abs(a) < 60 else .022; e0 = 47 - abs(a) * .30 - (4 if abs(a) < 6 else 0); d = 1 if a >= 0 else -1
        h.lock([h.on(a, e0, .000), h.on(a * 1.04 + d * 2, e0 + 11, .020), h.on(a * 1.10 + d * 5, 72 - abs(a) * .16, .026), h.on(180 - (180 - abs(a)) * .55 if a > 0 else -180 + (180 - abs(a)) * .55, 62, .020), h.on(d * 168, 34, .014)], w * r.uniform(.95, 1.1), root=.62, peak=.40, tip=.4, n=16, th=.34, pw=1.0, col=int(r.integers(0, 2)))
    for d in (-1, 1):
        for a, y, ww in ((70, .16, .018), (78, .24, .020), (63, .05, .013)): h.lock([h.on(d * a * .86, 52, .018), h.on(d * a * .97, 28, .026), h.on(d * a, 4, .022), h.on(d * a * 1.02, -24, .018), h.on(d * a * .98, -26, .020) + [0, -.05 - y * .5, .012], h.on(d * a * .96, -26, .020) + [0, -.06 - y, .022]], ww, .30, 18, peak=.40, root=.45, col=int(r.integers(0, 2)))
    return h
PEOPLE['emperor'] = dict(base='C', fn=lambda: (globals().update(Char=C9, brush=brush9), emperor())[1], hc=('#17131f', '#e8a83a', '#d8c090'), face=dict(skin='#dcb48e', eh=.76, tilt=.19, lw=2.1, bw=3.4, btilt=.14, jaw=.008, jw=.10, browc='#15131f', eglow=.9, mark=both_(scalp('#1b1622', .066), third)), hair=royal)
if __name__ == '__main__':
    import traceback
    n = 'emperor'
    try:
        c, P9 = make(n); a, m, l = PEOPLE[n]['hc']; d = '#%02x%02x%02x' % tuple(int(v * .5) for v in hexc(a)[::-1]); hc = (d, a, l, m); sheet9(c, P9, '/tmp/e_a.png', ((0, None, None), (-.7, None, None), (3.14, None, None)), W=430, H=900, hc=hc); head9(c, P9, '/tmp/e_b.png', (0, -.75), sp=.80, dy=.0, hc=hc); A, B = cv2.imread('/tmp/e_a.png'), cv2.imread('/tmp/e_b.png'); w = B.shape[1] // 2; B = cv2.vconcat([B[:, :w], B[:, w:]]); B = cv2.resize(B, (int(B.shape[1] * 900 / B.shape[0]), 900), interpolation=cv2.INTER_AREA); cv2.imwrite('/tmp/emperor.png', cv2.hconcat([A, B]))
    except Exception: traceback.print_exc()
