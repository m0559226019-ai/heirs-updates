from kit9 import *
def path(h, a0, e0, a1, e1, rs, bend=0.):  # over the skull between two directions, lifted by rs; bend pushes the middle sideways (degrees)
    n = len(rs); o = []
    for i, r in enumerate(rs): t = i / (n - 1); o.append(h.on(a0 + (a1 - a0) * t + bend * np.sin(np.pi * t), e0 + (e1 - e0) * t, r))
    return o
def shihab_hair(s, seed=4):
    h = Hair9(s, seed); r = h.r; j = lambda a: r.uniform(-a, a); C, R = s.C, s.R; hl = lambda: int(r.integers(0, 2)); pl = lambda: int(r.integers(2, 4))
    # the sample's strands as the dense under layer
    def f(v, t, l):
        d = (v - C) / R; q = nrm(d); lift = .003 + .010 * np.sin(np.pi * np.clip(t * .9, 0, 1)) + .012 * ss(.35, .0, t); k = ss(.66, 1., t)[:, None] * (.006 + .012 * ((l.col * 37 % 5) / 4)); return v + q * lift[:, None] + nrm(q * [1, .35, 1]) * k
    n0 = len(h.L); h.strands(s, f)
    for l in h.L[n0:]: l.col = hl() if l.root[1] > 1.70 else pl()
    L = lambda P, w, **k: h.lock(P, w, **{**dict(th=.40, n=14, peak=.34, root=.50, pw=1.02), **k})
    # crown: broad locks thrown back from the whorl, the ends leaving the head in points
    for a0, a1, e1, l, fl, w in ((-172, -176, 16, .036, .078, .040), (158, 160, 22, .037, .070, .038), (-146, -146, 24, .037, .074, .038), (132, 137, 14, .035, .078, .037), (-118, -124, 12, .034, .074, .036), (108, 117, 22, .034, .066, .034), (-92, -104, 20, .031, .060, .032), (84, 99, 10, .030, .062, .032)):
        L(path(h, a0, 88, a1 + j(3), e1 + j(3), (.020, .030 + l * .15, l * 1.06, l * 1.12, fl)), w * r.uniform(.96, 1.06), col=hl())
    # back and sides: a second storey, longer, kicking out
    for a0, a1, e1, l, fl, w in ((178, 176, -22, .031, .070, .038), (-154, -156, -14, .031, .074, .036), (150, 154, -20, .031, .076, .036), (-128, -134, -20, .029, .076, .034), (124, 131, -10, .029, .070, .034), (-104, -113, -8, .027, .066, .030), (101, 112, -18, .027, .068, .030)):
        L(path(h, a0, 48, a1 + j(3), e1 + j(3), (.008, l * .85, l, l * .95, fl)), w * r.uniform(.96, 1.06), col=pl())
    # nape
    for a, e1, fl, w in ((-170, -54, .050, .032), (164, -50, .048, .032), (-148, -50, .056, .030), (143, -54, .054, .030), (-126, -44, .058, .027), (124, -48, .054, .027)):
        L(path(h, a, 4, a + j(3), e1 + j(3), (.010, .021, .022, .024, fl)), w, col=pl())
    # brow: swept to his left, a long pair framing the face
    for a0, e0, am, em, a1, e1, l, w in ((-10, 66, -18, 36, -29, 9, .034, .0235), (-3, 67, -6, 36, -15, 3, .038, .0225), (5, 67, 6, 36, -3, 6, .040, .0205), (12, 66, 19, 37, 13, 11, .038, .0205), (18, 65, 32, 36, 31, 6, .034, .0225), (-22, 64, -34, 34, -46, 4, .030, .0235), (27, 62, 47, 32, 51, 0, .029, .0235)):
        L([h.on(a0 * 2.2, 86, .021), h.on(a0 * 1.1, e0, .032), h.on(am, em, l), h.on(am * .4 + a1 * .6, em * .35 + e1 * .65, l * .80), h.on(a1, e1, l * .58)], w, root=.52, peak=.46, n=16, th=.34, col=hl(), pw=1.0)
    for sg in (-1, 1):
        L([h.on(sg * 60, 84, .020), h.on(sg * 52, 58, .030), h.on(sg * 58, 34, .032), h.on(sg * 65, 6, .024), h.on(sg * 65, -20, .019), h.on(sg * 58, -46, .018)], .0225, root=.4, peak=.42, n=15, th=.32, col=hl())
        L([h.on(sg * 80, 80, .018), h.on(sg * 72, 50, .030), h.on(sg * 76, 24, .031), h.on(sg * 82, -4, .026), h.on(sg * 85, -28, .032), h.on(sg * 88, -46, .052)], .0230, root=.4, peak=.40, n=14, th=.32, col=hl())
    # two loose hairs of the crown
    L([h.on(-20, 80, .030), h.on(-10, 74, .062), h.on(6, 62, .078), h.on(16, 50, .080)], .0060, n=10, th=.5, root=.6, col=2); L([h.on(150, 80, .030), h.on(140, 72, .066), h.on(124, 60, .080)], .0070, n=9, th=.5, root=.6, col=2)
    # low tail in a gold clasp
    c0 = C + [0, -.040, -.112]; pts = [c0, c0 + [0, -.022, -.060], c0 + [0, -.120, -.108], c0 + [0, -.235, -.124], c0 + [0, -.350, -.122], c0 + [0, -.46, -.112]]; h.chains['lh'] = pts; P0 = np.array(pts)
    for x, z, w, dy, sw in ((0, 0, .028, .0, .0), (-.014, .006, .022, .06, -.014), (.014, .006, .022, .04, .014), (-.022, .013, .017, .14, -.022), (.022, .013, .017, .12, .022), (.004, -.007, .020, .08, .010), (-.006, -.007, .018, .03, -.010)):
        m = lambda k, a, b: P0[k] + [x * a + sw * b, 0, z * a]
        e = P0[5] + [x * .4 + sw * 1.7, dy, z]; h.lock([P0[0] + [x * .25, .004, z * .3], m(1, .85, 0), m(2, 1.25, .2) + [0, dy * .15, 0], m(3, 1.1, .7) + [0, dy * .45, 0], e], w, .50, 15, peak=.30, root=.42, chain='lh', ref=P0[2] + [0, 0, .06], pw=1.1, col=hl())
    return h
