"""the snow moth: a slip of a body in white fur, four wings cut like stained ice, long silk behind"""
from kit import *
SP = [(0, 1.62, -.86), (0, 1.74, -.52), (0, 1.88, -.20), (0, 2.02, .06), (0, 2.10, .24)]
def clay(h=.010):
    k = int(np.ceil(.3 / h)); c = Clay((-k * h, 1.3, -1.05), (.3, 2.5, .7), h); a = c.add; a(SP, [.016, .062, .085, .100, .070], 0, [(1, 1)] * 5, n=60, name='trunk'); a([(0, 2.14, .28), (0, 2.18, .36), (0, 2.12, .44)], [.062, .068, .034], .02, (1.0, .95), n=14, name='head'); return c.smooth(1)
def sail(root, out, n_ang, R, name, bones, k=.05, W=15, H=13, wave=.0, notch=0.):
    """a wing: rays from the root, the rim cut by R(angle)"""
    a = np.linspace(0, 1, W); t = np.linspace(0, 1, H); e1, e2, nm = out; an = n_ang[0] + (n_ang[1] - n_ang[0]) * a; r = np.array([R(x) for x in a]); X = np.zeros((H, W, 3))
    for i, q in enumerate(t): d = np.cos(an)[:, None] * e1 + np.sin(an)[:, None] * e2; X[i] = root + d * (r * (.03 + .97 * q))[:, None] + nm * (np.sin(q * np.pi * .9) * k + .018 * np.sin(a * np.pi * 5) * q)[:, None] * r[:, None]
    class C_:
        def grad(q, Y): return np.tile(nm, (len(np.reshape(Y, (-1, 3))), 1))
    p = plate(C_(), X, .010, 0, .004, snapit=False, mat='sail', bone=bones, name=name); return p
def parts(c):
    L = []; add = put(L); S = Sleeve(c, SP, reach=.35); rng = np.random.default_rng(8); bl = lambda P, w, bn, nm, both=1, th=.24, up=(0, 1, .2), mat='plate', n=12, **x: add(blade(P, w, th, n, up, mat, bn, nm), both, **x)
    def cut(pts):
        x, y = map(np.array, zip(*pts))
        def f(a):
            i = int(np.clip(np.searchsorted(x, a, side='right') - 1, 0, len(x) - 2)); u = np.clip((a - x[i]) / (x[i + 1] - x[i]), 0, 1); u = 1 - (1 - u) ** 2 if y[i] > y[i + 1] else u ** 2; return float(y[i] + (y[i + 1] - y[i]) * u)
        return f
    e1, e2 = norm(A(.92, .52, .10)), norm(A(-.18, .34, -.92)); nm = norm(np.cross(e2, e1)); e2 = norm(np.cross(e1, nm)) * np.sign(np.cross(e1, nm) @ e2)
    fore = sail(A(.05, 2.06, .10), (e1, e2, nm), (-.42, 1.02), cut([(0, 1.50), (.07, 2.10), (.15, 2.42), (.28, 1.50), (.37, 1.90), (.48, 1.20), (.57, 1.58), (.68, .98), (.77, 1.28), (.88, .78), (.95, .98), (1, .55)]), 'fore', 'waL', .06, 61, 15); add(fore, 1, chain=['waL', 'wbL'], cf=lambda V: np.linalg.norm(V - A(.05, 2.06, .10), axis=1) / 2.3, flex=.25)
    f1, f2 = norm(A(.86, -.12, -.40)), norm(A(-.30, -.70, -.72)); n2 = norm(np.cross(f2, f1)); f2 = norm(f2 - (f2 @ f1) * f1)
    hind = sail(A(.045, 1.98, -.04), (f1, f2, n2), (-.35, 1.10), cut([(0, .95), (.11, 1.42), (.24, 1.00), (.36, 1.52), (.49, 1.06), (.66, 2.45), (.78, 1.02), (.88, 1.20), (1, .50)]), 'hind', 'vaL', .05, 57, 15); add(hind, 1, chain=['vaL', 'vbL'], cf=lambda V: np.linalg.norm(V - A(.045, 1.98, -.04), axis=1) / 1.8, flex=.35)
    # ribs of silver along the leading edges, and hooks at the joints
    d0 = np.cos(-.42) * e1 + np.sin(-.42) * e2; d1 = np.cos(-.16) * e1 + np.sin(-.16) * e2; bl([A(.05, 2.07, .11), A(.05, 2.07, .11) + d0 * .8 + nm * .06, A(.05, 2.07, .11) + d0 * 1.4 + d1 * .14 + nm * .04, A(.05, 2.07, .11) + d1 * 2.22], [.022, .034, .026, 0], 'waL', 'rib', 1, .5, tuple(nm), n=16); bl([A(.05, 2.07, .11) + d0 * .78 + nm * .05, A(.05, 2.07, .11) + d0 * .96 - e2 * .16 + nm * .07, A(.05, 2.07, .11) + d0 * 1.02 - e2 * .40 + nm * .10], [.020, .030, 0], 'waL', 'hook', 1, .5, tuple(nm), 'crystal', 8, hard=1)
    # ruff of fur round the shoulders, rings of the belly, small face
    for i in range(15): a = i / 14 * np.pi; [add(tongue(tuple(S.at(.90 - .05 * r, a, -.012)), tuple(norm(S.dir(.88, a)[0] * .9 - S.dir(.88, a)[1] * (.35 + .3 * r) + A(0, -.1, 0))), .26 - .03 * r, .030, (0, -.12, 0), None, .12, 8, .4, 0, 'fur', 'chest', 'ruff', rng), int(0 < i < 14)) for r in range(3)]
    t = np.linspace(0, 1, 5)[:, None]; v = np.linspace(-1, 1, 13)[None]; av = np.abs(v)
    for i, u in enumerate(np.linspace(.60, .06, 9)): add(lay(S, u - t * .080 - .03 * (1 - av) * t, v * 2.9, .004 + .022 * t ** 1.4, .010, .006, mat='plate', bone='hips' if u > .35 else 'tl0', name=f'ring{i}'), 0, trim=.006, rmax=.016)
    bl([(0, 2.08, .47), (0, 2.18, .445), (0, 2.27, .36), (0, 2.36, .22)], [.012, .038, .036, 0], 'head', 'mask', 0, .36, (0, .4, 1)); e = ball((0, 0, 0), .040, 12, 8, 'eye', 'head', 'eye', (.45, .62, 1.05)); e.V = e.V @ rotm((1, 0, 0), -.5).T + A(.050, 2.168, .395); add(e, 1)
    # feathered horns, each a stem with teeth
    st = [(.022, 2.23, .40), (.12, 2.46, .44), (.30, 2.66, .34), (.52, 2.74, .14)]; Q_ = crom(np.array(st), 16); add(sweep(st, [.010, .010, .008, 0], n=16, sides=5, mat='gold', bone='anL', name='stem'), 1); [add(blade([tuple(Q_[i]), tuple(Q_[i] + d * l * .5 + A(0, .01, 0)), tuple(Q_[i] + d * l)], [.006, .011, 0], .3, 5, (0, .3, 1), 'feather', 'anL', 'comb0'), 1) for i in range(2, 16) for sgn in (1, -1) for l in [.15 * np.sin(np.pi * (i / 15) ** .8) + .03] for d in [norm(norm(Q_[min(i + 1, 15)] - Q_[i - 1]) * .7 + sgn * norm(np.cross(norm(Q_[min(i + 1, 15)] - Q_[i - 1]), (0, .3, 1))))]]
    for i, (x, y, z) in enumerate([(.06, 1.94, .16), (.065, 1.90, .06), (.06, 1.84, -.06)]): o = A(x, y, z); add(sweep([o, o + A(.12, -.08, .10 - .08 * i), o + A(.13, -.26, .10 - .10 * i), o + A(.08, -.44, .06 - .12 * i)], [.018, .014, .011, 0], n=12, sides=6, mat='horn', bone='chest', name='limb'), 1)
    for x, l, d in [(0, 1.5, (0, -.55, -1)), (.03, 1.35, (.16, -.62, -1))]: add(tongue((x, 1.66, -.80), d, l, .042, (0, -.10, 0), None, .16, 18, .10, 1, 'silk', 'tl0', 'silk0', rng), int(x > 0))
    return L
B = [('hips', None, (0, 1.86, -.22)), ('chest', 'hips', (0, 2.00, .04)), ('neck', 'chest', (0, 2.08, .20)), ('head', 'neck', (0, 2.13, .30)), ('jaw', 'head', (0, 2.12, .40)), ('tl0', 'hips', (0, 1.76, -.46)), ('tl1', 'tl0', (0, 1.66, -.78))]
for s, q in (('L', 1), ('R', -1)): m = A(q, 1, 1); B += [(n + s, p + s if len(p) == 2 else p, tuple(A(*v) * m)) for n, p, v in [('wa', 'chest', (.05, 2.06, .10)), ('wb', 'wa', (1.05, 2.62, .16)), ('va', 'chest', (.045, 1.98, -.04)), ('vb', 'va', (.62, 1.64, -.58)), ('an', 'head', (.022, 2.23, .40))]]
def start(n, V):
    if n == 'head': return {'head': 1.}
    z = V[:, 2]; a, b, c, d = tri([-.78, -.42, -.14, .10], z); return dict(tl1=a, tl0=b, hips=c, chest=d)
CR = [(0, '#5a80b4'), (.3, '#9ac0e8'), (.55, '#d0e8fa'), (.8, '#e8f4ff'), (1, '#ffffff')]
P = Pal(CR=CR, HD=[(0, '#8aa8d0'), (.5, '#dceafa'), (1, '#ffffff')], HN=[(0, '#26406a'), (.4, '#5a86b8'), (.75, '#b8dcf4'), (1, '#ffffff')], FL=[(0, '#7a98c8'), (.4, '#d0e2f6'), (.75, '#ffffff'), (1, '#ffffff')], FE=[(0, '#5a7ab0'), (.5, '#c0d8f4'), (1, '#ffffff')], XT=[(0, '#3a9ae8'), (.5, '#a8e4ff'), (1, '#ffffff')], EY=[(0, '#ffffff'), (.35, '#c0f0ff'), (.7, '#3aa0ff'), (1, '#123a80')], EM='#a9d8ff', gem='#e0f6ff', glow=.5, hair=.12, fe=.15)
hide = lambda k, i, sd: furskin(i, i.p, lambda Q_: np.full(len(Q_), .024), lambda Q_, N: np.tile(A(0, -.3, -1), (len(Q_), 1)), P.HD, 3)
def wing(i, sd):
    """panes between branching veins; eyes of light near the rim; frost along the cut edge"""
    st = i.st if i.p.x.get('top') else i.m2
    a, b = (i.ab[:, 0], i.ab[:, 1]) if i.ab is not None and len(i.ab) else (st[:, 0], st[:, 1])
def extra(k, i, sd):
    if i.mat == 'silk': o = list(strands(i, P.FL, int(k[-1]), glow=.25, g0=.4, freq=15)); return tuple(o)
    if i.mat != 'sail': return None
    if not i.p.x.get('top'): n = noise(i.P, 9, 3); return .001 * n, ramp(np.clip(n, 0, 1), [(0, '#7aa4d8'), (1, '#f0f8ff')]), .4, 0 * n, .1 * n
    st = i.st; W_, H_ = np.ptp(st[:, 0]) + 1e-6, np.ptp(st[:, 1]) + 1e-6; root = A(.05, 2.06, .10) if 'fore' in k else A(.045, 1.98, -.04); q = i.P - root; r = np.linalg.norm(q, axis=1); R = 2.25 if 'fore' in k else 2.2; ax = norm(A(.92, .52, .10)) if 'fore' in k else norm(A(.86, -.12, -.40)); an = np.arccos(np.clip((q @ ax) / (r + 1e-6), -1, 1)); t = r / R; w = noise(i.P, 2.4, 3) - .5; ray = np.abs(((an * 7.2 + w * .25) % 1) - .5) * 2; v1 = ss(.80 + .10 * t, .99, ray); cr = np.abs(((np.log(r + .12) * 4.2 + np.floor(an * 7.2 + w * .25) * .37 + w * .5) % 1) - .5) * 2; v2 = ss(.90, .995, cr) * ss(.18, .4, t); v = np.maximum(v1, v2 * .9); cell = noise(np.stack([np.floor(an * 7.2 + w * .25) * 3.1, np.floor(np.log(r + .12) * 4.2 + w * .5) * 1.7, r * 0 + sd], 1), 1., 1); n = noise(i.P, 9, 4); g = np.clip(.10 + t * .95 + (n - .5) * .35 + (cell - .5) * .35, 0, 1); c = ramp(g, [(0, '#2a5a9c'), (.22, '#5a9cdc'), (.45, '#a8d8f6'), (.7, '#e2f6ff'), (1, '#ffffff')]); pk = ss(.55, .75, cell) * ss(.3, .6, t); c = mixc(c, hexc('#d0b4ff'), pk * .40); E = 0 * r
    for th, rr, s_ in ([(.38, .62, .16), (.80, .50, .11)] if 'fore' in k else [(.45, .42, .11)]): d = np.hypot((an - th) * r, r - rr * R) / s_; c = mixc(c, hexc('#0e2450'), ss(1.25, 1.05, d) * ss(.80, .9, d)); c = mixc(c, hexc('#e8f8ff'), ss(.86, .78, d) * ss(.5, .56, d)); c = mixc(c, hexc('#3a8ae8'), ss(.54, .5, d)); E += ss(.86, .78, d) * ss(.5, .56, d) * .5 + ss(.22, .1, d) * .8
    c = mixc(c, hexc('#3a78c0'), v * .55); m = ss(.0, .035, i.ed) if hasattr(i, 'edge') else 1; return .004 * v - .001, np.clip(c, 0, 1), np.clip(.22 + .25 * (n - .3) + .1 * v, .05, 1), .25 * v, np.clip(E + .16 * v * t + .10 * pk, 0, 1)
if __name__ == '__main__':
    c = clay(); L = parts(c); S = [(c, 'body', 1800, None)]
    if '-l' in sys.argv: look_(S, L, 'mt', [(.35, .1), (1.4, .1), (0, .05), (2.6, .35)], (0, 2., -.1), 7.4); sys.exit()
    build('moth', B, S, L, start, paintall(P, hide, extra), dens=dict(body=.7, plate=1.1, sail=1.3, ruff=.7), size=2048, eyes=[(s * .062, 2.17, .42) for s in (1, -1)], tint=(.30, .32, .55), lod='.8,.32,.10')
