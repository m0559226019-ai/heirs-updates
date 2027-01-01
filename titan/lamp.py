"""the lost lantern: a hooded spirit of iron and glass, a flame for a heart, long sleeves of smoke and silk"""
from kit import *
rng = np.random.default_rng(21)
def clay(h=.011):
    k = int(np.ceil(.5 / h)); c = Clay((-k * h, .5, -.5), (.5, 2.9, .5), h); a = c.add; a([(0, 1.02, -.02), (0, 1.30, .0), (0, 1.56, .02), (0, 1.74, .0)], [.045, .085, .115, .060], 0, [(1.1, .8), (1.2, .78), (1.35, .72), (1, 1)], n=24, name='trunk'); a([(.12, 1.64, .0), (.24, 1.60, .0), (.33, 1.34, .03), (.36, 1.16, .05)], [.05, .052, .038, .030], .03, n=20, name='ar'); a([(.36, 1.16, .05), (.37, .98, .12), (.36, .84, .20)], [.032, .030, .020], .02, n=12, name='fo'); return c.smooth(1)
def parts(c):
    L = []; add = put(L); bl = lambda P, w, bn, nm, both=1, th=.24, up=(0, 1, .2), mat='plate', n=12, **x: add(blade(P, w, th, n, up, mat, bn, nm), both, **x); cy = A(0, 2.02, .02)
    # the lantern: six posts, panes of glass, a roof of three tiers that ends in a hook
    post = [(.118, -.22), (.150, -.02), (.128, .20)]
    for i in range(6):
        a = (i + .5) / 6 * 2 * np.pi; d = A(np.sin(a), 0, np.cos(a)); (d[0] > -1e-6) and add(sweep([tuple(cy + d * r + A(0, y, 0)) for r, y in post], [.013, .016, .013], n=9, sides=5, mat='gold', bone='head', name='post'), int(d[0] > 1e-6)); a1 = (i + 1.5) / 6 * 2 * np.pi; d1 = A(np.sin(a1), 0, np.cos(a1))
        am = (i + 1) / 6 * 2 * np.pi; dm = A(np.sin(am), 0, np.cos(am)); N1 = np.array([[cy + (d * (1 - t) + d1 * t) * np.interp(y, [-.22, -.02, .20], [.113, .144, .122]) + A(0, y, 0) for t in np.linspace(0, 1, 5)] for y in np.linspace(.19, -.21, 7)])
        class C_:
            def grad(q, Y, dm=dm): return np.tile(dm, (len(np.reshape(Y, (-1, 3))), 1))
        (dm[0] > -1e-6) and add(plate(C_(), N1, .006, 0, .003, snapit=False, mat='glass', bone='head', name='pane%d' % (i % 3)), int(dm[0] > 1e-6))
    for j, (y, r0, r1, dy, n_) in enumerate([(.19, .05, .255, -.095, 6), (.27, .03, .185, -.065, 6), (.34, .02, .118, -.045, 6)]):
        for i in range(n_):
            a = (i + .5 * 0) / n_ * 2 * np.pi; w = np.pi / n_ * 1.05; t = np.linspace(0, 1, 7)[:, None]; v = np.linspace(-1, 1, 9)[None]; rr = (r0 + (r1 - r0) * t ** .85) * (1 + .10 * np.abs(v) ** 2 * t) + .050 * np.abs(v) ** 4 * t; yy = y + .085 - .085 * t ** .6 + dy * t ** 2 + .075 * t ** 3 * np.abs(v) ** 3; X = np.stack([np.sin(a + w * v) * rr, yy + 0 * v, np.cos(a + w * v) * rr], -1) + cy
            class D_:
                def grad(q, Y): q_ = np.reshape(Y, (-1, 3)) - cy; return norm(q_ * A(1, 0, 1) * .6 + A(0, 1, 0) * np.linalg.norm(q_ * A(1, 0, 1), axis=1, keepdims=True))
            (np.sin(a) > -1e-6) and add(plate(D_(), X, .010, .010 * (1 - np.abs(v)), .005, snapit=False, mat='plate', bone='head', name=f'roof{j}'), int(np.sin(a) > 1e-6 and abs(np.cos(a)) < .999), trim=.008, rmax=.020, key=f'roof{j}')
    add(sweep([(0, 2.42, .02), (0, 2.58, .02), (0, 2.72, -.04), (0, 2.76, -.16), (0, 2.68, -.24), (0, 2.60, -.20)], [.030, .020, .018, .016, .012, 0], n=22, sides=7, mat='gold', bone='head', name='hook')); [add(ball((0, 2.46 + .05 * i, .02), .036 - .008 * i, 12, 7, 'gold', 'head', 'bead', (1, .55, 1))) for i in range(3)]
    add(sweep([(0, 1.765, .02), (0, 1.79, .02), (0, 1.815, .02)], [.10, .150, .125], n=6, sides=12, mat='gold', bone='head', name='base'))
    # the flame that is its face: a core and five tongues, two eyes that burn
    add(ball((0, 1.97, .02), .062, 16, 12, 'core', 'head', 'flame0', (1, 1.5, 1))); [add(tongue((.02 * np.sin(a), 1.94, .02 + .02 * np.cos(a)), (.35 * np.sin(a), 1, .35 * np.cos(a)), .24, .034, (0, .05, 0), None, .2, 8, .5, 0, 'flame', 'head', 'wick', rng), 0) for a in np.arange(5) / 5 * 6.283]; e = [add(ball((.036, 1.985, .080), .015, 10, 7, 'eye', 'head', 'eye', (.8, 1.5, .6)), 1)]
    # shoulders: three layered blades a side; a collar of points
    for i in range(3): bl([(.10 + .03 * i, 1.70 - .03 * i, .02), (.24 + .05 * i, 1.74 - .045 * i, .02), (.38 + .05 * i, 1.74 - .09 * i, -.02), (.52 + .03 * i, 1.84 - .16 * i, -.08)], [.04, .085, .070, 0], 'arL', 'pauld%d' % i, 1, .22, (.3, 1, 0), 'plate', 14)
    S = Sleeve(c, [(0, 1.02, -.02), (0, 1.30, .0), (0, 1.56, .02), (0, 1.74, .0)], up=(0, 0, 1), reach=.35); [add(tile(S, .90 - .22 * i, .90 - .22 * i - .30, ph, .52, (.008, .030), 7, 7, tip=2.2, keel=.018, thick=.010, rim=.006, mat='plate', bone='chest' if i < 2 else 'hips', name=f'breast{i}'), int(ph > 0), trim=.008, rmax=.018) for i in range(3) for ph in (0, .9, 1.9)]
    # long robe: tongues of cloth that fall and never touch the ground; sleeves that hang past the hands
    for r, (n_, l, w, y0) in enumerate([(9, 1.05, .125, 1.16), (8, .86, .105, 1.26)]):
        for i in range(n_): a = (i + .5 * r) / n_ * 2 * np.pi; d = A(np.sin(a), 0, np.cos(a)); (d[0] > -1e-6) and add(tongue(tuple(A(0, y0, 0) + d * A(.085, 0, .065)), tuple(d * (.34 + .10 * r) + A(0, -1, -.10)), l * rng.uniform(.9, 1.1), w, tuple(d * .10 + A(0, -.05, -.10)), tuple(np.cross(d, (0, 1, 0))), .07, 14, .10, 1, 'cloth', 'hips', f'robe{r}', rng, prof=(.5, .8, 1, .98, .84, .55, 0)), int(d[0] > 1e-6))
    for j in range(4): a = j / 4 * 6.283 + .4; d = A(np.sin(a), 0, np.cos(a)); add(tongue(tuple(A(.365, .99, .11) + d * .034), tuple(d * .25 + A(.05, -1, .0)), .62 - .05 * j, .062, (0, -.05, -.10), None, .10, 11, .10, 1, 'cloth', 'foL', 'sleeve', rng, prof=(.5, .8, 1, .98, .84, .55, 0)), 1)
    for j in range(4): a = -.5 + .32 * j; o = A(.362, .85, .20); d = norm(A(np.sin(a) * .5, -.72, .55 + .1 * np.cos(a))); add(sweep([o, o + d * .09, o + d * .17 + A(0, -.02, 0), o + d * .25 + A(0, -.06, -.02)], [.014, .012, .009, 0], n=9, sides=6, mat='claw', bone='haL', name='finger'), 1)
    # a little lantern on a chain from the right hand side, a ring of cold light behind
    add(place(ring(.40, .009, 64, 5, 1, 'gold', 'halo', 'halo'), rotm((1, 0, 0), 0.), A(0, 2.02, -.16)), rep=10); [add(blade([tuple(A(0, 2.02, -.16) + d * .42), tuple(A(0, 2.02, -.16) + d * .48), tuple(A(0, 2.02, -.16) + d * (.66 if i % 2 == 0 else .55))], [.008, .020, 0], .3, 5, (0, 0, 1), 'crystal', 'halo', 'ray'), hard=1) for i in range(12) for d in [A(np.sin(i / 12 * 6.283), np.cos(i / 12 * 6.283), 0)]]
    return L
B = [('hips', None, (0, 1.14, 0)), ('chest', 'hips', (0, 1.42, .01)), ('neck', 'chest', (0, 1.72, .01)), ('head', 'neck', (0, 1.80, .02)), ('halo', 'head', (0, 2.02, -.16))] + [(n + s, p + s if p != 'chest' else p, tuple(A(*v) * A(q, 1, 1))) for s, q in (('L', 1), ('R', -1)) for n, p, v in [('ar', 'chest', (.15, 1.63, 0)), ('fo', 'ar', (.36, 1.16, .05)), ('ha', 'fo', (.36, .86, .19))]]
def start(n, V):
    if n == 'trunk': k = ss(1.24, 1.44, V[:, 1]); return dict(hips=1 - k, chest=k)
    return {n + 'L': 1.}
CR = [(0, '#14100c'), (.3, '#3a2c1c'), (.55, '#7a5a2c'), (.8, '#d8aa54'), (1, '#fff0c0')]
P = Pal(CR=CR, HD=[(0, '#120e14'), (.5, '#2a2230'), (1, '#4a3e50')], HN=CR, FL=[(0, '#ff6a10'), (.4, '#ffb040'), (.75, '#ffe89a'), (1, '#ffffff')], XT=[(0, '#ff9a2c'), (.5, '#ffd880'), (1, '#ffffff')], EY=[(0, '#ffffff'), (1, '#ffffff')], EM='#ffb84a', gem='#fff0b0', HF=('#120e10', '#3a3038', '#8a7a78'), glow=.6, hair=.9)
hide = lambda k, i, sd: OUT(i, .002 * noise(i.P, 30, 3), ramp(np.clip(noise(i.P, 18, 4) * .7 + .1, 0, 1), P.HD), .6, 0, 0)
def extra(k, i, sd):
    if i.mat == 'glass':
        st = i.st if i.p.x.get('top') else i.m2; q = i.P; n = noise(q, 7, 4); m = ss(.018, .006, i.ed) if i.p.x.get('top') else 0 * n; e, _, _ = vorc(q + (noise(q, 9, 2)[:, None] - .5) * .05, 11, 3); ld = ss(.07, .03, e); g = np.clip(1 - np.linalg.norm(q - A(0, 1.97, .02), axis=1) / .30 + (n - .5) * .5, 0, 1); c = ramp(g, [(0, '#8a3a10'), (.4, '#f08a24'), (.7, '#ffd070'), (1, '#ffffff')]); dk = np.maximum(ld, m); c = mixc(c, hexc('#1a120c'), dk); return .004 * dk, c, .10 + .4 * dk, .6 * dk, (.30 + .6 * g) * (1 - dk)
    if i.mat == 'cloth':
        a, b = i.ab[:, 0], i.ab[:, 1]; y = np.abs((b * 2) % 1 - .5) * 2; n = noise(i.P, 5, 4); wv = noise(i.P * A(40, 6, 40), 1, 2); fo = np.sin(y * 9 + n * 4) * .5 + .5; c = ramp(np.clip(.16 + .42 * a + (n - .5) * .4 + fo * .12, 0, 1), [(0, '#140f1e'), (.35, '#2c2340'), (.65, '#5a4468'), (.88, '#d08a50'), (1, '#ffe0a0')]); hem = ss(.80, .88, y) * ss(.05, .2, a); c = mixc(c, ramp(np.clip(.4 + n * .5, 0, 1), [(0, '#8a5a20'), (1, '#ffdc8c')]), hem); return .003 * fo + .002 * wv + .002 * hem, c, .72 - .35 * hem, .8 * hem, .55 * ss(.72, 1, a) * (.4 + n) + .06 * hem
if __name__ == '__main__':
    c = clay(); L = parts(c); S = [(c, 'body', 2000, None)]
    if '-l' in sys.argv: look_(S, L, 'lm', [(.45, .1), (1.4, .05), (0, .05), (2.6, .25)], (0, 1.45, 0), 6.0); sys.exit()
    build('lamp', B, S, L, start, paintall(P, hide, extra), dens=dict(body=.5, glass=1.6, roof0=1.4, roof1=1.3, plate=1.1, robe0=.9), size=2048, eyes=[(s * .036, 1.985, .09) for s in (1, -1)], tint=(.34, .24, .34), lod='.8,.32,.10')
