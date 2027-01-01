"""Zohan, after the player's own picture: a wild black mane with a long fall behind, burning red eyes, a black robe with crimson lapels and gold scrolls, a torn mantle lined with blood red, jade at the belt, a sword at the hip."""
import sys; sys.path[:0] = ['/home/claude/new9', '/home/claude/base']
import cast9; from cast9 import *
from cast9 import B_BACK
import heroes3; from heroes3 import *
import hair2
BLK, BLK2, INK, CR, CR2, GD, GD2, LE, LE2, IR, IR2, WH = '#1d1920', '#0f0c12', '#2a242c', '#a01a22', '#5a0d14', '#c79a54', '#7a5a2c', '#3c2a24', '#231814', '#8f8a90', '#4c484e', '#e9e2dc'
JADE, VIO = '#3fae86', '#8a3cff'
def curls(cs, col=GD, w=.0016, m=.8):  # scrolls of cloud and flame, each a spiral with a tail: (u, v, size, turn, way)
    def g(i, f, e):
        u, v = (f['S'] - f['S'].mean() if 'S' in f else f['pos'][..., 0]), (f['L'] if 'L' in f else f['pos'][..., 1])
        for cu, cv, s, a0, d in cs:
            x, y = (u - cu) * d, v - cv; r = np.hypot(x, y) / s; th = np.arctan2(y, x) + a0; k = (r * 1.7 - th / (2 * np.pi)) % 1; k = np.minimum(k, 1 - k) * s / 1.7; i.put(ss(w * 1.5, w * .6, k) * ss(1.0, .92, r) * ss(.10, .16, r), col, m)
            i.put(ss(w * 1.4, w * .5, np.abs(y - s * .5 * np.sin((x / s + 1) * 1.9) - s * .25)) * ss(-2.6 * s, -2.3 * s, x) * ss(-.7 * s, -.9 * s, x), col, m)
    return g
def flames(y0, h, n, col=GD, col2=None, w=.0014):  # tongues of flame climbing from a hem
    def g(i, f, e):
        u = f['U']; d = (1 - f['V']) * np.ptp(f['L']); t = np.clip((d - y0) / h, 0, 1); x = u * n + .28 * np.sin(t * 5.2 + np.floor(u * n) * 2.1) * t; q = np.abs((x % 1) - .5); lim = .46 * (1 - t)**.8 * (1 + .25 * np.sin(t * 9)); k = np.abs(q - lim) * np.ptp(f['S']) / n; on = (d > y0) * (d < y0 + h)
        if col2: i.put(ss(.0, -.02, q - lim) * on * .55, col2)
        i.put(ss(w * 1.5, w * .5, k) * on, col, .8); i.put(ss(w * 1.3, w * .4, np.abs(q - lim * .5) * np.ptp(f['S']) / n) * on * (t < .62), col, .8)
    return g
def ragged(p, y0, y1, amp, n, seed, xw):  # tears the lower edge of a hanging sheet into long points
    r = np.random.default_rng(seed); v = p.v.astype(np.float64); t = np.clip((v[:, 1] - y0) / (y1 - y0), 0, 1); u = np.clip(v[:, 0] / xw * .5 + .5, 0, 1) * n; ph = r.uniform(0, 1, n + 2); hh = r.uniform(.45, 1., n + 2); k = np.floor(u).astype(int); fr = u - k; saw = np.abs(fr - (.3 + .4 * ph[np.clip(k, 0, n + 1)])) * 2 * hh[np.clip(k, 0, n + 1)]
    v[:, 1] += amp * saw * ss(.45, 1., t) ** 1.4 * np.sign(y0 - y1); p.v = v.astype(p.v.dtype); return p
def zohan():
    b = vb.Body(leg=1.24, torso=1.05, arm=1.10, sh=1.30, hip=.92, waist=.90, depth=1.02, thick=(1.10, 1.08, 1.04, 1.04), neck=1.06, bust=.1, musc=.9, hand=1.05, foot=1.03); z = Zones(b); W, NK, CH, KN = z.W, z.NK, z.CH, z.KN; Q = b.Q
    c = Char('zohan', b, dict(skin='#f2cfb8', blush='#b06a60', eye=[('#3a0206', '#e0121c', '#ff5a48', '#ffd8c8')], pupil='slit', browc='#17131a', lashc='#120e14', smile=1, eglow=1.))
    # white at the throat, then the black robe crossed under crimson lapels
    c.add(shell(b, torso(z, W - .03, .075, 34, .012, .08), .005, 0, 1, .005), brush(WH, (CH, W, '#c8beb8'), [(0, .0045, '#ffffff')], None, (30, .16, 2)), 'A')
    ln = legs(z, .90); c.add(shell(b, ln, lambda f, p: .008 + .036 * ss(.10, .46, f['leg']) * ss(.66, .54, f['leg']), 0, 3, .006), brush(INK, (z.TH, KN, BLK2), [], lambda i, f, e: i.dark(ss(.3, .95, np.sin(f['an'] * 7 + 2.4 * np.sin(f['leg'] * 24)) if 'an' in f else np.sin(f['pos'][..., 0] * 90 + f['leg'] * 40)) * ss(.2, .5, f['leg']), .30), (20, .34, 4)), 'A')
    def cords(i, f, e):
        l = f['leg']; a = f['pos'][..., 0] * 60
        for q in (.665, .74, .90): i.put(band(l - q - .010 * np.sin(a), .0055, .0014), CR); i.put(band(l - q + .010 * np.sin(a) - .004, .0045, .0014), CR2)
        i.put(ss(.024, .019, f['pos'][..., 1]), BLK2); i.put(band(np.abs(f['pos'][..., 0]) % .5 - 9, .1), GD)
    c.add(boots(b, .58, .016), brush('#2a2224', (.6, .08, '#120e10'), [(0, .010, IR, .9), (.014, .0165, GD2, .8)], cords, (30, .2, 3)), 'A')
    for s in (-1, 1):  # a pointed iron guard at the top of each boot
        S_ = 'L' if s > 0 else 'R'; k_ = b.Q['sh' + S_] * .84 + b.Q['ft' + S_] * .16; c.solid(plate([(-.036, .030), (-.020, .040), (0, .064), (.020, .040), (.036, .030), (.026, -.022), (0, -.050), (-.026, -.022)], k_ + np.array([0, .0, .064]), 'sh' + S_, (0, .10, 1), .016), IR2, .9); c.solid(plate([(-.014, .010), (0, .032), (.014, .010), (0, -.026)], k_ + np.array([0, .0, .078]), 'sh' + S_, (0, .10, 1), .008), IR, .9)
    for s in (-1, 1):
        c.add(shell(b, arms(.04, .73, s), lambda f, p: .011 + .018 * ss(.12, .42, f['arm']) * ss(.72, .52, f['arm']) + .0035 * np.sin(f['arm'] * 46 + 2 * p.v[:, 1] * 40) * ss(.2, .5, f['arm']), 0, 3, .008), brush(BLK, None, [(0, .008, CR), (.011, .0135, GD, .8)], lambda i, f, e: i.dark(ss(.35, .95, np.sin(f['arm'] * 46 + 2.2 * np.sin(f['pos'][..., 1] * 60))) * ss(.18, .4, f['arm']), .26), (22, .30, 4)), 'A')
        def guard(i, f, e):
            a = f['arm']; x = f['pos'][..., 1] * 46
            for q in (.735, .80, .865, .93): i.put(band(a - q - .008 * np.sin(x), .0052, .0016), CR); i.put(band(a - q + .008 * np.sin(x), .0040, .0014), CR2)
            i.dark(ss(.5, .95, np.sin(a * 120)) , .14)
        c.add(shell(b, arms(.68, .965, s), lambda f, p: .013 + .006 * ss(.74, .69, f['arm']), 0, 2, .008), brush(LE, None, [(0, .006, IR, .9), (.010, .0118, GD2, .8)], guard, (30, .2, 2)), 'A')
    op = lambda y: 1 + 17 * ss(W + .09, NK, y); co = shell(b, torso(z, W - .02, .02, 50, -.002, .07, opened=op), .016, 0, 3, .009)
    def breast(i, f, e):
        x, y = f['pos'][..., 0], f['pos'][..., 1]; fr = f['pos'][..., 2] > 0; k = ss(.050, .054, e)
        for sg in (-1, 1):
            for cx, cy, s, a0, d in ((.108, CH - .018, .034, .4, 1), (.076, CH - .078, .024, 2.2, -1), (.120, CH + .052, .022, 1.2, 1)):
                X, Y = (x * sg - cx) * d, y - cy; r = np.hypot(X, Y) / s; th = np.arctan2(Y, X) + a0; q = (r * 1.7 - th / (2 * np.pi)) % 1; q = np.minimum(q, 1 - q) * s / 1.7; i.put(ss(.0021, .0009, q) * ss(1., .92, r) * ss(.10, .16, r) * fr * k, GD, .85)
        bk = ~fr; r = np.hypot(x, y - CH) / .085; th = np.arctan2(y - CH, x); q = (r * 2.2 - th / (2 * np.pi) * 2) % 1; q = np.minimum(q, 1 - q) * .085 / 2.2; i.put(ss(.0024, .0010, q) * ss(1., .94, r) * ss(.08, .14, r) * bk, GD, .8)
    def lapel(i, f, e): d = e - .021; q = ((f['pos'][..., 1] / .030) % 1) - .5; i.put(ss(.0020, .0008, np.abs(np.hypot(d, q * .030) - .0085)) * (e < .038), GD, .85); i.put(ss(.0020, .0008, np.abs(np.hypot(d, (np.abs(q) - .5) * .030) - .0040)) * (e < .038), GD, .85)
    c.add(co, brush(BLK, (NK, W, BLK2), [(0, .040, CR), (0, .0030, GD, .85), (.0375, .0410, GD, .85)], both(breast, lapel), (24, .24, 4)), 'A2')
    # ---- the wide belt, its iron plate, two thin straps across it, jade and a red tassel
    rad = Rad([b.body, co]); bl = belt(b, rad, W - .004, .098, .004, .016)
    def bp(i, f, e): i.put(ss(.13, .09, np.minimum(f['V'], 1 - f['V'])), IR2, .85); i.put(band(np.minimum(f['V'], 1 - f['V']) - .17, .012, .006), GD2, .8); i.put(ss(.0020, .0008, np.abs(np.abs(((f['S'] / .046) % 1) - .5) * .046 + np.abs(f['V'] - .5) * .098 - .021)) * 1., GD, .8); i.dark(ss(.4, .9, nz(f['pos'], 60, 3)), .2)
    c.add(bl, brush(LE, None, [], bp, None), (560, 80)); zf = float(rad(W - .004, 0))
    c.solid(plate([(-.058, 0), (-.034, .040), (.034, .040), (.058, 0), (.034, -.040), (-.034, -.040)], (0, W - .004, zf + .016), 'hips', (0, 0, 1), .014), IR, .9); c.solid(plate([(-.030, 0), (0, .030), (.030, 0), (0, -.030)], (0, W - .004, zf + .028), 'hips', (0, 0, 1), .010), IR2, .9); c.solid(gem((0, W - .004, zf + .037), .012, 'hips', h=.9), CR, .1, .8)
    r2 = Rad([b.body, co, bl])
    for tl, yy in ((.052, W - .058), (-.040, W - .066)): s2 = belt(b, r2, yy, .022, .004, .010, tilt=tl); c.add(s2, brush(LE2, None, [], lambda i, f, e: i.put(ss(.16, .10, np.minimum(f['V'], 1 - f['V'])), GD2, .7), None), (420, 26))
    # ---- skirts of the coat: open in front, gold on the hem, blood red within
    def hemg(i, f, e): i.dark(ss(.35, .95, np.sin(f['U'] * 13 + 2 * f['V'])) * ss(.05, .5, f['V']), .26); flames(.034, .150, 5)(i, f, e); S0 = np.ptp(f['S']); L0 = np.ptp(f['L']); x = np.minimum(f['U'], 1 - f['U']) * S0; i.put(ss(.0020, .0008, np.abs(x - .030 - .006 * np.sin(f['V'] * L0 * 60))) * ss(.12, .2, f['V']), GD, .8)
    rob = lined(brush(BLK, (W, .26, BLK2), [(0, .0105, GD, .85), (.0145, .0170, GD2, .8)], hemg, None), CR)
    for q, a0, a1, y1 in (('r0', 27, 98, .27), ('r1', 94, 182, .20), ('r2', 178, 266, .20), ('r3', 262, 333, .27)): p, ch = panel(b, rad, q, a0, a1, W - .03, y1, (.012, .185), (2.2, .020), 14, 12, 4, tip=lambda u: -.09 * np.sin(u * np.pi), wide=.13); c.add(twosided(p), rob, (360, 300), ch=ch)
    def fr_(i, f, e): i.dark(ss(.35, .95, np.sin(f['U'] * 9)) * .8, .18); S0 = np.ptp(f['S']); L0 = np.ptp(f['L']); u, v = (f['U'] - .5) * S0, f['L'] - f['L'].min(); d = (1 - f['V']) * L0; x = u + .020 * np.sin(d * 17) * ss(.0, .1, d); lim = .052 * (1 - np.clip((d - .045) / .30, 0, 1))**.7; on = (d > .045) * (d < .345); [i.put(ss(.0024, .0010, np.abs(np.abs(x) - lim * k_)) * on, GD, .85) for k_ in (1., .62, .28)]
    fpt = lined(brush(BLK, (W, .3, '#241318'), [(0, .0130, CR), (.0145, .0168, GD, .85)], fr_, None), CR2); p, ch = panel(b, rad, 'f0', -17, 17, W - .05, KN - .03, (.024, .074), (1., .006), 11, 11, 3, tip=lambda u: -.095 * np.sin(u * np.pi), wide=.05); c.add(twosided(p), fpt, (220, 300), ch=ch)
    # ---- the mantle: a dark shawl over both shoulders, thick folds at the throat, and a torn cloak
    def wool(i, f, e): i.dark(ss(.15, .9, nz(f['pos'] * [1, .6, 1], 42, 4)), .22); i.put(ss(.55, .95, nz(f['pos'], 19, 8)) * .35, '#4a3f48')
    y0 = NK - .115; tp = torso(z, y0, .0, 60, .026, 9); g_ = shell(b, lambda f, p: np.minimum(np.where(f['isarm'] > .3, 9, tp(f, p) - .020 * np.abs(((az(p.v) / 26) % 1) - .5) * 2), np.where(f['isarm'] > .03, (.215 - f['arm'] - .030 * np.abs(((p.v[:, 2] * 22) % 1) - .5)) * .5, 9)), lambda f, p: .026 + .034 * ss(NK - .01, y0 - .02, p.v[:, 1]) + .006 * np.sin(az(p.v) * .16), 0, 5, .012); c.add(g_, brush('#2c262e', (NK, y0 - .1, '#19151b'), [], wool, (16, .30, 5)), 'A2')
    for k, (R0, R1, y, rr, cl_) in enumerate(((.112, .104, -.010, .026, '#2c262e'), (.100, .094, .022, .025, '#383038'), (.090, .086, .050, .021, '#2c262e'))): t_ = np.linspace(-np.pi, np.pi, 25); c.solid(tube([(np.sin(t) * R0, NK + y - (.030 - .008 * k) * max(0, np.cos(t)) + .006 * np.sin(3 * t + k * 1.7), np.cos(t) * R1 + .006) for t in t_], rr, 'chest' if k == 0 else 'neck', 9, 56), cl_)
    def rag(i, f, e): v = f['V']; wool(i, f, e); i.dark(ss(.35, .95, np.sin(f['U'] * 21 + v * 3)), .28); i.grad(ss(.55, 1., v) * .7, BLK2)
    clk = lined(brush('#241e26', (NK, .30, BLK), [], rag, None), CR); p, ch = cape(b, 'k', NK - .008, .16, .185, .54, Q['chest'][2] - .135, -.56, 4, 6, 41, 21, (4.6, .024), .06); p = ragged(p, NK - .008, .16, .34, 9, 5, .54); c.add(p, clk, (460, 380), ch=ch, par='chest')
    # one long rag of the scarf thrown behind each shoulder
    for a, n, wd, ln_, z1 in ((-.105, 'va', .038, .70, -.46), (.110, 'vb', .032, .86, -.40)):
        g, ch = cape(b, n, NK + .010, ln_, wd, wd * 1.5, Q['chest'][2] - .150, z1, 1, 6, 9, 14, (1.3, .016), .03); g = ragged(g, NK + .010, ln_, .10, 2, 3 + int(a > 0), wd * 1.5); g.v = g.v + np.array([a, 0, 0], g.v.dtype); ch = {k: v + [a, 0, 0] for k, v in ch.items()}; c.add(g, lined(brush('#2c262e', (NK, ln_, BLK2), [], rag, None), '#19151b'), (100, 280), ch=ch, par='chest')
    # ---- the sword at the left hip: hilt forward, scabbard behind
    ax = nrm(np.array([.20, -.40, -.90])); h0 = np.array([float(rad(W - .04, np.radians(80))) + .055, W - .035, .075]); at = lambda t, up=0.: tuple(h0 + ax * t + np.array([0, up, 0])); nr = nrm(np.cross(ax, [0, 1, 0])); nr = nr if nr[0] > 0 else -nr; bn = 'hips'
    c.solid(tube([at(.030), at(.30, -.004), at(.62, .004), at(.80, .020)], .0165, bn, 8, 26), '#17131a', .25); [c.solid(tube([at(t, u), at(t + d, u)], .0205, bn, 8, 3), col, .9) for t, d, u, col in ((.030, .030, 0, IR), (.17, .016, -.002, GD), (.33, .016, -.003, GD))]; c.solid(tube([at(.755, .015), at(.835, .024)], .0195, bn, 8, 5, taper=.55), IR, .9)
    c.solid(plate([(-.016, -.046), (0, -.058), (.016, -.046), (.024, 0), (.016, .046), (0, .058), (-.016, .046), (-.024, 0)], at(.012), bn, tuple(-ax), .014, (0, 1, 0)), IR2, .9); c.solid(tube([at(.004), at(-.205)], .0125, bn, 8, 14), CR2, .1); [c.solid(ring(at(-.018 - .021 * k), .0130, .0030, bn, tuple(ax), 12, 5), '#17131a') for k in range(9)]; c.solid(tube([at(-.200), at(-.240)], .0185, bn, 8, 5), IR, .9); c.solid(gem(at(-.244), .011, bn, tuple(-ax), 1.), CR, .2, .6)
    tq = h0 - ax * .236; c.solid(tube([tq, tq + [.004, -.040, .012], tq + [.006, -.085, .006]], .0030, bn, 5, 10), CR); c.solid(tube([tq + [.006, -.085, .006], tq + [.007, -.105, .006]], .0085, bn, 7, 4), GD, .8); [c.solid(tube([tq + [.007, -.103, .006], tq + [.007 + .012 * np.cos(q), -.160, .006 + .012 * np.sin(q)]], .0040, bn, 5, 5, taper=.6), CR) for q in np.arange(0, 6.2, 1.05)]
    # jade and tassels on the other side
    for k, (a, yy, R_) in enumerate(((-38, W - .100, .021), (-56, W - .112, .018))):
        o_ = float(rad(W - .10, np.radians(a))) + .060; n_ = np.array([np.sin(np.radians(a)), 0, np.cos(np.radians(a))]); p0 = n_ * o_ + [0, yy, 0]; c.solid(tube([n_ * (o_ - .028) + [0, W - .055, 0], p0 + [0, R_, 0]], .0026, bn, 5, 6), CR); c.solid(ring(p0, R_, .0066, bn, tuple(n_), 22, 7), JADE, .15, .12); c.solid(gem(p0 - [0, R_ + .014, 0], .0070, bn, tuple(n_), 1.), JADE, .1, .2)
        if k == 0: q0 = p0 - np.array([0, R_ + .024, 0]); c.solid(tube([q0, q0 - [0, .020, 0]], .0080, bn, 7, 4), GD, .8); [c.solid(tube([q0 - [0, .018, 0], q0 + [.012 * np.cos(q), -.088, .012 * np.sin(q)]], .0042, bn, 5, 5, taper=.6), CR) for q in np.arange(0, 6.2, 1.05)]
    hid = [lambda f, p: ln(f, p) - .014, lambda f, p: f['leg'] - .60, lambda f, p: np.where(f['isarm'] > .02, np.minimum(f['arm'] - .08, .94 - f['arm']), np.where((az(p.v) < 40) & (p.v[:, 1] > CH - .08), -1, np.minimum(p.v[:, 1] - W - .03, NK - .06 - p.v[:, 1])))]
    return c, None, None, hid
def mane(s, seed=37):  # thrown up in spikes, two stray horns of hair, and a long fall behind the shoulders
    h = H_men(s, seed, spikes=1.25, puff=.014, length=1.40, nape=.9, crown=((-10, 62, -18, 56, -22, 26, .058, .032), (12, 62, 20, 56, 26, 28, .060, .032), (0, 66, 2, 60, 4, 30, .066, .030), (-28, 56, -42, 44, -54, 14, .050, .028), (30, 56, 44, 44, 56, 14, .052, .028), (-46, 50, -60, 34, -72, 0, .040, .026), (46, 50, 60, 34, 72, 0, .040, .026))); r = h.r; C = s.C; k0 = len(h.L)
    def f(v, t, l): d = v - C; k = ss(.18, 1., t); y = np.where(d[:, 1] < 0, d[:, 1] * (1 + (.86 - 1) * k), d[:, 1]); return C + np.stack([d[:, 0] * (1 + .10 * k), y, d[:, 2] * (1 + .55 * k)], 1)
    h.strands(pick('B', B_BACK), f); lg = h.L[k0:]; chain_by_x(h, s, lg); tint_cols(h, r)
    for d in (-1, 1):
        for a, y, w in ((70, .15, .015), (82, .20, .016)): h.lock([h.on(d * a * .8, 54, .020), h.on(d * a, 26, .034), h.on(d * a * 1.03, 0, .030), h.on(d * a, -24, .024), h.on(d * a * .96, -26, .028) + [d * .010, -.05 - y * .5, .014], h.on(d * a * .92, -26, .030) + [d * .034, -.05 - y, .020]], w, .30, 18, peak=.40, root=.45, col=int(r.integers(0, 4)))
    U = lambda x, y, zz: np.array([x, y, zz])
    for P, w in (([h.on(-14, 82, .012), h.on(-20, 80, .036), h.on(-28, 76, .054) + U(-.006, .004, .002), h.on(-38, 66, .062) + U(-.020, .000, .008), h.on(-46, 54, .060) + U(-.034, -.010, .014)], .0140), ([h.on(12, 84, .012), h.on(16, 82, .044), h.on(22, 80, .076) + U(.006, .010, .002), h.on(28, 74, .096) + U(.024, .012, .008), h.on(34, 64, .098) + U(.048, .000, .014)], .0150)): h.lock(P, w, .55, 20, peak=.30, root=.55, tip=.10, col=0)
    return h
PEOPLE['zohan'] = dict(base='C', fn=lambda: (globals().update(Char=C9, brush=brush9), zohan())[1], hc=('#1b161c', '#4a353c', '#a08890'), face=dict(skin='#f6d6c0', eh=.86, tilt=.17, lw=2.0, bw=2.8, btilt=.17, jaw=.006, jw=.07, browc='#17131a', eglow=1.), hair=mane)
if __name__ == '__main__':
    import traceback
    n = 'zohan'
    try:
        c, P9 = make(n); a, m, l = PEOPLE[n]['hc']; d = '#%02x%02x%02x' % tuple(int(v * .5) for v in hexc(a)[::-1]); hc = (d, a, l, m); sheet9(c, P9, '/tmp/e_a.png', ((0, None, None), (-.7, None, None), (3.14, None, None)), W=430, H=900, hc=hc); head9(c, P9, '/tmp/e_b.png', (0, -.75), sp=.62, dy=-.02, hc=hc); A, B = cv2.imread('/tmp/e_a.png'), cv2.imread('/tmp/e_b.png'); w = B.shape[1] // 2; B = cv2.vconcat([B[:, :w], B[:, w:]]); B = cv2.resize(B, (int(B.shape[1] * 900 / B.shape[0]), 900), interpolation=cv2.INTER_AREA); cv2.imwrite('/tmp/zohan.png', cv2.hconcat([A, B])); print('ok')
    except Exception: traceback.print_exc()
