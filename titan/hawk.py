"""the ember hawk: a lean falcon, wings like drawn sabres, coal-dark plumes with fire at the tips"""
from kit import *
from fenix import quill
SW, EL, WR, TP = A(.12, 1.52, .20), A(.70, 1.82, .16), A(1.46, 1.86, .46), A(2.10, 1.94, .22)
SP = [(0, 1.40, -.62), (0, 1.40, -.34), (0, 1.38, -.02), (0, 1.42, .26), (0, 1.54, .46), (0, 1.70, .58), (0, 1.80, .68)]
def clay(h=.011):
    k_ = int(np.ceil(.5 / h)); c = Clay((-k_ * h, .60, -.80), (2.12, 2.10, 1.05), h); a = c.add
    a(SP, [.030, .075, .125, .150, .115, .078, .070], 0, [(1.1, .9), (1, .9), (.92, 1), (.9, 1.05), (.9, 1), (.95, 1), (1, 1)], n=60, name='trunk'); a([(0, 1.82, .70), (0, 1.84, .80), (0, 1.80, .90)], [.082, .080, .045], .04, (.88, .92), n=14, name='head')
    a([(.09, 1.30, -.12), (.13, 1.14, -.06), (.14, .98, -.10)], [.085, .075, .038], .05, n=14, name='th'); a([(.14, 1.0, -.10), (.145, .84, -.10), (.145, .74, -.06)], [.030, .022, .026], .02, n=10, name='sh')
    a([tuple(SW - A(.08, .02, .04)), tuple(SW), tuple((SW + EL) / 2), tuple(EL)], [.085, .08, .058, .048], .06, (1, .62), side=(0, 1, 0), n=22, name='wa'); a([tuple(EL), tuple((EL + WR) / 2), tuple(WR)], [.048, .042, .036], .03, (1, .7), side=(0, 1, 0), n=20, name='wb'); a([tuple(WR), tuple(TP)], [.036, .016], .02, (1, .7), side=(0, 1, 0), n=12, name='wc'); return c.smooth(1)
def parts(c):
    L = []; add = put(L); an = lambda th, lift=0.: (np.cos(np.radians(th)), lift, -np.sin(np.radians(th))); bl = lambda P, w, bn, nm, both=1, th=.24, up=(0, 1, .2), mat='plate', n=12, **x: add(blade(P, w, th, n, up, mat, bn, nm), both, **x)
    for i in range(9): t = i / 8; add(quill(WR + (TP - WR) * t + A(0, -.008 * (i % 2), -.02), an(80 - 78 * t ** .85, .06 * t), .98 + .62 * np.sin(np.pi * min(1, .30 + t * .60)), .080 - .014 * t, drop=.06 - .05 * t, bone='wcL' if i < 4 else 'wdL', n=9, bow=-.10, prof=(.45, .85, 1, .92, .74, .50, .24, 0), flex=.35, key='prim'), 1)
    for i in range(11): t = i / 10; add(quill(EL + (WR - EL) * t + A(0, -.010 * (i % 2), -.02), an(98 - 18 * t, 0), .72 + .28 * t, .078, drop=.08, bone='wbL', prof=(.45, .85, 1, .95, .78, .5, .22, 0), flex=.35, key='prim'), 1)
    for i in range(7): t = i / 6; add(quill(SW + (EL - SW) * t + A(0, -.010 * (i % 2), -.03), an(102 - 4 * t, 0), .50 + .22 * t, .082, drop=.10, bone='waL', flex=.3, key='sec'), 1)
    for row, (k, dy, lf) in enumerate([(.52, .032, 1.), (.30, .056, .9)]):
        for P0, P1, bn, n, th0, th1, l0, l1 in [(SW, EL, 'waL', 6, 102, 98, .50, .72), (EL, WR, 'wbL', 8, 98, 80, .72, 1.0), (WR, TP, 'wcL', 6, 78, 16, .98, 1.3)]:
            for i in range(n): t = (i + .5 * row) / (n - .5); add(quill(P0 + (P1 - P0) * t + A(0, dy, .012), an(th0 + (th1 - th0) * t, -.02), (l0 + (l1 - l0) * t) * k, .072 * lf, drop=.10, bone=bn, n=6, key='cov%d' % row), 1)
    for P, w, bn, nm in [([SW + A(-.02, .05, .07), (SW + EL) / 2 + A(0, .07, .08), EL + A(.10, .09, .02)], [.02, .055, 0], 'waL', 'edge0'), ([EL + A(-.08, .04, .04), (EL + WR) / 2 + A(0, .06, .08), WR + A(.10, .07, .10)], [.02, .050, 0], 'wbL', 'edge1'), ([WR + A(-.06, .03, .02), WR + A(.08, .08, .20), WR + A(.20, .18, .46)], [.02, .046, 0], 'wcL', 'edge2')]: add(blade(P, w, .28, 11, (0, 1, .3), 'plate', bn, nm), 1)
    S = Sleeve(c, SP, reach=.45); us = np.linspace(.96, .05, 21)
    for i, u in enumerate(us):
        for j in range(5): ph = (j + .5 * (i % 2)) / 5 * np.pi + .05; big = 1.25 if u < .6 else .85; add(tile(S, u, max(.004, u - .10 * big), ph, .44, (.005, .030 * big), 5, 5, tip=2.4, keel=.008, thick=.008, rim=.005, mat='plate', bone='skin', name=f'scale{(i * 3 + j) % 4}'), 1, leaf=1, key=f'scale{(i * 3 + j) % 4}')
    add(sweep([(0, 1.838, .87), (0, 1.838, .95), (0, 1.808, 1.03), (0, 1.748, 1.070), (0, 1.700, 1.058)], [.044, .042, .031, .016, 0], np.array([[1, 0], [.55, .62], [-.5, .75], [-.75, 0], [-.5, -.75], [.55, -.62]]), n=12, up=(0, 1, 0), mat='horn', bone='head', name='beak')); add(sweep([(0, 1.790, .87), (0, 1.775, .94), (0, 1.752, 1.01)], [.030, .024, 0], n=7, sides=7, mat='horn', bone='jaw', name='beaklow'))
    # a helm of three swept blades, and the war-crest behind it
    bl([(0, 1.868, .98), (0, 1.925, .84), (0, 1.99, .66), (0, 2.10, .42)], [.012, .034, .040, 0], 'head', 'brow', 0, .5, (1, 0, 0)); bl([(.014, 1.872, .95), (.062, 1.895, .86), (.100, 1.94, .70), (.16, 2.05, .40)], [.010, .030, .036, 0], 'head', 'brow', 1, .26, (.6, 1, .1)); bl([(.040, 1.80, .92), (.084, 1.80, .80), (.105, 1.78, .66), (.16, 1.76, .46)], [.010, .026, .030, 0], 'head', 'cheek', 1, .26, (1, .2, 0)); e = ball((.070, 1.842, .852), .021, 12, 8, 'eye', 'head', 'eye', (.45, .55, 1.2)); add(e, 1)
    for x, y, z, l, w, both in [(0, .9, -.9, .74, .060, 0), (.22, .75, -1, .66, .054, 1), (.45, .5, -1, .54, .048, 1), (.62, .15, -1, .42, .044, 1)]: d = norm(A(x, y, z)); add(quill(A(0, 1.86, .68) + d * .05, d, l, w, np.cross(d, np.cross(d, (.9, .5, .2))) if x else (1, 0, .15), .05, 'head', n=9, flex=.7, key='crest', bow=.25), both)
    for i in range(9):
        u = .93 - i * .05
        for j, ph in enumerate((0, .8, 1.6)): q, T_ = S.dir(u - .012 * j, ph); r_ = S.at(u - .012 * j, ph, -.01); d = norm(q * .55 - T_ * .84); add(quill(r_, d, .26 + .08 * np.sin(np.pi * i / 8), .030, q, -.16, 'skin', n=5, prof=(.6, 1, .85, .5, 0), flex=.3, key='hack'), int(j > 0))
    add(greave([(.142, .94, -.09), (.145, .84, -.10), (.145, .76, -.07)], [.036, .030, .032], (0, 0, 1), [1.2, 1.4, 1.2], 7, 7, point=(.2, .1), thick=.008, mat='gold', bone='shL', name='shank'), 1)
    for a, l in [(-.55, .22), (0, .27), (.55, .22), (np.pi, .18)]: d = A(np.sin(a), 0, np.cos(a)); o = A(.145, .74, -.06); add(sweep([o, o + d * l * .45 + A(0, .02, 0), o + d * l * .85 + A(0, -.05, 0), o + d * l + A(0, -.15, 0)], [.024, .023, .019, 0], n=9, sides=6, mat='claw', bone='ftL', name='talon'), 1)
    for i in range(9): a = i / 9 * 6.283; d = norm(A(np.cos(a) * .3, -1, np.sin(a) * .3 - .2)); add(quill(A(.13, 1.14, -.06) + A(np.cos(a), 0, np.sin(a)) * .055, d, .24, .036, (np.cos(a), .2, np.sin(a)), .08, 'thL', n=5, key='cov1'), 1)
    # a forked tail: broad fan, two long sabres
    for i, (x, l, w) in enumerate([(0, .62, .075), (.16, .70, .072), (.32, .84, .068), (.50, 1.06, .064), (.70, 1.55, .058)]): d = norm(A(x * .72, -.02, -1)); p = quill(A(x * .10, 1.41 - .010 * i, -.56), d, l, w, (0, 1, 0), .08, None if i == 4 else 'tl0', n=11, prof=(.4, .7, .85, .95, 1, .85, .45, 0), flex=.5, key='train', bow=.10 * (x > 0), **(dict(chain=['tl0', 'tl1', 'tl2']) if i == 4 else {})); add(p, int(x > 0))
    return L
B = [('hips', None, (0, 1.40, -.28)), ('chest', 'hips', (0, 1.40, .08)), ('neck', 'chest', (0, 1.50, .40)), ('head', 'neck', (0, 1.80, .70)), ('jaw', 'head', (0, 1.80, .82))]
for s, q in (('L', 1), ('R', -1)): m = A(q, 1, 1); B += [(n + s, p + s if p != 'chest' and p != 'hips' else p, tuple(A(*v) * m)) for n, p, v in [('wa', 'chest', SW), ('wb', 'wa', EL), ('wc', 'wb', WR), ('wd', 'wc', (WR + TP) / 2), ('th', 'hips', (.09, 1.26, -.10)), ('sh', 'th', (.14, .98, -.10)), ('ft', 'sh', (.145, .74, -.06))]]
B += [('tl0', 'hips', (0, 1.41, -.52)), ('tl1', 'tl0', (0, 1.38, -1.05)), ('tl2', 'tl1', (0, 1.32, -1.55))]
def start(n, V):
    y, z = V[:, 1], V[:, 2]
    if n == 'trunk': k = ss(1.46, 1.62, y) * (z > .3); a, b = tri([-.35, .10], z); return {'hips': a * (1 - k), 'chest': b * (1 - k), 'neck': k}
    return {'head': 1.} if n == 'head' else {n + 'L': 1.}
FE = [(0, '#120a0a'), (.25, '#2c1614'), (.52, '#5c2418'), (.72, '#c8481a'), (.88, '#ff9a34'), (1, '#fff0b0')]
P = Pal(CR=[(0, '#140a0a'), (.3, '#3a1814'), (.6, '#8a3018'), (.85, '#f08030'), (1, '#ffe2a0')], HD=[(0, '#140a0a'), (.5, '#3a1814'), (1, '#a04020')], FE=FE, HN=[(0, '#0e0a0a'), (.35, '#3a2a24'), (.7, '#c89a50'), (1, '#fff0c0')], XT=[(0, '#ff5a1c'), (.5, '#ffb050'), (1, '#ffffff')], EY=[(0, '#ffffff'), (.5, '#ffe080'), (1, '#ff7a10')], EM='#ff8a2c', gem='#ffc060', HF=('#120a08', '#3a2418', '#a87838'), fe=.45, glow=.6)
hide = lambda k, i, sd: scales(i, i.p, lambda Q_: np.full(len(Q_), .024), lambda Q_, N: np.tile(A(0, -.5, -1), (len(Q_), 1)), P.HD, gap='#080404', edge='#e07030', kind=dict(ln=1.3, wd=.7, tilt=.3))
if __name__ == '__main__':
    c = clay(); L = parts(c); S = [(c, 'body', 3200, None)]
    if '-l' in sys.argv: look_(S, L, 'hk', [(.35, .15), (1.4, .1), (0, 1.2), (2.6, .35)], (0, 1.5, -.1), 7.6); sys.exit()
    build('hawk', B, S, L, start, paintall(P, hide), dens=dict(body=.6, prim=1.1, hack=1., sec=1., cov0=.9, cov1=.9, train=1.1, crest=1.2, plate=1.6, gold=1.2, beak=2., scale0=2.0), size=2048, eyes=[(s * .078, 1.845, .87) for s in (1, -1)], tint=(.34, .18, .22), lod='.7,.26,.08')
