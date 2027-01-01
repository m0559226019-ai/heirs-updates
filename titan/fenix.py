from kit import *
rng = np.random.default_rng(3)
SW, EL, WR, TP = A(.17, 2.02, .22), A(1.00, 2.52, .02), A(1.96, 2.62, .30), A(2.62, 2.80, .16)
def clay(h=.012):
    k_ = int(np.ceil(.9 / h)); c = Clay((-k_ * h, .5, -1.1), (2.6, 3.7, 1.75), h); a = c.add
    a([(0, 1.92, -.86), (0, 1.90, -.50), (0, 1.86, -.10), (0, 1.88, .28), (0, 2.02, .56), (0, 2.30, .80), (0, 2.66, .84), (0, 2.98, .80), (0, 3.20, .92)], [.04, .105, .165, .215, .185, .120, .082, .070, .074], 0, [(1.1, .9), (.95, .95), (.86, 1.02), (.84, 1.08), (.84, 1.08), (.86, 1.02), (.9, 1), (.95, 1), (1, 1)], n=80, name='trunk')
    a([(0, 1.56, .46), (0, 1.60, .20), (0, 1.76, -.16)], [.055, .06, .03], .12, (.6, 1.2), n=16, name='trunk')
    a([(0, 3.24, 1.02), (0, 3.27, 1.13), (0, 3.22, 1.25)], [.105, .108, .062], .05, (.84, .94), n=14, name='head'); a([(.045, 3.315, 1.09), (.075, 3.300, 1.17), (.060, 3.262, 1.24)], [.026, .024, .010], .02, n=10, name='head'); a([(.080, 3.268, 1.165), (.10, 3.264, 1.17)], [.020, .018], .010, cut=1, name='head')
    a([(.10, 1.72, -.06), (.17, 1.52, .06), (.195, 1.30, .02)], [.13, .115, .055], .07, n=18, name='th'); a([(.195, 1.32, .02), (.20, 1.08, -.05), (.20, .86, -.02)], [.042, .026, .032], .03, n=14, name='sh')
    a([tuple(SW - A(.12, .02, .05)), tuple(SW), tuple((SW + EL) / 2), tuple(EL)], [.12, .115, .085, .070], .08, (1, .62), side=(0, 1, 0), n=26, name='wa'); a([tuple(EL), tuple((EL + WR) / 2), tuple(WR)], [.070, .060, .050], .04, (1, .7), side=(0, 1, 0), n=22, name='wb'); a([tuple(WR), tuple(TP)], [.050, .024], .03, (1, .7), side=(0, 1, 0), n=14, name='wc'); return c.smooth(1)
SEC = np.array([[.10, 0], [.045, .62], [0, 1], [-.03, .6], [-.05, 0], [-.03, -.6], [0, -1], [.045, -.62]])
def quill(r, d, L, w, up=(0, 1, 0), drop=.05, bone=None, mat='feather', n=8, prof=(.40, .80, 1, 1.0, .95, .72, .34, 0), name='quill', bow=0., **x):
    r, d = A(*r), norm(A(*d)); up = norm(A(*up) - (A(*up) @ d) * d); s = np.cross(d, up); u = np.linspace(0, 1, 7); P = r + d * (L * u)[:, None] - up * (drop * L * u ** 2)[:, None] + s * (bow * L * u ** 2)[:, None]; p = sweep(P, np.interp(u, np.linspace(0, 1, len(prof)), prof) * w, SEC, n=n, up=up, mat=mat, bone=bone, name=name); p.x.update(x); return p
def bolt(P, w, n=None, bone=None, name='bolt', mat='crystal'):  # a crooked spear of lightning
    p = sweep(P, w, np.array([[.35, 0], [0, 1], [-.35, 0], [0, -1]]), n=n or len(P), up=(1, 0, 0), mat=mat, bone=bone, name=name); p.x['hard'] = 1; return p
def parts(c):
    L = []; add = put(L); an = lambda th, lift=0.: (np.cos(np.radians(th)), lift, -np.sin(np.radians(th)))
    for i in range(10): t = i / 9; add(quill(WR + (TP - WR) * t + A(0, -.010 * (i % 2), -.02), an(84 - 74 * t ** .9, .10 * t), 1.55 + .95 * np.sin(np.pi * min(1, .28 + t * .60)), .118 - .020 * t, drop=.07 - .05 * t, bone='wcL' if i < 5 else 'wdL', n=10, bow=-.06, flex=.35, key='prim'), 1)
    for i in range(12): t = i / 11; add(quill(EL + (WR - EL) * t + A(0, -.012 * (i % 2), -.02), an(98 - 13 * t, 0), 1.12 + .42 * t, .112, drop=.10, bone='wbL', flex=.35, key='prim'), 1)
    for i in range(8): t = i / 7; add(quill(SW + (EL - SW) * t + A(0, -.012 * (i % 2), -.03), an(100 - 2 * t, 0), .74 + .38 * t, .118, drop=.12, bone='waL', flex=.3, key='sec'), 1)
    for row, (k, dy, lf) in enumerate([(.52, .045, 1.), (.30, .080, .9)]):
        for P0, P1, bn, n, th0, th1, l0, l1 in [(SW, EL, 'waL', 7, 102, 98, .74, 1.12), (EL, WR, 'wbL', 9, 98, 84, 1.12, 1.54), (WR, TP, 'wcL', 7, 82, 22, 1.55, 2.0)]:
            for i in range(n): t = (i + .5 * row) / (n - 1 + .5); add(quill(P0 + (P1 - P0) * t + A(0, dy, .015), an(th0 + (th1 - th0) * t, -.02), (l0 + (l1 - l0) * t) * k, .105 * lf, drop=.10, bone=bn, n=6, key='cov%d' % row), 1)
    # the leading edge: swords of gold and violet, a bolt at the wrist
    for P, w, bn, nm in [([SW + A(-.02, .07, .10), (SW + EL) / 2 + A(0, .10, .10), EL + A(.10, .10, .05)], [.03, .075, 0], 'waL', 'edge0'), ([EL + A(-.08, .06, .06), (EL + WR) / 2 + A(0, .08, .10), WR + A(.12, .10, .16)], [.03, .070, 0], 'wbL', 'edge1'), ([WR + A(-.08, .05, .04), WR + A(.10, .10, .22), WR + A(.34, .22, .44)], [.025, .055, 0], 'wcL', 'edge2')]: add(blade(P, w, .28, 12, (0, 1, .3), 'plate', bn, nm), 1)
    add(bolt([WR + A(0, .06, .05), WR + A(.10, .22, .20), WR + A(.06, .30, .24), WR + A(.22, .56, .36)], [.045, .050, .040, 0], bone='wcL'), 1)
    # breast feathers lie in rows; collar and heart
    S = Sleeve(c, [(0, 1.92, -.80), (0, 1.90, -.50), (0, 1.86, -.10), (0, 1.88, .28), (0, 2.02, .56), (0, 2.30, .80), (0, 2.66, .84), (0, 2.98, .80), (0, 3.18, .90)], reach=.6); us = np.linspace(.97, .06, 25)
    for i, u in enumerate(us):
        n = 5; w = .42
        for j in range(n): ph = (j + .5 * (i % 2)) / n * np.pi + .05; big = 1.25 if u < .55 else .85; add(tile(S, u, max(.004, u - .085 * big), ph, w * (1.15 if u < .5 else 1), (.006, .040 * big), 5, 5, tip=2.4, keel=.010, thick=.010, rim=.006, mat='plate', bone='skin', name=f'scale{(i * 3 + j) % 4}'), 1, leaf=1, key=f'scale{(i * 3 + j) % 4}')
    q, _ = S.dir(.50, np.pi); g = S.at(.50, np.pi, .03); add(ball(g, .075, 16, 10, 'core', 'chest', 'heart', (1, 1.35, .6))); [add(blade([g + d * .06, g + d * .16 + A(0, 0, .03), g + d * l + A(0, .02, .02 - .3 * abs(d[0]) * l)], [.018, .042, 0], .3, 8, (0, .2, 1), 'gold', 'chest', 'ray'), both) for d, l, both in [(A(0, 1, -.1), .30, 0), (A(0, -1, -.35), .44, 0), (norm(A(1, .55, -.2)), .40, 1), (norm(A(1, -.35, -.3)), .34, 1)]]
    # head: beak, brow, a crest of plumes and bolts
    add(sweep([(0, 3.262, 1.20), (0, 3.262, 1.30), (0, 3.225, 1.41), (0, 3.150, 1.465), (0, 3.085, 1.450)], [.058, .054, .040, .022, 0], np.array([[1, 0], [.55, .62], [-.5, .75], [-.75, 0], [-.5, -.75], [.55, -.62]]), n=12, up=(0, 1, 0), mat='horn', bone='head', name='beak')); add(sweep([(0, 3.200, 1.18), (0, 3.180, 1.29), (0, 3.150, 1.385)], [.040, .032, 0], n=7, sides=7, mat='horn', bone='jaw', name='beaklow'))
    add(blade([(.020, 3.310, 1.30), (.075, 3.345, 1.20), (.120, 3.40, 1.04), (.165, 3.52, .82)], [.012, .034, .034, 0], .24, 11, (.5, 1, .2), 'gold', 'head', 'brow'), 1); e = ball((.093, 3.268, 1.168), .024, 12, 8, 'eye', 'head', 'eye', (.45, .55, 1.2)); add(e, 1)
    for i in range(11):  # hackles: long points that stand off the neck
        u = .95 - i * .040
        for j, ph in enumerate((0, .75, 1.5)): q, T_ = S.dir(u - .012 * j, ph); r_ = S.at(u - .012 * j, ph, -.01); d = norm(q * .62 - T_ * .78); add(quill(r_, d, .40 + .10 * np.sin(np.pi * i / 10), .040, q, -.18, 'skin', n=5, prof=(.6, 1, .85, .5, 0), flex=.35, key='hack'), int(j > 0))
    for x, y, z, l, w, both in [(0, 1, -.62, 1.45, .092, 0), (.20, .95, -.80, 1.30, .086, 1), (.42, .72, -.95, 1.15, .080, 1), (.60, .36, -1.0, .95, .072, 1), (.62, -.05, -1.0, .75, .062, 1)]: d = norm(A(x, y, z)); add(quill(A(0, 3.30, 1.03) + d * .06, d, l, w, np.cross(d, np.cross(d, (.9, .5, .2))) if x else (1, 0, .15), .05, 'head', n=12, flex=.8, key='crest', bow=.38), both)
    add(bolt([(0, 3.34, 1.13), (0, 3.52, 1.10), (0, 3.56, 1.18), (0, 3.86, 1.02)], [.034, .038, .034, 0], bone='head', name='bolt2')); add(bolt([(.06, 3.33, 1.07), (.13, 3.50, 1.00), (.12, 3.55, 1.08), (.24, 3.80, .90)], [.026, .030, .026, 0], bone='head', name='bolt2'), 1)
    # legs: gold shanks and hooks
    add(greave([(.197, 1.22, .0), (.20, 1.06, -.045), (.20, .90, -.02)], [.050, .040, .045], (0, 0, 1), [1.2, 1.4, 1.2], 7, 7, point=(.2, .1), thick=.010, mat='gold', bone='shL', name='shank'), 1)
    for a, l in [(-.55, .26), (0, .31), (.55, .26), (np.pi, .20)]: d = A(np.sin(a), 0, np.cos(a)); o = A(.20, .86, -.02); add(sweep([o, o + d * l * .45 + A(0, .02, 0), o + d * l * .85 + A(0, -.05, 0), o + d * l + A(0, -.16, 0)], [.030, .028, .024, 0], n=9, sides=6, mat='claw', bone='ftL', name='talon'), 1)
    for i in range(9): a = i / 9 * 6.283; d = norm(A(np.cos(a) * .35, -1, np.sin(a) * .35 - .1)); add(quill(A(.18, 1.50, .05) + A(np.cos(a), 0, np.sin(a)) * .085, d, .34, .052, (np.cos(a), .2, np.sin(a)), .08, 'thL', n=5, key='cov1'), 1)
    # the train: five long plumes, each ending in a forked bolt
    for i, (x, l, y) in enumerate([(0, 3.5, .10), (.16, 3.15, .02), (.34, 2.6, -.06)]):
        r = A(x * .35, 1.93 + .012 * i, -.78); d = norm(A(x * .85, .02 + y * .3, -1)); p = quill(r, d, l, .125, (0, 1, 0), .10, None, n=18, prof=(.30, .55, .62, .66, .72, .95, 1.0, .70, 0), chain=['tl0', 'tl1', 'tl2', 'tl3'], flex=.8, key='train', bow=.05 * (x > 0)); add(p, int(x > 0)); 
        e = p.V[(p.grid[0] - 1) * p.grid[1]]; add(bolt([e - d * .30, e - d * .02 + A(.05, 0, 0), e + d * .06 - A(.05, 0, 0), e + d * .40], [.03, .055, .05, 0], bone='tl3', name='bolt3'), int(x > 0))
    for i in range(7): x = (i - 3) / 3; r = A(x * .10, 1.93 + .02 * (1 - abs(x)), -.70); add(quill(r, (x * .62, .04, -1), 1.05 - .22 * abs(x), .105, (0, 1, 0), .06, 'tl0', n=8, flex=.4, key='sec'))
    # a thin crown of light behind the head
    M_ = rotm((1, 0, 0), -.35); C0 = A(0, 3.30, .82); add(place(ring(.42, .010, 72, 5, 1, 'gold', 'halo', 'halo'), M_, C0), rep=12); [add(place(blade([d * .43, d * .47, d * (.68 if i % 3 == 0 else .55)], [.008, .018, 0], .3, 5, (0, 0, 1), 'crystal', 'halo', 'bolt3'), M_, C0)) for i in range(15) for d in [A(np.sin(i / 15 * 6.283), np.cos(i / 15 * 6.283), 0)]]
    return L
B = [('hips', None, (0, 1.90, -.35)), ('chest', 'hips', (0, 1.92, .10)), ('neck', 'chest', (0, 2.10, .58)), ('neck1', 'neck', (0, 2.48, .79)), ('neck2', 'neck1', (0, 2.86, .88)), ('head', 'neck2', (0, 3.20, 1.00)), ('jaw', 'head', (0, 3.21, 1.12)), ('halo', 'head', (0, 3.30, .82))]
for s, q in (('L', 1), ('R', -1)): m = A(q, 1, 1); B += [(n + s, p + s if p != 'chest' and p != 'hips' else p, tuple(A(*v) * m)) for n, p, v in [('wa', 'chest', SW), ('wb', 'wa', EL), ('wc', 'wb', WR), ('wd', 'wc', (WR + TP) / 2), ('th', 'hips', (.13, 1.66, -.04)), ('sh', 'th', (.195, 1.30, .02)), ('ft', 'sh', (.20, .86, -.02))]]
B += [('tl0', 'hips', (0, 1.93, -.72)), ('tl1', 'tl0', (0, 1.92, -1.55)), ('tl2', 'tl1', (0, 1.86, -2.45)), ('tl3', 'tl2', (0, 1.74, -3.35))]
def start(n, V):
    y, z = V[:, 1], V[:, 2]
    if n == 'trunk': k = ss(1.98, 2.2, y) * (z > .3); a, b = tri([-.45, .15], z); d = tri([2.25, 2.62, 3.0], y); return {'hips': a * (1 - k), 'chest': b * (1 - k), 'neck': d[0] * k, 'neck1': d[1] * k, 'neck2': d[2] * k}
    return {'head': 1.} if n == 'head' else {n + 'L': 1.}
VP = [(0, '#0c0620'), (.22, '#2a1060'), (.46, '#5a20c4'), (.70, '#9a4cff'), (.88, '#d6a4ff'), (1, '#fff2ff')]
P = Pal(CR=[(0, '#0d0722'), (.3, '#2b1466'), (.6, '#5a2cc0'), (.85, '#a468ff'), (1, '#e6ccff')], HD=[(0, '#0d0722'), (.5, '#2b1466'), (1, '#6a3ad0')], FE=VP, HN=[(0, '#3a1c08'), (.3, '#8a5418'), (.6, '#e0a83c'), (1, '#fff4c8')], XT=[(0, '#7a3cff'), (.5, '#c49cff'), (1, '#ffffff')], EY=[(0, '#ffffff'), (.5, '#f0d8ff'), (1, '#a040ff')], EM='#c08cff', gem='#c88cff', HF=('#2a1a08', '#6a4818', '#c8963c'), fe=.55, glow=.7)
def hide(k, i, sd): o = list(scales(i, i.p, lambda P: np.full(len(P), .030), lambda P, N: np.tile(A(0, -.5, -1), (len(P), 1)), P.HD, gap='#080314', edge='#8a5cff', kind=dict(ln=1.3, wd=.7, tilt=.3))); return o
if __name__ == '__main__':
    c = clay(); L = parts(c); S = [(c, 'body', 5200, None)]
    if '-l' in sys.argv: look_(S, L, 'fe', [(.35, .15), (1.4, .1), (0, 1.2), (2.6, .35)], (0, 2.1, -.6), 11); sys.exit()
    build('fenix', B, S, L, start, paintall(P, hide), dens=dict(body=.6, prim=1.1, hack=1.1, sec=1., cov0=.9, cov1=.9, train=1.1, crest=1.3, plate=1.8, gold=1.4, halo=1.5, beak=2., scale0=2.2), size=4096, eyes=[(.10, 3.272, 1.19), (-.10, 3.272, 1.19)], tint=(.28, .20, .42), lod='.7,.26,.08')
