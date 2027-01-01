"""the serpent of the sands: a rearing ribbon of a body, sails like hot silk, a crown of dark horns"""
from kit import *
from tide import coral
rng = np.random.default_rng(97)
SP = [(-.02, .05, -1.72), (.34, .09, -1.28), (.46, .13, -.72), (.10, .16, -.30), (-.40, .17, -.18), (-.52, .19, .30), (-.10, .24, .58), (.17, .56, .40), (.13, 1.10, .04), (.02, 1.62, -.10), (0, 2.06, .08), (0, 2.26, .38)]
R = [.018, .050, .080, .104, .122, .134, .142, .140, .128, .110, .096, .086]
UP = [(0, 1, 0)] * 6 + [(-.3, 1, -.1), (-.2, .75, -.75), (0, .2, -1), (0, .1, -1), (0, .6, -.8), (0, 1, -.3)]
def clay(h=.011):
    k = int(np.ceil(.85 / h)); c = Clay((-k * h, -.06, -1.85), (.85, 2.70, 1.35), h); a = c.add; a(SP, R, 0, [(1, 1)] * 12, n=120, name='trunk', mirror=False)
    a([(0, 2.22, .34), (0, 2.34, .50), (0, 2.30, .74), (0, 2.22, 1.00)], [.09, .125, .095, .040], .04, [(1.05, .95), (1.15, .85), (1.0, .75), (1.0, .8)], n=24, name='head'); a([(0, 2.18, .42), (0, 2.14, .66), (0, 2.12, .92)], [.06, .055, .026], .02, (1.1, .6), n=14, name='jaw'); a([(.055, 2.38, .56), (.085, 2.37, .68)], [.032, .022], .02, name='head', side=1) if 0 else None; return c.smooth(1)
def parts(c):
    L = []; add = put(L); S = Sleeve(c, SP, up=UP, reach=.4); bl = lambda P, w, bn, nm, both=1, th=.24, up=(0, 1, .2), mat='plate', n=12, **x: add(blade(P, w, th, n, up, mat, bn, nm), both, **x)
    # a mane of fins down the spine, each a blade of silk
    fr = c.frame if 0 else None; Q = [catmull(SP, np.array([u]))[0] for u in np.linspace(0, 1, 60)] if 'catmull' in globals() else None
    N_ = 26; us = np.linspace(.10, .97, N_)
    for i, u in enumerate(us):
        r = S.at(np.array(u), np.array(0.), -.01); a, b = S.at(np.array(u - .01), np.array(0.), 0), S.at(np.array(min(u + .01, 1)), np.array(0.), 0); d = norm(b - a); o = norm(S.at(np.array(u), np.array(0.), .1) - r); l = (.16 + .30 * ss(.35, .85, u)) * (1 + .22 * np.sin(i * 2.4)); add(blade([tuple(r), tuple(r + o * l * .45 - d * l * .25), tuple(r + o * l * .75 - d * l * .85), tuple(r + o * l * .82 - d * l * 1.6)], [l * .22, l * .30, l * .20, 0], .10, 12, tuple(np.cross(d, o)), 'fin', 'auto', 'fin'), 0, auto=1)
    # belly plates
    t = np.linspace(0, 1, 5)[:, None]; v = np.linspace(-1, 1, 9)[None]; av = np.abs(v)
    for i, u in enumerate(np.linspace(.975, .16, 40)): add(lay(S, u - t * .026 - .006 * (1 - av) * t, np.pi + v * .85, .004 + .014 * t ** 1.4, .008, .006, mat='bone', bone='auto', name='belly'), 0, key='belly%d' % (i % 4), auto=1)
    # collar: long fins thrown back from the jaw
    for i, (a, l, w) in enumerate([(.30, .74, .085), (.85, .86, .095), (1.45, .74, .085), (2.05, .52, .066)]): o = A(np.sin(a), np.cos(a), 0); r = A(0, 2.24, .40) + o * .085; add(blade([tuple(r), tuple(r + o * l * .42 + A(0, .02, -.10)), tuple(r + o * l * .74 + A(0, .02, -.36)), tuple(r + o * l * .86 + A(0, -.02, -.74))], [w * .5, w, w * .8, 0], .10, 16, tuple(np.cross(o, (0, 0, 1))), 'fin', 'collL', 'collar'), 1)
    # head: brow blades, nose ridge, cheek fins, coral crown, teeth
    bl([(0, 2.27, 1.04), (0, 2.38, .86), (0, 2.46, .62), (0, 2.46, .38), (0, 2.36, .10)], [.022, .055, .080, .075, 0], 'head', 'face', 0, .36); bl([(.05, 2.34, .90), (.105, 2.42, .70), (.16, 2.46, .44), (.22, 2.50, .08)], [.014, .040, .050, 0], 'head', 'brow', 1, .4, (.5, 1, 0)); bl([(.055, 2.22, .96), (.115, 2.24, .72), (.150, 2.26, .46), (.24, 2.24, .16)], [.018, .046, .060, 0], 'head', 'cheek', 1, .3, (1, .2, 0)); bl([(.022, 2.09, .94), (.075, 2.10, .72), (.115, 2.14, .48), (.17, 2.10, .24)], [.018, .036, .042, 0], 'jaw', 'jawp', 1, .3, (1, -.4, 0))
    bl([(.07, 2.44, .42), (.17, 2.66, .22), (.24, 2.92, -.08), (.22, 3.14, -.40)], [.034, .050, .036, 0], 'head', 'horn', 1, .7, (0, .3, 1), 'horn', 18); bl([(.11, 2.40, .36), (.26, 2.52, .14), (.38, 2.60, -.14)], [.026, .034, 0], 'head', 'horn', 1, .7, (0, .3, 1), 'horn', 12); [bl([(0, 2.44 - .02 * i, .70 - .16 * i), (0, 2.58 - .01 * i, .62 - .20 * i), (0, 2.70 + .02 * i, .46 - .26 * i)], [.022, .030, 0], 'head', 'horn', 0, .6, (1, 0, 0), 'horn', 8) for i in range(4)]
    e = ball((0, 0, 0), .040, 12, 8, 'eye', 'head', 'eye', (.6, .7, 1.1)); e.V = e.V + A(.098, 2.355, .72); add(e, 1)
    for i in range(6): z = .98 - .055 * i; x = .030 + .013 * i; [add(blade([(x, 2.215, z), (x * 1.05, 2.175, z + .01), (x, 2.13 - .015 * (i == 1) * 2, z + .012)], [.013, .012, 0], .8, 5, (0, 0, 1), 'tooth', 'head', 'tooth'), 1)]; add(blade([(x * .85, 2.13, z - .025), (x * .9, 2.165, z - .02), (x * .85, 2.20, z - .015)], [.010, .010, 0], .8, 5, (0, 0, 1), 'tooth', 'jaw', 'tooth'), 1)
    for x, a, b, bn in [(.04, (.30, 2.10, 1.18), (.62, 1.70, 1.12), 'wh1L')]: add(sweep([(x, 2.24, 1.0), a, (.48, 1.98, 1.20), b], [.014, .012, .009, 0], n=22, sides=6, mat='horn', bone=bn, name='whisker'), 1)
    [add(tongue(tuple(A(.03 + .03 * i, 2.40 - .03 * i, .28 - .03 * i)), (.2 + .25 * i, .5, -1), .95 - .1 * i, .060, (0, -.12, 0), None, .16, 16, .16, 1, 'flame', 'collL', 'mane', rng), 1) for i in range(4)]
    # tail fan
    [add(blade([tuple(A(*SP[0]) + A(0, .02, .10)), tuple(A(*SP[0]) + A(np.sin(a) * .26, .06 + np.cos(a) * .26, -.16)), tuple(A(*SP[0]) + A(np.sin(a) * .40, .10 + np.cos(a) * .42, -.46)), tuple(A(*SP[0]) + A(np.sin(a) * .42, .12 + np.cos(a) * .44, -.82))], [.03, .10, .08, 0], .08, 14, (np.cos(a), -np.sin(a), 0), 'fin', 'tl0', 'fan'), 0) for a in (-1.3, -.65, 0, .65, 1.3)]; return L
UB = np.linspace(0, 1, 12)
B = [('hips', None, SP[6])] + [(f'tl{i}', f'tl{i + 1}' if i < 5 else 'hips', SP[i + 1]) for i in range(5, -1, -1)] + [('nk1', 'hips', SP[7]), ('nk2', 'nk1', SP[8]), ('nk3', 'nk2', SP[9]), ('neck', 'nk3', SP[10]), ('head', 'neck', (0, 2.24, .36)), ('jaw', 'head', (0, 2.18, .44))] + [(n + s, 'head', tuple(A(*v) * A(q, 1, 1))) for s, q in (('L', 1), ('R', -1)) for n, v in [('coll', (.05, 2.26, .36)), ('wh1', (.04, 2.24, 1.0))]]
NM = ['tl0', 'tl1', 'tl2', 'tl3', 'tl4', 'tl5', 'hips', 'nk1', 'nk2', 'nk3', 'neck']
def start(n, V):
    if n in ('head', 'jaw'): return {n: 1.}
    P_ = A(*SP); best = np.full(len(V), 9e9); u = np.zeros(len(V))
    for i in range(11): a, b = P_[i], P_[i + 1]; t = np.clip(((V - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1); d = np.linalg.norm(V - a - t[:, None] * (b - a), axis=1); m = d < best; best[m] = d[m]; u[m] = (i + t)[m]
    W = {}; f = np.clip(u, 0, 10.0)
    for i, nm in enumerate(NM): W[nm] = np.clip(1 - np.abs(f - i - (.35 if i > 5 else .15)), 0, 1)
    s = sum(W.values()) + 1e-9; return {k: v / s for k, v in W.items()}
CR = [(0, '#2c1208'), (.3, '#7a3a14'), (.55, '#cc8432'), (.8, '#f4d08a'), (1, '#fff8e4')]
P = Pal(CR=CR, HD=[(0, '#241008'), (.5, '#8a4a1c'), (1, '#dca04a')], HN=[(0, '#1a0c0a'), (.4, '#5a2014'), (.75, '#d8602a'), (1, '#ffe0a0')], FL=[(0, '#7a1e08'), (.4, '#e06a1c'), (.75, '#ffc85a'), (1, '#fff6d8')], BN=('#8a6038', '#e0c08a', '#fff2d4', '#ffffff'), EY=[(0, '#ffffff'), (.35, '#fff0a0'), (.7, '#ff9020'), (1, '#5a1404')], EM='#ffb03c', gem='#ffe08a', glow=.5, hair=.35)
hide = lambda k, i, sd: scales(i, i.p, lambda Q_: np.full(len(Q_), .034), lambda Q_, N: flow(Q_), P.HD, edge='#ffe0a0')
def flow(Q_):
    P_ = A(*SP); best = np.full(len(Q_), 9e9); D = np.zeros_like(Q_)
    for i in range(11): a, b = P_[i], P_[i + 1]; t = np.clip(((Q_ - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1); d = np.linalg.norm(Q_ - a - t[:, None] * (b - a), axis=1); m = d < best; best[m] = d[m]; D[m] = -norm(b - a)
    return D
def extra(k, i, sd):
    if i.mat == 'fin':
        a, b = i.ab[:, 0], i.ab[:, 1]; y = np.abs((b * 2) % 1 - .5) * 2; ray = np.abs(((y * 5 + a * .4 + sd) % 1) - .5) * 2; n = noise(np.stack([a * 6, y * 3, a * 0 + sd], 1), 2.2, 3); v = ss(.72, .98, ray); c = ramp(np.clip(a * .85 + (n - .5) * .45 + .06, 0, 1), [(0, '#5a1c0a'), (.32, '#b4481a'), (.66, '#f0a040'), (1, '#fff0c0')]); c = mixc(c, hexc('#fff0c8'), v * .55 * (1 - a * .4)); c = mixc(c, hexc('#ff5a1c'), ss(.70, 1., a) * .55); return .003 * v - .002 * (1 - v), c, .30 - .1 * v, np.zeros(len(a)), .10 * ss(.55, 1, a) + .08 * v * a
if __name__ == '__main__':
    c = clay(); L = parts(c)
    for l in L:
        p = l[0] if isinstance(l, tuple) else l
        if getattr(p, 'x', {}).pop('auto', 0): W = start('body', p.V.reshape(-1, 3).mean(0)[None] if not p.name.startswith('fin') else p.V.reshape(-1, 3)[:1]); p.bone = max(W, key=lambda k: W[k][0])
    S = [(c, 'body', 5200, None)]
    if '-l' in sys.argv: look_(S, L, 'sr', [(.55, .15), (1.4, .05), (0, .05), (2.6, .25)], (0, 1.4, -.1), 7.2); sys.exit()
    build('serp', B, S, L, start, paintall(P, hide, extra), dens=dict(body=1., fin=.8, collar=1.2, face=1.6), size=2048, eyes=[(s * .115, 2.355, .74) for s in (1, -1)], tint=(.36, .20, .20), lod='.85,.35,.10')
