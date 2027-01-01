from sculpt import *
from kirin_body import body, head, hp, ZS
X = A(-1, 1, 1)
def parts(c, H, J, seed=5):
    rng = np.random.default_rng(seed); L = []; add = lambda p, both=0, bone=None: (L.append(p), p.x.update(both=int(both > 0)))[0]; h1 = lambda *q: [tuple(v) for v in hp(q)]; Hc = H
    sym = lambda row: np.vstack([row, (np.asarray(row, float) * X)[::-1][1 if abs(row[-1][0]) < 1e-9 else 0:]])
    # ---- the mask: one long blade from brow to nose, wings over the eyes, guards on cheek and jaw
    st = [(1.00, 2.90, .030), (1.10, 2.90, .092), (1.22, 2.845, .098), (1.32, 2.765, .066), (1.44, 2.690, .058), (1.54, 2.632, .062), (1.66, 2.575, .018)]; net = loft([h1((w, y - .012, z), (w * .5, y, z), (0, y + .01, z), (-w * .5, y, z), (-w, y - .012, z)) for z, y, w in st], 22, 11); v = np.abs(np.linspace(-1, 1, 11))[None]; add(plate(Hc, net, .020, np.repeat(.014 + .036 * (1 - v) ** 1.0, 22, 0), .012, mat='plate', bone='head', name='mask'))
    def free(a, b, m=None, nu=6, nv=16, thick=.026, rim=.012, mat='plate', bone='head', name='', face=(1, .3, .2), belly=.03):  # a guard that stands off the body
        rows = [h1(*a), h1(*b)] if m is None else [h1(*a), h1(*m), h1(*b)]; n = loft(rows, nu, nv); f = norm(A(*face)); u = np.linspace(-1, 1, nu)[:, None, None]; n = n + f * belly * (1 - u ** 2)
        class C:
            def grad(s, P): return np.tile(f, (len(P), 1))
        return plate(C(), n, thick, 0, rim, mat=mat, bone=bone, name=name, snapit=False)
    add(free([(.026, 2.835, 1.350), (.100, 2.872, 1.270), (.190, 2.880, 1.130), (.262, 2.925, .980), (.300, 3.030, .830)], [(.040, 2.752, 1.385), (.140, 2.762, 1.318), (.212, 2.775, 1.170), (.268, 2.850, .990), (.300, 3.030, .830)], name='brow', face=(.75, .62, .25)), 1)
    add(free([(.088, 2.600, 1.480), (.150, 2.640, 1.350), (.205, 2.660, 1.180), (.250, 2.700, 1.000), (.285, 2.790, .820)], [(.092, 2.560, 1.480), (.150, 2.535, 1.340), (.205, 2.500, 1.180), (.250, 2.560, .990), (.285, 2.790, .820)], name='cheek', face=(1, .1, .25)), 1)
    add(free([(.170, 2.520, 1.130), (.215, 2.530, 1.000), (.255, 2.580, .840)], [(.170, 2.440, 1.120), (.215, 2.420, .985), (.255, 2.580, .840)], nv=10, name='cheek2', face=(1, -.1, .1), belly=.02), 1)
    add(free([(.050, 2.290, 1.640), (.096, 2.318, 1.450), (.134, 2.360, 1.240), (.176, 2.420, 1.060), (.232, 2.430, .860)], [(.044, 2.250, 1.640), (.086, 2.232, 1.450), (.122, 2.240, 1.240), (.168, 2.290, 1.040), (.232, 2.430, .860)], name='jawg', bone='jaw', face=(1, -.35, .1)), 1)
    add(sweep(h1((0, 2.585, 1.630), (0, 2.660, 1.690), (0, 2.760, 1.690)), [.040, .028, 0], lens(8, .6), n=8, up=(1, 0, 0), mat='horn', bone='head', name='nosehorn'))
    # eyes, teeth, tongue, whiskers, ears
    e = ball((0, 0, 0), .062, 14, 9, mat='eye', bone='head', name='eye', sc=(.42, .50, 1.05)); e.V = e.V @ rotm((0, 0, 1), .25).T @ rotm((1, 0, 0), .36).T @ rotm((0, 1, 0), -.22).T + hp((.146, 2.692, 1.270))[0]; add(e, 1)
    def tooth(p, d, l, r, bone): p = hp(p)[0]; d = norm(A(*d)); return sweep([p, p + d * l * .55 * ZS, p + (d + A(0, 0, -.28)) * l * ZS], [r * ZS, r * .72 * ZS, 0], n=6, sides=7, mat='tooth', bone=bone, name='tooth')
    for z, x, l, r in [(1.655, .058, .056, .013), (1.600, .086, .118, .021), (1.545, .098, .050, .013), (1.495, .102, .056, .014), (1.445, .103, .050, .014), (1.395, .102, .042, .013), (1.345, .100, .034, .012)]: add(tooth((x, 2.405, z), (.10, -1, .06), l, r, 'head'), 1)
    for z, x, l, r in [(1.640, .036, .040, .011), (1.585, .062, .092, .018), (1.525, .070, .046, .012), (1.470, .076, .050, .013), (1.415, .080, .044, .013), (1.360, .084, .036, .012)]: add(tooth((x, 2.300, z), (.05, 1, .10), l, r, 'jaw'), 1)
    add(sweep(h1((0, 2.300, 1.16), (0, 2.330, 1.36), (0, 2.322, 1.52), (0, 2.300, 1.62)), [.055, .062, .050, .012], lens(8, .35), n=9, up=(0, 1, 0), mat='hide', bone='jaw', name='tongue'))
    add(sweep([hp((.090, 2.470, 1.660))[0], (.26, 2.36, 2.00), (.50, 2.16, 1.90), (.74, 2.14, 1.52), (.86, 2.34, 1.08), (.90, 2.62, .74)], [.018, .016, .013, .010, .006, 0], n=20, sides=6, mat='gold', bone='head', name='whisker'), 1)
    add(lock(hp((.150, 2.780, .965))[0], (.85, .34, -.55), .46, .080, (.05, .10, -.25), .02, (0, 1, .4), 9, .30, 6, 'hide', 'earL', 'ear', (.45, .9, 1, .8, .42, 0)), 1)
    # ---- antlers like a crown, and the horn between them
    def beam(P, R, n=16, name='antler', sides=9): return sweep(P, R, np.stack([np.cos(q := np.linspace(0, 2 * np.pi, sides, endpoint=False)), np.sin(q) * .86], 1) * (1 + .10 * np.cos(4 * q))[:, None], n=n, mat='horn', bone='head', name=name)
    add(beam([(.105, 2.90, 1.06), (.165, 3.10, .97), (.300, 3.37, .82), (.480, 3.64, .73), (.625, 3.92, .77), (.640, 4.22, .96)], [.078, .066, .058, .050, .036, 0], 22), 1)
    for P, R in [([(.175, 3.13, .955), (.245, 3.25, 1.12), (.300, 3.46, 1.24), (.290, 3.68, 1.26)], [.048, .040, .026, 0]), ([(.335, 3.43, .800), (.480, 3.49, .92), (.600, 3.64, 1.06), (.640, 3.84, 1.14)], [.044, .037, .025, 0]), ([(.420, 3.56, .755), (.580, 3.60, .62), (.720, 3.75, .52), (.780, 3.97, .50)], [.042, .035, .024, 0]), ([(.600, 3.84, .750), (.735, 3.96, .70), (.820, 4.13, .70), (.840, 4.32, .76)], [.034, .028, .019, 0])]: add(beam(P, R, 11, 'tine', 8), 1)
    add(place(ring(.092, .024, 20, 6, 1.5, 'gold', 'head', 'collar'), rotm((1, 0, 0), -1.32) @ np.eye(3), (.122, 2.965, 1.035)), 1)
    add(sweep([(0, 2.92, 1.19), (0, 3.10, 1.37), (0, 3.40, 1.48), (0, 3.78, 1.42)], [.072, .062, .042, 0], lens(8, .50), n=14, up=(1, 0, 0), mat='horn', bone='head', name='horn')); add(place(ring(.078, .022, 18, 6, 1.4, 'gold', 'head', 'collar'), rotm((1, 0, 0), -.85), (0, 2.985, 1.245)))
    # ---- shoulder armour, three leaves over one another
    def leaf(rows, nu=14, nv=17, base=.03, flare=.07, thick=.034, bone='fscL', name='leaf', mat='plate', keel=.02, both=1): u = np.linspace(0, 1, nu)[:, None]; v = np.abs(np.linspace(-1, 1, nv))[None]; return add(plate(c, loft(rows, nu, nv), thick, base + flare * u ** 1.8 + keel * (1 - v) * u ** .5, .020, mat=mat, bone=bone, name=name), both)
    leaf([[(.50, 1.62, .92), (.58, 1.56, .64), (.54, 1.58, .32)], [(.52, 1.38, .92), (.60, 1.30, .60), (.54, 1.36, .28)], [(.50, 1.24, .82), (.58, 1.00, .54), (.52, 1.20, .30)]], 11, 13, .026, .05, bone='fthL', name='leaf3')
    leaf([[(.42, 1.94, 1.00), (.52, 1.90, .66), (.52, 1.88, .34), (.42, 1.94, .02)], [(.48, 1.66, 1.02), (.60, 1.64, .68), (.60, 1.62, .34), (.48, 1.70, .02)], [(.46, 1.56, .98), (.60, 1.34, .68), (.60, 1.32, .46), (.46, 1.60, .10)]], 13, 17, .050, .06, name='leaf2')
    leaf([[(.12, 2.38, .80), (.22, 2.40, .56), (.20, 2.34, .30), (.10, 2.24, .04)], [(.34, 2.14, 1.00), (.48, 2.14, .66), (.46, 2.12, .32), (.32, 2.08, -.04)], [(.42, 1.92, 1.06), (.56, 1.74, .74), (.56, 1.72, .44), (.42, 1.90, .00)]], 15, 19, .072, .075, name='leaf1')
    # ---- breast: a shield with the burning heart in it
    R0 = [sym([(.44, 1.86, .92), (.26, 1.92, 1.14), (.10, 1.96, 1.24), (0, 1.97, 1.26)]), sym([(.46, 1.62, .98), (.28, 1.62, 1.22), (.10, 1.64, 1.30), (0, 1.65, 1.32)]), sym([(.36, 1.36, 1.00), (.20, 1.32, 1.18), (.08, 1.29, 1.24), (0, 1.28, 1.25)]), sym([(.13, 1.14, .98), (.08, 1.08, 1.02), (.03, 1.03, 1.04), (0, 1.01, 1.04)])]
    add(plate(c, loft(R0, 18, 23), .038, np.repeat((.030 + .040 * (1 - np.abs(np.linspace(-1, 1, 23)))[None]), 18, 0), .022, mat='plate', bone='chest', name='breast')); g = c.snap([(0, 1.47, 1.40)], .085)[0]
    add(ball(g + A(0, 0, .045), .128, 22, 14, mat='core', bone='chest', name='heart', sc=(1, 1.22, .62))); add(place(ring(.156, .030, 36, 8, 1.2, 'gold', 'chest', 'heartring'), np.diag([1, 1.2, 1]), g + A(0, 0, .012)))
    for i in range(12): q = i / 12 * 2 * np.pi; d = A(np.sin(q), np.cos(q) * 1.15, -.18); add(sweep([g + d * .155, g + d * .24 + A(0, 0, .012), g + d * (.42 if i % 3 == 0 else .31)], [.036, .042, 0], lens(6, .4), n=7, up=(0, 0, 1), mat='gold', bone='chest', name='ray'))
    # ---- back: plates like roof tiles, each with a low fin
    for i in range(9):
        u = i / 8; z = .34 - 1.42 * u; y = c.snap([(0, 2.6, z)], 0, 20, np.array([[0, 1., 0]]))[0][1]; w = .26 - .05 * abs(u - .35); rows = [sym([(w, y - .16, z + .13), (w * .5, y - .02, z + .15), (0, y, z + .16)]), sym([(w * 1.06, y - .17, z + .02), (w * .5, y - .02, z), (0, y, z)]), sym([(w * .92, y - .15, z - .05), (w * .45, y - .02, z - .14), (0, y, z - .20)])]; bn = ['chest', 'chest', 'chest', 'spine', 'spine', 'spine', 'hips', 'hips', 'hips'][i]
        k = np.linspace(0, 1, 9)[:, None]; add(plate(c, loft(rows, 9, 13), .030, .020 + .062 * k ** 1.5 + .030 * (1 - np.abs(np.linspace(-1, 1, 13)))[None], .018, mat='plate', bone=bn, name=f'back{i}')); l = .17 + .13 * np.sin(np.pi * min(1, u * 1.25)); add(sweep([(0, y + .02, z + .06), (0, y + .10 + l * .35, z - .05), (0, y + .10 + l, z - .22 - l * .3)], [.085, .062, 0], lens(8, .30), n=8, up=(1, 0, 0), mat='gold', bone=bn, name='fin'))
    # flanks: long lames that follow the ribs
    for i in range(4): z = -.02 - i * .135; f = 1 - i * .10; rows = [[(.30, 1.93, z + .06), (.33, 1.95, z), (.30, 1.93, z - .06)], [(.42, 1.74, z + .10), (.45, 1.74, z), (.42, 1.74, z - .09)], [(.42, 1.52, z + .13), (.45, 1.50, z + .04), (.42, 1.52, z - .06)], [(.33, 1.40 + i * .03, z + .13), (.35, 1.30 + i * .03, z + .08), (.33, 1.40 + i * .03, z + .02)]]; add(plate(c, loft(rows, 13, 7), .024, .016 + .030 * np.linspace(0, 1, 13)[:, None] ** 2 + .010 * (3 - i) / 3, .014, mat='plate', bone='chest' if i < 2 else 'spine', name=f'lame{i}'), 1)
    # croup: two leaves
    leaf([[(.42, 1.70, -.46), (.52, 1.66, -.74), (.46, 1.68, -1.06)], [(.48, 1.44, -.42), (.60, 1.40, -.70), (.50, 1.44, -1.04)], [(.48, 1.34, -.40), (.58, 1.08, -.58), (.50, 1.28, -.90)]], 12, 15, .030, .055, bone='bthL', name='hip2')
    leaf([[(.10, 2.10, -.44), (.20, 2.10, -.72), (.18, 2.04, -1.00), (.08, 1.94, -1.22)], [(.36, 1.90, -.40), (.46, 1.90, -.70), (.42, 1.84, -1.02), (.26, 1.76, -1.26)], [(.42, 1.70, -.38), (.56, 1.48, -.64), (.54, 1.48, -.88), (.36, 1.64, -1.20)]], 14, 17, .052, .065, bone='hips', name='hip1')
    # ---- legs: guards, bands, cloven hooves
    add(greave([(.432, 1.13, .33), (.430, .96, .36), (.415, .74, .41), (.410, .64, .425)], [.165, .162, .112, .110], (.30, 0, 1), [1.05, 1.30, 1.30, 1.0], 12, 11, point=(.10, .10), bone='fshL', name='vambrace'), 1); add(sweep([(.425, .640, .500), (.450, .70, .600), (.480, .82, .660)], [.060, .042, 0], lens(8, .55), n=8, up=(1, 0, 0), mat='gold', bone='fshL', name='kneespike'), 1)
    add(greave([(.410, .575, .425), (.410, .42, .400), (.410, .285, .388)], [.112, .096, .100], (.15, 0, 1), [1.1, 1.35, 1.1], 9, 11, point=(.18, .16), bone='fpaL', name='cannon'), 1)
    add(greave([(.445, 1.02, -.50), (.440, .88, -.74), (.425, .74, -.94), (.418, .66, -1.03)], [.150, .142, .100, .098], (.25, .75, .65), [1.0, 1.30, 1.30, 1.0], 12, 11, point=(.12, .06), bone='bshL', name='shin'), 1); add(sweep([(.420, .660, -1.180), (.440, .75, -1.30), (.470, .90, -1.36)], [.060, .042, 0], lens(8, .55), n=8, up=(1, 0, 0), mat='gold', bone='bshL', name='hockspike'), 1)
    add(greave([(.415, .590, -1.045), (.415, .43, -1.015), (.415, .290, -.985)], [.112, .096, .100], (.15, 0, 1), [1.1, 1.35, 1.1], 9, 11, point=(.18, .16), bone='bpaL', name='cannonb'), 1)
    for (x, z0, bn) in [(.410, .385, 'f'), (.415, -1.000, 'b')]:
        for y, r in [(.262, .096), (.222, .102)]: add(place(ring(r, .021, 24, 7, 1.0, 'gold', bn + 'ftL' if y < .24 else bn + 'paL', 'band'), rotm((1, 0, 0), np.pi / 2 - .18), (x, y, z0 + .004)), 1)
        for s in (-1, 1): add(sweep([(x + s * .036, .205, z0 + .015), (x + s * .050, .150, z0 + .075), (x + s * .056, .078, z0 + .145), (x + s * .050, .022, z0 + .215)], [.074, .086, .088, .050], np.array([[.92, 0], [.70, .62], [.10, .92], [-.55, .80], [-.80, .30], [-.80, -.30], [-.55, -.80], [.10, -.92], [.70, -.62]]), n=9, up=(0, .7, .7), mat='hoof', bone=bn + 'ftL', name='hoof'), 1); add(sweep([(x + s * .050, .200, z0 - .075), (x + s * .062, .120, z0 - .135), (x + s * .062, .050, z0 - .140)], [.034, .030, .004], n=6, sides=7, mat='hoof', bone=bn + 'ftL', name='dew'), 1)
        for i in range(9): q = (i - 4) / 4 * 1.75; d = A(np.sin(q) * .75, .10 + .25 * (i % 2), -np.cos(q)); r = A(x, .27 + .035 * (i % 2), z0) + A(np.sin(q), 0, -np.cos(q)) * .075; add(lock(r, d, .30 + .12 * (i % 2) - .03 * abs(i - 4), .060, (0, .55, -.25), .10, None, 7, .42, 6, 'flame', bn + 'paL', 'tuft', rng=rng), 1)
        for i in range(5): r = [A(.43, 1.10 - i * .035, .06), A(.42, .92 - i * .04, -.93)][bn == 'b'] + A((i - 2) * .030, 0, 0); add(lock(r, (.12 * (i - 2), .15 + .1 * (i % 2), -1), .34 + .06 * (i % 2), .060, (0, .45, 0), .10, None, 7, .42, 6, 'flame', bn + 'shL', 'elbow', rng=rng), 1)
    # ---- mane: tongues of fire from the crown to the withers, and a ruff round the throat
    K = crom([(0, 3.05, .96), (0, 2.92, .76), (0, 2.70, .60), (0, 2.50, .46), (0, 2.36, .26)], 41); N = 12
    for i in range(N):
        for j, ph in enumerate((0, .42, .84, 1.26, 1.68, 2.05)):
            u = min(1, (i + (.5 if j % 2 else 0)) / (N - 1)); k = K[int(u * 40)]; big = 1 - .40 * abs(u - .30) - .095 * j; r = c.snap([k + A(np.sin(ph) * .34, (np.cos(ph) - 1) * .32 - .08, .05 * np.sin(ph))], -.03)[0] if u > .12 else H.snap([k + A(np.sin(ph) * .30, (np.cos(ph) - 1) * .30 - .06, 0)], -.03)[0]
            d = A(np.sin(ph) * .62, .62 * np.cos(ph) + .10 - .5 * (ph > 1.6), -.88 + .10 * j); ln = (1.22 + rng.uniform(-.16, .20)) * big; bn = ('head' if u < .1 else 'neck2' if u < .45 else 'neck' if u < .8 else 'chest'); w = .094 * (.75 + .45 * big)
            add(lock(r, d, ln, w, (np.sin(ph) * .06, .26 + rng.uniform(-.12, .14) - .11 * j, -.22), .15, None, 11, .40, 6, 'flame', bn, 'mane', rng=rng), ph > 0)
    for row, (t0, ln, n9) in enumerate([(0., .52, 7), (.5, .64, 7), (1., .66, 8)]):
        for i in range(n9): q = i / (n9 - 1) * 1.75; ct = A(0, 2.44 - .24 * row, 1.02 + .02 * row); r = c.snap([ct + A(np.sin(q) * .5, -.10 * np.cos(q), .5 * np.cos(q))], -.03)[0]; add(lock(r, (np.sin(q) * .50, -.92, .42 * np.cos(q) - .30 * np.sin(q)), ln * (1 - .10 * (i % 2)), .088, (np.sin(q) * .16, .10, .12 * np.cos(q) - .2 * np.sin(q)), .10, None, 8, .42, 6, 'flame', ['neck2', 'neck', 'neck'][row], 'ruff', rng=rng), i > 0)
    for i in range(7): x = (i - 3) * .022; add(lock(hp((x, 2.215 - .02 * (i % 2), 1.655 - .05 * abs(i - 3) / 1.5))[0], (x * 6, -1, .02 - .10 * (i % 2)), .44 - .06 * abs(i - 3), .056, (x * 2, .02, -.42), .10, None, 8, .45, 6, 'flame', 'jaw', 'beard', rng=rng))
    # ---- tail: a plume that rises like smoke
    TL = crom([(0, 1.80, -1.16), (0, 1.90, -1.42), (0, 1.93, -1.72), (0, 2.04, -2.04), (0, 2.26, -2.32), (0, 2.58, -2.50)], 61)
    for i in range(34):
        u = .10 + .62 * (i / 33) ** .85; k = TL[int(u * 60)]; T = norm(TL[min(60, int(u * 60) + 3)] - k); ph = i * 2.399; s = A(np.sin(ph), np.cos(ph) * .8, 0); ln = (.62 + .62 * np.sin(np.pi * min(1, u * 1.1))) * rng.uniform(.88, 1.1); add(lock(k + s * .045 * (1 - u), T * (1.0 + .3 * u) + s * (.62 - .25 * u), ln, .088 + .035 * np.sin(np.pi * u), (0, .52, .05) + s * -.22, .16, None, 10, .42, 6, 'flame', f'tl{min(5, int(u * 6))}', 'plume', rng=rng))
    # ---- the sun behind him
    M = rotm((1, 0, 0), -.16); C0 = A(0, 2.86, .30); hal = lambda p: add(place(p, M, C0)); hal(ring(.98, .024, 96, 7, 1.0, 'gold', 'halo', 'halo')); hal(ring(.84, .011, 80, 6, 1.0, 'gold', 'halo', 'halo')); hal(ring(1.12, .009, 90, 5, 1.0, 'gold', 'halo', 'halo'))
    for i in range(16): q = i / 16 * 2 * np.pi; d = A(np.sin(q), np.cos(q), 0); t = A(np.cos(q), -np.sin(q), 0); l = .34 if i % 2 == 0 else .20; hal(sweep([d * .99, d * (1.02 + l * .35) + t * l * .16, d * (1.02 + l * .75) + t * l * .10, d * (1.02 + l) - t * l * .12], [.050 if i % 2 == 0 else .034, .056 if i % 2 == 0 else .038, .030, 0], lens(6, .22), n=8, up=(0, 0, 1), mat='core' if i % 2 == 0 else 'gold', bone='halo', name='haloray')); hal(place(ball((0, 0, 0), .026, 8, 6, 'core', 'halo', 'halodot', (1, 1, .6)), None, d * .91))
    return L
def skins(c, H, J): out = []; [out.append(Part(*k.mesh()[:2], None, m, b, n)) for k, m, b, n in ((c, 'hide', None, 'body'), (H, 'hide', 'head', 'headskin'), (J, 'hide', 'jaw', 'jawskin'))]; return out
def warp(V):  # longer legs: a taller, prouder stance
    V = np.array(V, float); y = V[:, 1]; V[:, 1] = np.where(y < 1.1, y * 1.14, y + .154); return V
def show(L, tag, views=((1.57, .04), (.60, .05), (0, .0), (2.5, .22)), hv=((1.35, .0), (.55, .06)), W=700):
    import view, cv2; view.PAINT.update(hide=(.30, .022, .026), plate=(.46, .018, .026), horn=(.24, .09, .05), flame=(.90, .19, .035), hoof=(.05, .04, .045), gold=(.72, .47, .13), eye=(2.2, 1.3, .4), core=(2.0, .75, .15), tooth=(.80, .74, .62))
    view.parts(L, views, '/tmp/a.png', at=(0, 2.05, -.2), dist=12.4, W=W, H=640); view.parts(L, hv, '/tmp/b.png', at=(0, 2.85, 1.2), dist=5.0, W=W, H=640); a, b = cv2.imread('/tmp/a.png'), cv2.imread('/tmp/b.png'); cv2.imwrite(f'/tmp/{tag}.jpg', cv2.vconcat([a, b]), [1, 88])
if __name__ == '__main__':
    import time; t = time.time(); c = body(); H, J = head(); L = skins(c, H, J) + parts(c, H, J)
    L += [p.mirror() for p in L if p.x.get('both')]
    for p in L: p.V = warp(p.V)
    show(L, 'kk'); print(len(L), round(time.time() - t, 1))
