"""four-legged bodies from a few joints: spine, legs, tail. Heads are laid on afterwards"""
from kit import *
def qclay(lo, hi, h, SP, SR, SF, F, Bk, TL=None, TR=None, m=1., mw=1., hoof=False, extra=None):
    """SP spine points, SR radii, SF flattening. F, Bk: [shoulder/hip, elbow/knee, wrist/hock, fetlock, toe]. m: how thick the limbs, mw: how wide the muscles"""
    k = int(np.ceil(hi[0] / h)); c = Clay((-k * h, lo[1], lo[2]), hi, h); a = c.add; a(SP, SR, 0, SF, n=80, name='trunk'); s = np.linalg.norm(A(*F[0]) - A(*F[1])); u = lambda p, q, t, o=(0, 0, 0): tuple(A(*p) * (1 - t) + A(*q) * t + A(*o) * s)
    f0, f1, f2, f3, f4 = F; r = lambda *v: [x * s * m for x in v]
    a([u(f0, f1, -.75, (-.20, .05, -.30)), u(f0, f1, -.28, (-.03, 0, -.08)), f0], r(.20 * mw, .34 * mw, .30 * mw), .20 * s, (.62, 1.2), n=20, name='fth'); a([f0, u(f0, f1, .5, (.03, 0, .04)), f1], r(.30 * mw, .27, .19), .13 * s, (.84, 1), n=18, name='fth'); a([u(f0, f1, -.2, (-.02, 0, -.42)), u(f0, f1, .45, (0, 0, -.26)), u(f0, f1, .96, (0, 0, -.10))], r(.20 * mw, .22 * mw, .13), .13 * s, (.75, 1), n=16, name='fth')
    a([u(f1, f2, .02), u(f1, f2, .35, (.01, 0, .03)), u(f1, f2, .75), f2], r(.19, .18, .125, .12), .09 * s, (.86, 1.05), n=20, name='fsh'); a([f2, u(f2, f3, .5), f3], r(.118, .098, .118), .07 * s, n=12, name='fpa'); a([f3, u(f3, f4, .6)], r(.125, .135 if hoof else .15), .07 * s, (1.1, .9), name='fpa' if hoof else 'fft')
    b0, b1, b2, b3, b4 = Bk; q = np.linalg.norm(A(*b0) - A(*b1)); u2 = lambda p, w, t, o=(0, 0, 0): tuple(A(*p) * (1 - t) + A(*w) * t + A(*o) * q); r = lambda *v: [x * q * m for x in v]
    a([u2(b0, b1, -.28, (-.12, 0, 0)), u2(b0, b1, .10, (.02, 0, 0)), u2(b0, b1, .62, (.02, 0, 0))], r(.22 * mw, .36 * mw, .28 * mw), .20 * q, (.66, 1.18), n=20, name='bth'); a([u2(b0, b1, .08, (0, 0, -.26)), u2(b0, b1, .58, (0, 0, -.24)), u2(b0, b1, .98, (0, 0, -.16))], r(.22 * mw, .21 * mw, .13), .20 * q, (.74, 1), n=16, name='bth'); a([u2(b0, b1, .45, (0, 0, .06)), u2(b0, b1, .85, (0, 0, .03)), b1], r(.22, .18, .145), .12 * q, n=14, name='bth')
    a([b1, u2(b1, b2, .38, (.01, 0, 0)), u2(b1, b2, .8), b2], r(.155, .148, .092, .088), .09 * q, (.86, 1.05), n=20, name='bsh'); a([u2(b1, b2, .30, (0, 0, -.10)), u2(b1, b2, .75, (0, -.0, -.07)), u2(b1, b2, 1.0, (0, .02, -.06))], r(.08, .055, .05), .07 * q, n=12, name='bsh'); a([b2, u2(b2, b3, .5), b3], r(.094, .080, .096), .06 * q, n=12, name='bpa'); a([b3, u2(b3, b4, .6)], r(.105, .115 if hoof else .125), .06 * q, (1.1, .9), name='bpa' if hoof else 'bft')
    if TL: a(TL, TR, .05, n=40, name='tl')
    if extra: extra(c)
    return c.smooth(1)
def qbones(SP_, F, Bk, TL, head, jaw, ear, neck, extra=()):
    """SP_: hips, spine, chest places. neck: list of places"""
    B = [('hips', None, SP_[0]), ('spine', 'hips', SP_[1]), ('chest', 'spine', SP_[2])]; p = 'chest'
    for i, n in enumerate(neck): nm = 'neck' + (str(i) if i else ''); B.append((nm, p, n)); p = nm
    B += [('head', p, head), ('jaw', 'head', jaw)]; sc = A(*F[0]) + (A(*F[0]) - A(*F[1])) * .75 + A(-.35 * F[0][0], 0, -.12 * (F[0][1] - F[1][1]))
    for s, q in (('L', 1), ('R', -1)): B += [(n + s, p_ + s if p_ not in ('chest', 'hips', 'head') else p_, tuple(A(*v) * A(q, 1, 1))) for n, p_, v in [('ear', 'head', ear), ('fsc', 'chest', tuple(sc)), ('fth', 'fsc', F[0]), ('fsh', 'fth', F[1]), ('fpa', 'fsh', F[2]), ('fft', 'fpa', F[3]), ('bth', 'hips', Bk[0]), ('bsh', 'bth', Bk[1]), ('bpa', 'bsh', Bk[2]), ('bft', 'bpa', Bk[3])]]
    B += [(f'tl{i}', f'tl{i - 1}' if i else 'hips', p) for i, p in enumerate(TL[:-1])]; return B + list(extra)
def qstart(SP_, F, Bk, TL, neck, split_):
    """split_: (z from, z to, y from, y to) where the chest gives way to the neck"""
    z0, z1, y0, y1 = split_; nm = ['neck' + (str(i) if i else '') for i in range(len(neck))]
    def f(n, V):
        y, z = V[:, 1], V[:, 2]
        if n == 'trunk':
            k = ss(z0, z1, z) * ss(y0, y1, y); a = tri([p[2] for p in SP_], z); o = dict(hips=a[0] * (1 - k), spine=a[1] * (1 - k), chest=a[2] * (1 - k)); D = np.linalg.norm(V[:, None] - np.array([(A(*p) + A(*q)) / 2 for p, q in zip(neck, neck[1:] + [tuple(A(*neck[-1]) * 2 - A(*(neck[-2] if len(neck) > 1 else SP_[2])))])])[None], axis=2); w = np.exp(-(D / (.6 * np.linalg.norm(A(*neck[0]) - A(*SP_[2])))) ** 2) + 1e-9; w /= w.sum(1, keepdims=True)
            for i, m in enumerate(nm): o[m] = w[:, i] * k
            return o
        if n in ('head', 'jaw', 'chest', 'hips', 'spine'): return {n: 1.}
        if n == 'fth': c = (F[0][1] + (F[0][1] - F[1][1]) * .15); d = (F[0][1] - F[1][1]) * .35; k = ss(c - d, c + d, y); return dict(fscL=k, fthL=1 - k)
        if n == 'bth': c = Bk[0][1]; d = (Bk[0][1] - Bk[1][1]) * .3; k = ss(c - d, c + d, y) * .8; return dict(hips=k, bthL=1 - k)
        if n in ('fpa', 'bpa'): c = (F if n[0] == 'f' else Bk)[3][1]; k = ss(c - .02, c + .03, y); return {n + 'L': k, n[0] + 'ftL': 1 - k}
        if n == 'tl': k = ss(TL[0][2] + .02, TL[0][2] - .08, z); L_ = np.linalg.norm(A(*TL[0]) - A(*TL[1])); w = seg(V, TL, [f'tl{i}' for i in range(len(TL) - 1)], L_ * .5); o = {a: b * k for a, b in w.items()}; o['hips'] = 1 - k; return o
        return {n + 'L': 1.}
    return f
def hoofs(add, F, Bk, w=1., mat='hoof'):
    for q, bn in ((F, 'fftL'), (Bk, 'bftL')):
        x, y, z = q[3]; t = A(*q[4]); r = y * .36 * w
        for s in (-1, 1): add(sweep([(x + s * r * .42, y * .98, z + r * .1), (x + s * r * .58, y * .66, z + (t[2] - z) * .30), (x + s * r * .62, y * .30, z + (t[2] - z) * .62), (x + s * r * .5, .006, t[2])], [r * .92, r * 1.12, r * 1.14, r * .32], np.array([[.92, 0], [.62, .60], [.05, .90], [-.55, .82], [-.80, .30], [-.80, -.30], [-.55, -.82], [.05, -.90], [.62, -.60]]), n=8, up=(0, .7, .7), mat=mat, bone=bn, name='hoof'), 1)
def claws(add, F, Bk, l=.10, n=4, w=.026, mat='claw'):
    for q, bn in ((F, 'fftL'), (Bk, 'bftL')):
        x, y, z = q[4]
        for i in range(n): o = (i - (n - 1) / 2); xx = x + o * w * 1.9; zz = z - abs(o) * w * .6; add(sweep([(xx, y + w * .5, zz - l * .3), (xx, y + w * .9, zz + l * .25), (xx, y + w * .3, zz + l * .7), (xx, .004, zz + l)], [w * .75, w * .68, w * .46, 0], n=7, sides=6, mat=mat, bone=bn, name='claw'), 1)
