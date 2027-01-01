"""the giant of the wave: deep water that stood up, in shells and coral, with foam for a beard"""
from bipkit import *
rng = np.random.default_rng(61)
J = dict(hips=(0, 1.16, 0), waist=(0, 1.42, .0), chest=(0, 1.90, .04), neck=(0, 2.18, .10), head=(0, 2.36, .17), sh=(.46, 2.04, .04), el=(.72, 1.48, -.02), wr=(.80, .98, .16), ha=(.81, .82, .20), hp=(.20, 1.12, 0), kn=(.28, .66, .07), an=(.29, .16, -.04), to=(.32, .06, .20))
R_ = dict(hips=.21, waist=.205, chest=.285, neck=.13, sh=.165, ar=.125, el=.095, fo=.130, wr=.085, ha=.10, th=.165, kn=.100, sh2=.110, an=.075, tf=[(1.1, .85), (1.05, .82), (1.2, .84), (1, 1)])
def hd(c): a = c.add; a([(0, 2.36, .12), (0, 2.44, .16), (0, 2.36, .24)], [.115, .125, .085], .06, (.9, 1), n=12, name='head'); a([(0, 2.33, .24), (0, 2.27, .25)], [.075, .055], .04, name='head'); a([(.018, 2.455, .285), (.075, 2.450, .262), (.110, 2.42, .20)], [.024, .028, .014], .02, n=9, name='head'); a([(.050, 2.402, .292), (.060, 2.402, .305)], [.022, .02], .010, cut=1, name='head'); a([(0, 2.43, .285), (0, 2.37, .312)], [.022, .026], .02, name='head')
def shell(o, n_, up_, r, ribs=9, bone='arL', name='shell', depth=.35):
    """a scallop: ribs that fan from a hinge"""
    o, n_, up_ = A(*o), norm(A(*n_)), A(*up_); up_ = norm(up_ - (up_ @ n_) * n_); s = np.cross(up_, n_); nu, nv = 13, ribs * 4 + 1; a = np.linspace(-1.35, 1.35, nv); u = np.linspace(.08, 1, nu); rb = np.abs(np.cos(np.linspace(0, ribs, nv) * np.pi)); net = np.zeros((nu, nv, 3))
    for i in range(nu): q = u[i]; w = r * q * (1 + .07 * rb * q); net[i] = o + up_ * (np.cos(a) * w)[:, None] + s * (np.sin(a) * w)[:, None] + n_ * (r * depth * np.sin(np.pi * (.12 + .60 * q)) * (1 - .25 * a ** 2 / 1.8) + r * .055 * rb * q)[:, None]
    class C_: grad = lambda s, X: np.tile(n_, (len(X), 1))
    p = plate(C_(), net, r * .04, 0, r * .03, mat='bone', bone=bone, name=name, snapit=False); return p
def coral(o, d, l, w, bone, depth=2, name='coral'):
    o, d = A(*o), norm(A(*d)); j = norm(d + rng.normal(size=3) * .25); m = o + d * l * .5; e = m + j * l * .5; out = [sweep([o, m, e], [w, w * .82, w * (.5 if depth else .55)], n=6, sides=6, mat='horn', bone=bone, name=name)]
    if depth: [out.extend(coral(m + (e - m) * t, norm(d + q * .9), l * .68, w * .68, bone, depth - 1, name)) for t, q in [(0., norm(np.cross(d, rng.normal(size=3)))), (.5, norm(np.cross(d, rng.normal(size=3))))]]
    return out
def parts(c):
    L = []; add = put(L); e = ball((.054, 2.402, .300), .018, 10, 7, 'eye', 'head', 'eye', (1.1, .6, .5)); add(e, 1)
    for o, n_, up_, r, bn in [((.50, 2.10, .05), (.55, .8, .25), (.9, -.45, 0), .36, 'arL'), ((.60, 1.98, .05), (.8, .5, .25), (.75, -.75, 0), .30, 'arL'), ((.70, 1.45, -.02), (.95, .1, -.2), (.1, -1, .1), .24, 'foL'), ((.26, .74, .15), (.35, .15, 1), (0, 1, -.1), .17, 'shL'), ((.27, 1.12, .10), (.8, .1, .6), (.15, -1, 0), .26, 'thL')]: add(shell(o, n_, up_, r, bone=bn), 1, key='shell', trim=.01)
    add(shell((0, 1.80, .30), (0, .1, 1), (0, 1, 0), .28, 11, 'chest', 'shellc')); add(ball((0, 1.84, .43), .060, 14, 9, 'core', 'chest', 'pearl')); add(shell((0, 1.24, .17), (0, .1, 1), (0, -1, 0), .24, 9, 'hips'), 0, key='shell')
    [add(coral(o, d, l, w, bn), int(o[0] > .01)) for o, d, l, w, bn in [((.05, 2.53, .12), (.35, 1, -.1), .30, .030, 'head'), ((.10, 2.48, .08), (.8, .8, -.3), .24, .026, 'head'), ((0, 2.54, .06), (0, 1, -.35), .28, .028, 'head'), ((.40, 2.20, -.08), (.5, 1, -.5), .32, .036, 'clL'), ((.22, 2.16, -.18), (.2, 1, -.8), .30, .036, 'chest'), ((.84, 1.30, -.05), (1, .5, -.4), .20, .024, 'foL')]]
    T = lambda r, d, l, w, bn, bend=(0, -.2, 0), both=1, nm='foam', turn=1, sd=None: add(tongue(r, d, l * rng.uniform(.9, 1.1), w, bend, sd, .16, 10, .26, 2, 'flame', bn, nm, rng, turn), both)
    for i, x in enumerate([0, .035, .075, .105]): T((x, 2.25 + .03 * i, .27 - .03 * i), (x * 2, -1, .28), .52 - .06 * i, .055, 'head', (0, .02, -.20), int(x > 0), turn=1 if i % 2 else -1)
    for i in range(9): q = (i / 8) * 2.9 + .12; d = A(np.sin(q), 0, np.cos(q)); T(A(0, 1.20, 0) + d * A(.24, 1, .19), norm(d * .42 + A(0, -1, 0)), .66, .115, 'hips', (d[0] * .25, .10, d[2] * .25), 1, 'skirt', 1 if i % 2 else -1, np.cross(d, (0, 1, 0)))
    for i in range(6): q = 1.7 + i * .28; d = A(np.sin(q), .15, np.cos(q)); T(A(0, 2.08, .02) + d * A(.24, .2, .20), norm(d + A(0, -.5, 0)), .74, .10, 'chest', (0, -.25, -.1), 1, 'cape', 1 if i % 2 else -1, np.cross(d, (0, 1, 0)))
    S = Sleeve(c, [(0, 1.10, 0), (0, 1.42, 0), (0, 1.90, .04), (0, 2.18, .10)], up=(0, 0, -1), reach=.6)
    for r in range(4):  # sheets of water that fold over the chest and the flanks
        for i in range(6): u = .93 - .19 * r; ph = np.pi - .28 - i * .50 + .22 * (r % 2); d, t = S.dir(u, ph); T(S.at(np.array(u), np.array(ph), -.02), norm(d * .30 - t), .44, .085, 'chest' if u > .5 else 'spine', (0, -.05, 0), 1, 'sheet', 1 if (i + r) % 2 else -1, np.cross(d, t))
    for sl, bn in [(limb(c, J['hp'], J['kn']), 'thL'), (limb(c, J['sh'], J['el']), 'arL')]:
        for i in range(9): u = .10 + .28 * (i // 3); ph = -1.4 + 1.4 * (i % 3); d, t = sl.dir(u, ph); T(sl.at(np.array(u), np.array(ph), -.02), norm(d * .30 + t), .34, .07, bn, (0, 0, 0), 1, 'sheet', 1 if i % 2 else -1, np.cross(d, t))
    v = np.abs(np.linspace(-1, 1, 11))[None]; sy = lambda r: np.vstack([r, (np.asarray(r, float) * A(-1, 1, 1))[::-1][1:]]); add(plate(c, loft([sy([(.075, 2.52, .20), (.035, 2.54, .25), (0, 2.55, .26)]), sy([(.10, 2.45, .24), (.05, 2.445, .30), (0, 2.45, .31)]), sy([(.045, 2.36, .28), (.022, 2.37, .31), (0, 2.38, .325)]), sy([(.012, 2.31, .29), (.006, 2.31, .30), (0, 2.31, .305)])], 14, 11), .014, .010 + .012 * (1 - v), .007, mat='bone', bone='head', name='mask'))
    el, wr = A(*J['el']), A(*J['wr']); [T(el * (1 - t) + wr * t + d * .09, norm(d + A(0, .55, 0)), .34, .060, 'foL', (0, .3, 0), 1, 'wave', 1 if i % 2 else -1) for i, t in enumerate([.2, .45, .7, .9]) for d in [norm(A(.8, 0, -.7))]]; kn, an = A(*J['kn']), A(*J['an']); [T(kn * (1 - t) + an * t + d * .09, norm(d + A(0, .5, 0)), .28, .055, 'shL', (0, .25, 0), 1, 'wave', 1 if i % 2 else -1) for i, t in enumerate([.3, .6, .9]) for d in [norm(A(.5, 0, -1))]]
    hand(add, J, .26, .042, 'hide', 4, curl=.6); return L
B = bbones(J); start = bstart(J)
WT = [(0, '#062a3c'), (.3, '#0d5870'), (.6, '#1c98a8'), (.85, '#6ad8d0'), (1, '#e8fff8')]
P = Pal(HD=WT, FL=[(0, '#0b5068'), (.25, '#1a8ea0'), (.5, '#5ed0cc'), (.75, '#c8f6ee'), (1, '#ffffff')], HN=[(0, '#7a2440'), (.35, '#d8507a'), (.7, '#ff9ab0'), (1, '#fff0ea')], BN=('#7a5a60', '#e0a898', '#fbe6d4', '#ffffff'), EY=[(0, '#ffffff'), (.5, '#c8fff4'), (1, '#30e0d0')], EM='#7dfff0', gem='#e8ffff', hair=.12, glow=.2)
def hide(k, i, sd):  # water: long bands that run down the body, foam where they break
    X = i.P; n = noise(X * A(1, .35, 1), 5, 4); b = np.sin((X[:, 1] * 9 + n * 10 + np.arctan2(X[:, 2], X[:, 0]) * 1.0)); s = ss(.55, .95, b); t = np.clip(.30 + .28 * b + (n - .5) * .8, 0, 1); f = noise(X, 34, 3); c = ramp(np.clip(t * .8, 0, 1), WT); c = mixc(c, hexc('#e8fff8'), s * ss(.45, .62, f) * .8); return .010 * b + .003 * f, c, .10 + .25 * s, np.zeros(len(t)), .22 * s
if __name__ == '__main__':
    c = bclay(J, R_, .013, hd, top=.45); L = parts(c); S = [(c, 'body', 5200, None)]
    if '-l' in sys.argv: look_(S, L, 'ti', [(.45, .08), (1.4, .05), (0, 0), (2.6, .2)], (0, 1.5, 0), 7.2); sys.exit()
    build('tide', B, S, L, start, paintall(P, hide), dens=dict(body=.9, shell=1.4, shellc=1.4, flame=1., coral=.9), size=2048, eyes=[(s * .054, 2.402, .312) for s in (1, -1)], tint=(.20, .34, .46), lod='.55,.22,.07')
