"""the rock ram: a mountain goat of slate, horns like two galaxies, crystal in the coils"""
from quadkit import *
rng = np.random.default_rng(31)
SP = [(0, 1.18, -.62), (0, 1.26, -.44), (0, 1.22, -.16), (0, 1.17, .12), (0, 1.20, .38), (0, 1.40, .58), (0, 1.64, .72), (0, 1.80, .80)]
F = [(.155, 1.12, .40), (.175, .84, .22), (.175, .50, .30), (.175, .17, .275), (.175, .02, .40)]; Bk = [(.12, 1.18, -.46), (.175, .82, -.34), (.170, .52, -.66), (.170, .18, -.60), (.170, .02, -.48)]; TL = [(0, 1.27, -.62), (0, 1.33, -.74), (0, 1.30, -.88)]; HP = [(0, 1.24, -.46), (0, 1.23, -.14), (0, 1.20, .20)]; NK = [(0, 1.34, .54), (0, 1.58, .70)]
def hd(c):
    a = c.add; a([(0, 1.86, .80), (0, 1.88, .90), (0, 1.82, 1.00)], [.095, .100, .078], .05, (.92, 1), n=12, name='head'); a([(0, 1.80, 1.00), (0, 1.70, 1.12), (0, 1.62, 1.21), (0, 1.585, 1.255)], [.076, .060, .048, .042], .04, [(.9, 1), (.84, 1.05), (.92, 1), (1, .9)], n=20, name='head'); a([(.040, 1.90, .96), (.075, 1.875, 1.00), (.060, 1.83, 1.05)], [.024, .026, .010], .018, n=10, name='head'); a([(.072, 1.835, 1.015), (.092, 1.83, 1.02)], [.017, .016], .008, cut=1, name='head'); a([(.026, 1.605, 1.275), (.018, 1.615, 1.24)], [.010, .006], .006, cut=1, name='head'); a([(0, 1.585, 1.17), (0, 1.555, 1.24)], [.040, .034], .03, (1, .7), n=8, name='head')
def clay(h=.0085): return qclay((-.5, -.03, -1.05), (.46, 2.05, 1.36), h, SP, [.13, .185, .165, .215, .240, .175, .125, .105], [(.88, 1), (.86, 1.02), (.80, 1), (.76, 1.1), (.76, 1.16), (.8, 1.1), (.86, 1), (.9, 1)], F, Bk, TL, [.055, .05, .012], m=.92, mw=1.12, hoof=True, extra=hd)
def parts(c):
    L = []; add = put(L); S = Sleeve(c, SP, reach=.5)
    # horns: a wide coil that opens outward, ridged, with crystal growing from it
    def coil(t): q_ = np.radians(72 + 385 * t); r = .235 * (1 - t) ** .60 + .045; return A(.060 + .10 * t + .20 * t ** 2.2, 1.835 + r * np.sin(q_), .775 + r * np.cos(q_))
    u = np.linspace(0, 1, 30); Pc = np.array([coil(t) for t in u]); Pc += (A(.052, 1.945, .905) - Pc[0]) * (1 - u[:, None] * .2); add(sweep(Pc, np.interp(u, [0, .15, .6, 1], [.070, .074, .046, .004]), np.array([[1, 0], [.72, .62], [0, .82], [-.8, .5], [-.95, 0], [-.8, -.5], [0, -.82], [.72, -.62]]), n=44, up=(1, 0, 0), mat='horn', bone='head', name='horn'), 1)
    for i in (9, 14, 19, 24): o = Pc[i]; d = norm(o - A(o[0] * .8, 1.84, .78)); [add(sweep([o - e * .02, o + e * l * .6, o + e * l], [.017 * l / .12, .021 * l / .12, 0], n=5, sides=5, mat='crystal', bone='head', name='crys'), 1, hard=1) for e, l in [(norm(d + A(.4, .2, 0)), .13), (norm(d + A(-.1, .4, .5)), .09), (norm(d + A(.3, -.3, -.4)), .08)]]
    b = lambda P, w, nm, bone='head', up=(.6, .7, .3), th=.24, mat='stone', n=10, both=1: add(blade(P, w, th, n, up, mat, bone, nm), both)
    b([(.012, 1.86, 1.050), (.060, 1.885, 1.010), (.115, 1.870, .930), (.165, 1.885, .82)], [.010, .024, .026, 0], 'brow', mat='horn'); b([(0, 1.62, 1.262), (0, 1.74, 1.150), (0, 1.86, 1.030), (0, 1.99, .93)], [.012, .030, .040, .010], 'nose', up=(0, .7, .7), mat='horn', both=0); b([(.070, 1.88, .87), (.165, 1.86, .84), (.27, 1.80, .80)], [.018, .038, 0], 'ear', 'earL', (.2, 1, .3), .2, 'hide', 8)
    e = ball((.080, 1.835, 1.022), .0185, 10, 7, 'eye', 'head', 'eye', (.5, .6, 1.25)); add(e, 1)
    [add(tongue((x, 1.565 - .02 * i, 1.20 - .035 * i), (x * 3, -1, -.12), .30 - .04 * i, .034, (0, .05, -.4), (1, 0, 0), .1, 8, .3, 1, 'fur', 'jaw', 'beard', rng), int(x > 0)) for i, x in enumerate([0, .022, .040])]
    # slate: plates on neck, back, shoulder and hip, split like the mountain it came from
    for i, uu in enumerate(np.linspace(.90, .08, 13)):
        big = 1.0 if uu < .62 else .72
        for ph, w in [(0, .42), (.95, .50)]: add(tile(S, uu, max(.004, uu - .115 * big), ph, w, (.012, .060 * big), 6, 7, tip=3.2, keel=.018, thick=.022, rim=.009, mat='stone', bone='skin', name=f'slab{(i + int(ph > 0)) % 5}'), int(ph > 0), key=f'slab{(i + int(ph > 0)) % 5}')
        if i % 2 == 0: r = S.at(np.array(uu), np.array(0.), .02); d, t = S.dir(uu, 0); add(sweep([r, r + d * .10 - t * .02, r + d * (.17 + .05 * (i % 4 == 0)) - t * .07], [.030, .026, 0], n=5, sides=5, mat='crystal', bone='skin', name='crys'), 0, hard=1, stiff=1)
    Fa = Sleeve(c, [(.09, 1.36, .28), F[0], F[1]], up=(1, 0, 0), reach=.3, soft=1.); Fb = Sleeve(c, [F[1], F[2], F[3]], up=(1, 0, 0), reach=.2, soft=1.); Th = Sleeve(c, [(.08, 1.30, -.46), Bk[0], Bk[1]], up=(1, 0, 0), reach=.3, soft=1.); Tb = Sleeve(c, [Bk[1], Bk[2]], up=(1, 0, 0), reach=.2, soft=1.)
    for sl, u0, u1, a_, w, nm, bn in [(Fa, .02, .62, 0, 1.0, 'sh0', 'fscL'), (Fa, .44, .98, -.1, .9, 'sh1', 'fthL'), (Th, .02, .70, 0, 1.0, 'hp0', 'bthL'), (Fb, .02, .46, -.6, 1.2, 'gr0', 'fshL'), (Tb, .05, .85, -.6, 1.1, 'gr1', 'bshL')]: add(tile(sl, u0, u1, a_, w, (.012, .045), 9, 9, tip=2.8, keel=.022, thick=.020, rim=.009, mat='stone', bone=bn, name=nm), 1)
    for i in range(22): uu = .82 - .42 * rng.random(); ph = rng.uniform(1.5, 3.05); d, t = S.dir(uu, ph); add(tongue(S.at(np.array(uu), np.array(ph), -.02), norm(d * .35 - t * .25 + A(0, -.75, 0)), .30 * rng.uniform(.8, 1.15), .042, (0, -.05, -.05), tuple(np.cross(d, A(0, 1, .1))), .10, 7, .32, 1, 'fur', 'skin', 'ruff', rng, 1 if i % 2 else -1), 1)
    for q, bn in ((F, 'fpaL'), (Bk, 'bpaL')): [add(tongue((q[3][0] + .03 * i, q[3][1] + .06, q[3][2] - .02), (.4 * i, -.6, -1 + .3 * abs(i)), .15, .026, (0, -.2, 0), None, .1, 6, .3, 0, 'fur', bn, 'tuft', rng), 1) for i in (-1, 0, 1)]
    [add(tongue(TL[1], (.2 * i, .2, -1), .24, .035, (0, -.3, 0), None, .1, 7, .3, 1, 'fur', 'tl0', 'tuft', rng), int(i > 0)) for i in (0, 1)]
    hoofs(add, F, Bk, .72); return L
B = qbones(HP, F, Bk, TL, (0, 1.80, .82), (0, 1.70, .98), (.07, 1.88, .87), NK); start = qstart(HP, F, Bk, TL, NK, (.40, .60, 1.14, 1.32))
CO = [(0, '#1c1a20'), (.3, '#403c46'), (.55, '#6e6870'), (.8, '#a49c9c'), (1, '#e4dcd0')]
P = Pal(HD=CO, FL=[(0, '#3a3438'), (.35, '#746a68'), (.7, '#c4b8a8'), (1, '#fff6e4')], HN=[(0, '#1e1a1e'), (.35, '#4a4048'), (.65, '#8a7a6e'), (1, '#e8d8b8')], ST=[(0, '#2e2c36'), (.35, '#5a5662'), (.65, '#8e8890'), (1, '#d4ccc4')], moss=('#2a4a22', '#5a8a34', '#a8d060'), XT=[(0, '#1a9a6a'), (.5, '#6affb0'), (1, '#f0fff4')], EY=[(0, '#ffffff'), (.4, '#c8ffd8'), (1, '#28c070')], EM='#6affb0', gem='#8dffb0', HF=('#0c0c10', '#26242a', '#5a565c'), hair=0., glow=.25)
flow = lambda P_, N: norm(np.tile(A(0, -.45, -1.), (len(P_), 1)) * (1 - ss(1.1, .85, P_[:, 1]))[:, None] + A(0, -1, -.1) * ss(1.1, .85, P_[:, 1])[:, None])
def hide(k, i, sd): o = list(furskin(i, i.p, lambda P_: np.clip(.036 - .018 * ss(.95, .4, P_[:, 1]) - .018 * ss(.92, 1.05, P_[:, 2]), .013, .05) * (1.4 if Q else 1), flow, CO)); n = ss(1.23, 1.27, i.P[:, 2]); o[1] = mixc(o[1], hexc('#141218'), n * .9); return o
if __name__ == '__main__':
    c = clay(); L = parts(c); S = [(c, 'body', 6400, None)]
    if '-l' in sys.argv: look_(S, L, 'ra', [(1.4, .04), (.55, .06), (0, 0), (2.5, .25)], (0, 1.12, .05), 4.9); sys.exit()
    build('ram', B, S, L, start, paintall(P, hide), dens=dict(body=.9, stone=1.3, horn=1.3, crys=1.2, fur=1.), size=2048, eyes=[(s * .088, 1.837, 1.03) for s in (1, -1)], tint=(.26, .25, .36), lod='.55,.22,.07')
