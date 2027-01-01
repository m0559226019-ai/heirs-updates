from sleeve import *
from k2body import *
from kirin_body import head, hp, ZS
def headparts(H, J, rng):
    """made in the head's own space, then carried up by x['hd']"""
    L = []
    def add(p, both=0, bone=None): p.x.update(both=both, hd=1); L.append(p); return p
    h1 = lambda *q: [tuple(v) for v in hp(q)]
    st = [(.98, 2.915, .022), (1.08, 2.915, .100), (1.20, 2.865, .112), (1.30, 2.785, .070), (1.42, 2.700, .050), (1.54, 2.632, .056), (1.68, 2.560, .010)]; net = loft([h1((w, y - .020, z), (w * .5, y, z), (0, y + .014, z), (-w * .5, y, z), (-w, y - .020, z)) for z, y, w in st], 22, 11); v = np.abs(np.linspace(-1, 1, 11))[None]; add(plate(H, net, .020, np.repeat(.014 + .046 * (1 - v), 22, 0), .010, mat='plate', bone='head', name='mask'))
    # brow: two blades that sweep past the skull. Cheek and jaw: blades too
    b = lambda P, w, name, bone='head', up=(1, .2, .2), th=.22, mat='plate', n=15: add(blade(h1(*P), np.asarray(w) * ZS, th, n, up, mat, bone, name), 1)
    b([(.018, 2.785, 1.400), (.085, 2.830, 1.320), (.185, 2.850, 1.180), (.290, 2.930, .960), (.370, 3.080, .700)], [.020, .056, .066, .050, 0], 'brow', up=(.55, .75, .35))
    b([(.080, 2.560, 1.520), (.150, 2.585, 1.360), (.215, 2.590, 1.160), (.285, 2.640, .920), (.350, 2.760, .640)], [.016, .056, .074, .056, 0], 'cheek')
    b([(.165, 2.480, 1.180), (.220, 2.455, 1.020), (.280, 2.480, .840), (.330, 2.560, .660)], [.030, .056, .044, 0], 'cheek2', n=11)
    b([(.044, 2.262, 1.640), (.100, 2.268, 1.420), (.150, 2.300, 1.200), (.210, 2.350, .980), (.270, 2.400, .760)], [.014, .044, .054, .044, 0], 'jawg', 'jaw')
    b([(0, 2.585, 1.640), (0, 2.680, 1.690), (0, 2.800, 1.660)], [.034, .026, 0], 'nosehorn', up=(1, 0, 0), th=.5, mat='horn', n=8); L[-1].x['both'] = 0
    e = ball((0, 0, 0), .078, 14, 9, mat='eye', bone='head', name='eye', sc=(.40, .46, 1.25)); e.V = e.V @ rotm((0, 0, 1), .25).T @ rotm((1, 0, 0), .50).T @ rotm((0, 1, 0), -.22).T + hp((.150, 2.698, 1.270))[0]; add(e, 1)
    def tooth(p, d, l, r, bone): p = hp(p)[0]; d = norm(A(*d)); add(sweep([p, p + d * l * .55 * ZS, p + (d + A(0, 0, -.30)) * l * ZS], [r * ZS, r * .70 * ZS, 0], n=6, sides=6, mat='tooth', bone=bone, name='tooth'), 1)
    for z, x, l, r in [(1.660, .055, .060, .012), (1.605, .085, .140, .020), (1.545, .098, .060, .013), (1.490, .102, .070, .014), (1.435, .103, .060, .013), (1.380, .102, .048, .012), (1.330, .100, .040, .011)]: tooth((x, 2.405, z), (.10, -1, .06), l, r, 'head')
    for z, x, l, r in [(1.640, .036, .046, .010), (1.585, .062, .110, .017), (1.522, .070, .056, .012), (1.462, .076, .060, .012), (1.405, .080, .050, .012), (1.350, .084, .040, .011)]: tooth((x, 2.300, z), (.05, 1, .10), l, r, 'jaw')
    add(sweep(h1((0, 2.300, 1.16), (0, 2.330, 1.36), (0, 2.322, 1.52), (0, 2.300, 1.62)), [.055, .062, .050, .012], lens(8, .35), n=9, up=(0, 1, 0), mat='hide', bone='jaw', name='tongue'))
    add(blade(h1((.150, 2.765, .960), (.255, 2.830, .860), (.380, 2.850, .700), (.500, 2.800, .520)), [.050, .100, .074, 0], .16, 10, (.1, 1, .5), 'hide', 'earL', 'ear'), 1)
    # antlers: a crown that sweeps back and turns its points forward
    pf = np.linspace(0, 2 * np.pi, 9, endpoint=False); sec = np.stack([np.cos(pf), np.sin(pf) * .74], 1) * (1 + .10 * np.cos(4 * pf))[:, None]
    be = lambda P, R, n, nm: add(sweep([tuple(q) for q in P], R, sec, n=n, mat='horn', bone='head', name=nm), 1)
    be([(.115, 2.92, 1.06), (.215, 3.12, .92), (.420, 3.36, .66), (.680, 3.62, .46), (.900, 3.94, .44), (.960, 4.30, .62)], [.080, .066, .056, .047, .033, 0], 24, 'antler')
    for P, R in [([(.240, 3.16, .88), (.360, 3.32, 1.00), (.470, 3.56, 1.12), (.480, 3.82, 1.18)], [.046, .038, .025, 0]), ([(.480, 3.42, .61), (.660, 3.54, .68), (.830, 3.74, .82), (.890, 3.98, .94)], [.042, .035, .024, 0]), ([(.600, 3.54, .51), (.800, 3.58, .34), (.980, 3.72, .20), (1.060, 3.94, .14)], [.040, .033, .022, 0]), ([(.860, 3.86, .43), (1.020, 3.98, .36), (1.140, 4.18, .34), (1.180, 4.42, .40)], [.032, .026, .018, 0])]: be(P, R, 11, 'tine')
    add(place(ring(.092, .022, 20, 6, 1.5, 'gold', 'head', 'collar'), rotm((1, 0, 0), -1.15) @ rotm((0, 1, 0), .35), (.135, 2.985, 1.020)), 1)
    b([(0, 2.80, 1.215), (0, 2.96, 1.330), (0, 3.18, 1.380), (0, 3.44, 1.300)], [.050, .046, .030, 0], 'horn', up=(1, 0, 0), th=.30, mat='horn', n=14); L[-1].x['both'] = 0
    return L
def parts(c, H, J, seed=5):
    rng = np.random.default_rng(seed); L = headparts(H, J, rng)
    def add(p, both=0, bone=None):
        for q in (p if isinstance(p, list) else [p]): q.x['both'] = both; q.bone = bone or q.bone; L.append(q)
        return p
    S = Sleeve(c, SP); Tl = Sleeve(c, TL, n=80); Fa = Sleeve(c, [(.215, 2.10, .46), (.262, 1.74, .44), (.268, 1.44, .22), (.272, 1.04, .37), (.27, .82, .44)], up=(1, 0, 0), reach=.30, soft=1.); Th = Sleeve(c, [(.13, 2.16, -.88), (.225, 1.84, -.80), (.272, 1.46, -.60)], up=(1, 0, 0), reach=.34, soft=1.); Sh = Sleeve(c, [(.272, 1.44, -.58), (.266, 1.18, -.90), (.262, .92, -1.26)], up=(1, 0, 0), reach=.26, soft=1.)
    # ivory bands from the throat to the belly, each with a spear point and stepped sides
    n = 21; U = np.linspace(.955, .10, n + 1); t = np.linspace(0, 1, 6)[:, None]; v = np.linspace(-1, 1, 15)[None]; av = np.abs(v)
    for i in range(n):
        u = U[i]; ln = (U[i] - U[i + 1]) * 1.42; k = i / (n - 1); w = np.interp(k, [0, .25, .5, .62, 1], [.86, .98, 1.04, .98, .62]); step = .010 * ((av > .52) * (av - .52) / .20 * (av < .72)) + .010 * (av > .86) * (av - .86) / .14; uu = u - t * ln - (.034 * (1 - av) ** 1.15 - step) * (.25 + .75 * t); add(lay(S, uu, np.pi + v * w * (.97 + .03 * t), .012 + .026 * t ** 1.4 + .012 * (1 - av) ** 2, .020, .010, mat='bone', bone='skin', name='band%d' % i), 0); L[-1].x['key'] = 'band%d' % (i // 3)
    # flanks: long pointed leaves in two rows, crimson, growing along the body
    us = [.965]; 
    while us[-1] > .07: us.append(us[-1] - (.036 + .012 * ss_(us[-1])))
    for i, u in enumerate(us):
        big = ss_(u); ln = .066 + .030 * big
        for r, (a, w) in enumerate([(.50, .46), (1.36, .54)]): uu = u - (.5 * (us[min(i, len(us) - 2)] - us[min(i, len(us) - 2) + 1]) if r else 0); add(tile(S, uu, max(.005, uu - ln * (1.12 if r else 1)), a, w, (.010, .052 + .02 * big), 6, 7, keel=.020, thick=.016, rim=.009, mat='plate', bone='skin', name=f'leaf{r}_{i}'), 1); L[-1].x['key'] = f'leaf{r}{(i * 5) % 3}'
    for i in range(17):  # tail
        u = .02 + i * .052; add(tile(Tl, u, u + .085, .95, .62, (.010, .042), 5, 7, keel=.016, thick=.014, rim=.008, mat='plate', bone='skin', name=f'tleaf{i}'), 1); L[-1].x['key'] = f'leaf1{i % 3}'; uu = u + (t * .066 + .018 * (1 - av) * t); add(lay(Tl, uu, np.pi + v * .80, .010 + .020 * t, .014, .008, mat='bone', bone='skin', name=f'tband{i}'), 0); L[-1].x['key'] = 'band6'
    # shoulders and hips: a pointed shield and swords behind it
    def shield(rows, name, bone, nu=16, nv=15, base=.028, flare=.05, thick=.028): x = np.linspace(0, 1, nu)[:, None]; y = np.abs(np.linspace(-1, 1, nv))[None]; add(plate(c, loft(rows, nu, nv), thick, base + flare * x ** 1.6 + .050 * (1 - y) * (.3 + .7 * x), .014, mat='plate', bone=bone, name=name), 1)
    shield([[(.10, 2.44, .52), (.12, 2.46, .34), (.10, 2.42, .16)], [(.24, 2.22, .66), (.30, 2.24, .38), (.24, 2.20, .08)], [(.30, 1.94, .70), (.36, 1.90, .42), (.32, 1.94, .12)], [(.33, 1.62, .47), (.34, 1.54, .40), (.33, 1.60, .33)]], 'pauldron', 'fscL')
    shield([[(.06, 2.32, -.70), (.08, 2.33, -.88), (.06, 2.28, -1.04)], [(.18, 2.14, -.60), (.24, 2.14, -.86), (.18, 2.10, -1.12)], [(.27, 1.86, -.56), (.32, 1.82, -.78), (.27, 1.86, -1.02)], [(.31, 1.54, -.60), (.33, 1.47, -.66), (.31, 1.54, -.74)]], 'cuisse', 'bthL')
    sw = lambda P, w, name, bone, th=.085, n=18, mat='plate': add(blade(P, w, th, n, (1, .1, 0), mat, bone, name), 1)
    sw([(.20, 2.30, .52), (.38, 2.62, .28), (.52, 3.06, -.10), (.54, 3.50, -.40), (.46, 3.92, -.58)], [.07, .150, .150, .098, 0], 'wing0', 'wg0L'); sw([(.24, 2.16, .46), (.42, 2.34, .14), (.56, 2.64, -.30), (.60, 2.96, -.68), (.54, 3.26, -.96)], [.06, .125, .125, .080, 0], 'wing1', 'wg1L'); sw([(.27, 1.98, .38), (.42, 2.06, .04), (.52, 2.24, -.38), (.54, 2.44, -.74)], [.05, .100, .085, 0], 'wing2', 'wg2L', n=14)
    sw([(.16, 2.24, -.86), (.32, 2.44, -1.12), (.42, 2.74, -1.48), (.40, 3.04, -1.80)], [.05, .115, .095, 0], 'hipw0', 'hwL', n=14); sw([(.22, 2.06, -.92), (.35, 2.14, -1.22), (.42, 2.30, -1.58), (.40, 2.50, -1.90)], [.04, .090, .074, 0], 'hipw1', 'hwL', n=14)
    sw([(.268, 1.52, .12), (.300, 1.62, -.06), (.320, 1.82, -.24)], [.040, .058, 0], 'elbowb', 'fshL', .2, 9); sw([(.262, .96, -1.30), (.280, 1.12, -1.42), (.295, 1.36, -1.50)], [.040, .054, 0], 'hockb', 'bpaL', .2, 9); sw([(.27, .84, .490), (.276, 1.00, .560), (.285, 1.24, .570)], [.042, .050, 0], 'kneeb', 'fpaL', .26, 9); sw([(.272, 1.42, -.50), (.29, 1.56, -.42), (.31, 1.78, -.40)], [.040, .054, 0], 'stifleb', 'bshL', .24, 9)
    # legs: narrow guards that end in points
    for sl, u0, u1, a, w, nm, bn in [(Fa, .30, .62, -.5, 1.05, 'arm0', 'fthL'), (Fa, .52, 1.0, -.95, 1.15, 'arm1', 'fshL'), (Th, .46, 1.02, -.5, 1.0, 'thigh1', 'bthL'), (Sh, .02, .62, -.7, 1.15, 'shank0', 'bshL'), (Sh, .42, 1.0, -.7, 1.2, 'shank1', 'bshL')]: add(tile(sl, u0, u1, a, w, (.012, .030), 9, 9, tip=2.6, keel=.014, thick=.016, rim=.009, mat='plate', bone=bn, name=nm), 1)
    for x, z0, bn, y1, zz in [(.27, .385, 'f', .74, .050), (.262, -1.150, 'b', .80, -.090)]:
        add(greave([(x, y1, z0 + zz), (x, .52, z0 + zz * .35), (x, .34, z0)], [.066, .060, .068], (.12, 0, 1), [1.1, 1.35, 1.1], 9, 9, point=(.30, .16), thick=.014, bone=bn + 'paL', name=bn + 'cannon'), 1)
        for y, r in [(.315, .066), (.285, .070)]: add(place(ring(r, .013, 20, 6, 1.0, 'gold', bn + 'paL', 'band'), rotm((1, 0, 0), np.pi / 2 - .15), (x, y, z0 + .002)), 1)
        for s in (-1, 1): add(sweep([(x + s * .022, .270, z0 + .010), (x + s * .032, .190, z0 + .065), (x + s * .036, .090, z0 + .150), (x + s * .030, .012, z0 + .275)], [.050, .062, .064, .014], np.array([[.92, 0], [.62, .60], [.05, .90], [-.55, .82], [-.80, .30], [-.80, -.30], [-.55, -.82], [.05, -.90], [.62, -.60]]), n=9, up=(0, .7, .7), mat='hoof', bone=bn + 'ftL', name='hoof'), 1); add(blade([(x + s * .030, .260, z0 - .050), (x + s * .042, .17, z0 - .120), (x + s * .044, .06, z0 - .160)], [.022, .026, 0], .5, 6, (1, 0, 0), 'hoof', bn + 'ftL', 'dew'), 1)
        for i in range(5): q = (i - 2) / 2 * 1.0; d = A(np.sin(q) * .55, .55 + .1 * (i % 2), -np.cos(q)); add(tongue(A(x, .33, z0) + A(np.sin(q), 0, -np.cos(q)) * .05, d, .56 - .08 * abs(i - 2), .070, (0, .35, -.15), None, .16, 7, .30, 1, bone=bn + 'paL', rng=rng, turn=1 if i % 2 else -1), 1)
    # ---- the mane: a fire that stands up from his head and runs down his neck
    N0 = A(0, 4.16, 1.02); fw = A(0, .30, 1)
    def hair(r, d, l, w, bend, side, bone='head', both=1, barbs=2, turn=1, seg=11, s=.16): add(tongue(r, d, l * rng.uniform(.93, 1.08), w, bend, side, s, seg, .24, barbs, bone=bone, rng=rng, turn=turn), both)
    hair(N0 + A(0, .02, -.02), (0, 1, -.42), 1.75, .185, (0, .10, -.30), (1, 0, 0), both=0, barbs=3, seg=15)
    for x, y, z, l, w, tn in [(.26, 1, -.42, 1.45, .165, -1), (.62, .92, -.55, 1.30, .155, 1), (.95, .62, -.55, 1.15, .150, -1), (1.05, .22, -.60, 1.05, .145, 1), (1.0, -.18, -.62, .95, .130, -1), (.80, -.55, -.62, .82, .115, 1)]: d = A(x, y, z); hair(N0 + norm(d) * A(.11, .10, .06) + A(0, -.10 * (y < .3), 0), d, l, w, (.05, .22, -.10), np.cross(norm(d), fw), turn=tn, barbs=3 if l > 1.1 else 2)
    for x, y, z, l, w, tn in [(.14, .9, -.9, 1.5, .170, 1), (.50, .7, -1, 1.35, .160, -1), (.85, .35, -1, 1.15, .150, 1), (.85, -.10, -1, 1.0, .140, -1)]: d = A(x, y, z); hair(N0 + A(0, -.08, -.10) + norm(d) * .05, d, l, w, (0, .24, -.12), np.cross(norm(d), (.95, .25, .30)), turn=tn)
    for i in range(11):
        u = .94 - i * .046; k = i / 10; d0, T_ = S.dir(u, 0); bn = 'skin'
        for j, (ph, ks) in enumerate([(0, 1), (.42, .92)]): q, _ = S.dir(u - .02 * j, ph); r = S.at(u - .02 * j, ph, -.02); d = norm(q * .95 - T_ * (.62 - .2 * k)); add(tongue(r, d, (.98 - .42 * k) * ks * rng.uniform(.9, 1.1), .125 - .035 * k, (0, .28, -.10), norm(np.cross(d, A(1, 0, .0))) if j == 0 else norm(np.cross(d, A(.8, .3, .4))), .17, 10, .26, 2, bone=bn, rng=rng, turn=1 if (i + j) % 2 else -1), j)
    for i in range(12): u = .43 - i * .034; d0, T_ = S.dir(u, 0); add(tongue(S.at(u, 0, -.015), norm(d0 * .62 - T_ * .85), .46 + .06 * (i % 2), .070, (0, .30, 0), None, .15, 8, .26, 1, bone='skin', rng=rng, turn=1 if i % 2 else -1), 0)
    for i in range(17): u = .03 + i * .053; d0, T_ = Tl.dir(u, 0); add(tongue(Tl.at(u, 0, -.012), norm(d0 * .72 + T_ * .80), .42 + .16 * np.sin(np.pi * u) + .05 * (i % 2), .078 - .02 * u, (0, .16, 0) if u < .8 else (0, .1, .1), norm(np.cross(norm(d0 * .72 + T_ * .8), A(1, 0, 0))), .15, 8, .26, 1, bone='skin', rng=rng, turn=1 if i % 2 else -1), 0)
    e, eT = A(*TL[-1]), norm(A(*TL[-1]) - A(*TL[-2]))
    for i in range(13): q = i * 2.399; o = A(np.cos(q) * .55, 0, np.sin(q)); d = norm(eT + o * (.10 + .05 * i)); add(tongue(e - eT * (.10 + .045 * i), d, 1.30 - .045 * i, .120, (0, .20, -.05) , np.cross(d, A(np.sin(q * .5), .1, np.cos(q * .5))), .18, 11, .24, 2, bone='tl6', rng=rng, turn=1 if i % 2 else -1), 0)
    ch = hx(hp((0, 2.235, 1.610))[0])
    for x, z, l, w, tn in [(0, .02, 1.45, .105, 1), (.075, -.05, 1.05, .085, -1), (.120, -.14, .85, .075, 1)]: add(tongue(ch + A(x * .7, .02, z), (x * 2.2, -1, .10), l, w, (x * .8, .10, -.28), (1, 0, .2), .15, 13, .28, 2, bone='jaw', rng=rng, turn=tn), int(x > 0))
    wk = hx(hp((.085, 2.470, 1.665))[0]); add(sweep([wk, wk + A(.28, -.10, .16), wk + A(.70, -.02, .02), wk + A(1.02, .44, -.30), wk + A(1.16, 1.05, -.56), wk + A(1.30, 1.56, -.60)], [.020, .018, .015, .011, .007, 0], n=26, sides=6, mat='gold', bone='head', name='whisker'), 1)
    # ---- the sun behind his neck: two thin rings and long rays
    M = rotm((1, 0, 0), -.10); C0 = A(0, 3.42, .30); hal = lambda p: add(place(p, M, C0)); hal(ring(1.18, .019, 128, 6, 1.0, 'gold', 'halo', 'halo')); hal(ring(1.05, .009, 96, 5, 1.0, 'gold', 'halo', 'halo'))
    for i in range(24):
        q = i / 24 * 2 * np.pi; d = A(np.sin(q), np.cos(q), 0); l = .46 if i % 6 == 0 else .30 if i % 2 == 0 else .15; hal(blade([d * 1.17, d * (1.20 + l * .35), d * (1.20 + l)], [.020, .044 if i % 2 == 0 else .024, 0], .26, 6, (0, 0, 1), 'core' if i % 2 == 0 else 'gold', 'halo', 'ray' if i % 2 == 0 else 'ray2'))
    return L
def ss_(u): return float(np.clip((.62 - u) / .20, 0, 1))  # bigger leaves on the trunk than on the neck
def world(p, V=None): V = p.V if V is None else V; return hx(V) if p.x.get('hd') else V
def skins(c, H, J): out = [Part(*c.mesh()[:2], None, 'hide', None, 'body'), Part(*H.mesh()[:2], None, 'hide', 'head', 'headskin'), Part(*J.mesh()[:2], None, 'hide', 'jaw', 'jawskin')]; out[1].x['hd'] = out[2].x['hd'] = 1; out[0].x['both'] = 1; return out
if __name__ == '__main__':
    import view, cv2, time; t = time.time(); c = body(); H, J = head(); L = skins(c, H, J) + parts(c, H, J); W = []
    for p in L:
        v = world(p); q = Part(v, p.F, None, p.mat); W.append(q)
        if p.x.get('both'): W.append(q.mirror())
    print('parts', len(W), 'tris', sum(len(p.F) for p in W[4:]), round(time.time() - t, 1)); view.PAINT.update(hide=(.13, .010, .016), plate=(.42, .016, .020), horn=(.22, .08, .035), flame=(.86, .74, .50), hoof=(.03, .025, .03), gold=(.75, .45, .10), eye=(2.4, 1.5, .5), core=(1.8, .6, .1), tooth=(.85, .8, .7), bone=(.70, .62, .50))
    view.parts(W, [(1.57, .03), (.55, .04), (0, 0), (2.5, .2)], '/tmp/a.png', at=(0, 2.6, -.9), dist=16.5, W=760, H=700); view.parts(W, [(1.2, .0), (.30, .02)], '/tmp/b.png', at=(0, 3.75, 1.2), dist=6.6, W=760, H=700); a, b = cv2.imread('/tmp/a.png'), cv2.imread('/tmp/b.png'); cv2.imwrite('/tmp/k2.jpg', cv2.vconcat([a, b]), [1, 88]); print(round(time.time() - t, 1))
