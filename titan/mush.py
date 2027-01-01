"""the whispering mushroom: a masked dancer on a twisted stem, under a cap cut like a parasol of blades"""
from bipkit import *
rng = np.random.default_rng(33)
J = dict(hips=(0, .64, 0), waist=(0, .76, 0), chest=(0, .96, .01), neck=(0, 1.10, .02), head=(0, 1.24, .05), sh=(.115, 1.02, .0), el=(.24, .82, .0), wr=(.29, .60, .10), ha=(.30, .54, .13), hp=(.065, .62, 0), kn=(.095, .35, .05), an=(.10, .09, -.01), to=(.11, .035, .10))
R = dict(hips=.075, waist=.050, chest=.070, neck=.030, sh=.034, ar=.028, el=.024, fo=.028, wr=.018, ha=.020, th=.050, kn=.032, sh2=.036, an=.022)
C0 = A(0, 1.455, -.02)
def clay(h=.0085): c = bclay(J, R, h, lambda c: c.add([(0, 1.18, .03), (0, 1.26, .05), (0, 1.36, .02)], [.050, .072, .060], .03, (.95, 1), n=14, name='head'), top=.5); return c
def cap(C, r, h, n, name, mat='cap', bone='hat', tilt=.0, rows=13, cols=97, spike=.16, droop=.12, lift=0.):
    """a bell of blades: n points on the rim, a ridge down each"""
    t = np.linspace(0, 1, rows)[:, None]; v = np.linspace(np.pi, 3 * np.pi, cols)[None]; w = np.abs((((v / np.pi - 1) / 2 * n) % 1) - .5) * 2; pt = (1 - w) ** 1.0; rr = r * (t ** .72) * (1 + spike * (1 - pt) * t ** 2.2); y = h * (1 - t ** 1.9) - droop * t ** 5 * (1 - pt) + .030 * (1 - pt) ** 3 * np.sin(np.pi * np.clip(t, 0, 1)); X = np.stack([np.sin(v) * rr, y + 0 * v, np.cos(v) * rr], -1) @ rotm((1, 0, 0), tilt).T + C
    class D_:
        def grad(q, Y): q_ = np.reshape(Y, (-1, 3)) - C; l = np.linalg.norm(q_ * A(1, 0, 1), axis=1, keepdims=True); return norm(q_ * A(1, 0, 1) * .8 + A(0, 1, 0) * np.maximum(.04, r * 1.05 - l))
    return plate(D_(), X, .014, 0, .006, snapit=False, mat=mat, bone=bone, name=name)
def parts(c):
    L = []; add = put(L); bl = lambda P, w, bn, nm, both=1, th=.24, up=(0, 1, .2), mat='horn', n=12, **x: add(blade(P, w, th, n, up, mat, bn, nm), both, **x)
    add(cap(C0, .60, .30, 11, 'cap', tilt=-.16), 0); add(cap(C0 + A(0, .240, -.05), .235, .20, 7, 'cap2', tilt=-.20, rows=10, cols=71, spike=.22, droop=.06), 0); bl([(0, 1.80, .05), (0, 1.94, .03), (0, 2.06, -.04), (0, 2.10, -.14)], [.030, .024, .016, 0], 'hat', 'tip', 0, .9, (1, 0, 0), 'gold', 12)
    # gills beneath, each a thin blade with light along its edge
    for i in range(44): a = (i + .5) / 44 * 2 * np.pi; d = A(np.sin(a), 0, np.cos(a)); (d[0] > 0) and add(blade([tuple(C0 + d * .07 + A(0, .06, 0)), tuple(C0 + d * .26 + A(0, .030, .0)), tuple(C0 + d * .46 + A(0, -.01, -.02 * d[2])), tuple(C0 + d * .58 + A(0, -.030, -.05 * d[2]))], [.030, .060, .045, 0], .07, 9, (np.cross(d, (0, 1, 0))), 'gill', 'hat', 'gill'), 1, key='gill%d' % (i % 4))
    # threads with drops of light that hang from the rim
    for i in range(11): a = (i + .5) / 11 * 2 * np.pi; d = A(np.sin(a), 0, np.cos(a)); p = C0 + d * .665 + A(0, -.085 - .06 * d[2], 0); l = rng.uniform(.16, .42); (d[0] > -1e-6) and (add(sweep([tuple(p), tuple(p + A(0, -l * .5, 0) + d * .01), tuple(p + A(0, -l, 0))], [.0045, .0035, .003], n=8, sides=4, mat='gold', bone='hat', name='thread'), int(d[0] > 1e-6)), add(ball(tuple(p + A(0, -l - .018, 0)), .016, 9, 7, 'core', 'hat', 'drop', (1, 1.5, 1)), int(d[0] > 1e-6)))
    # a mask like a seed, two slanted eyes; a ruff of thin frills
    sy = lambda r: np.vstack([r, (np.asarray(r, float) * A(-1, 1, 1))[::-1][1:]]); vv = np.abs(np.linspace(-1, 1, 9))[None]; add(plate(c, loft([sy([(.050, 1.345, .095), (.026, 1.35, .118), (0, 1.352, .126)]), sy([(.078, 1.275, .088), (.042, 1.278, .128), (0, 1.28, .142)]), sy([(.050, 1.195, .088), (.026, 1.19, .116), (0, 1.188, .128)]), sy([(.010, 1.125, .090), (.005, 1.122, .098), (0, 1.12, .102)])], 14, 9), .008, .006 + .012 * (1 - vv), .004, mat='bone', bone='head', name='mask')); [add(blade([(.016, 1.262, .146), (.040, 1.276, .136), (.066, 1.300, .106)], [.005, .012, 0], .6, 7, (0, 1, 0), 'eye', 'head', 'eye'), 1)]
    S = Sleeve(c, [(0, .58, 0), (0, .76, 0), (0, .96, .01), (0, 1.10, .02)], up=(0, 0, 1), reach=.25)
    for r, (u, n_, l, o) in enumerate([(.99, 13, .20, .9), (.66, 11, .17, .75), (.30, 13, .26, .6)]):
        for i in range(n_): a = -np.pi + (i + .5) / n_ * 2 * np.pi; d, t = S.dir(u, a); (d[0] > -1e-6) and add(blade([tuple(S.at(np.array(u), np.array(a), -.01)), tuple(S.at(np.array(u), np.array(a), .0) + d * l * .5 - t * l * .35), tuple(S.at(np.array(u), np.array(a), .0) + d * l * o * .75 - t * l)], [l * .16, l * .24, 0], .12, 8, tuple(np.cross(d, t)), 'frill', 'chest' if r < 2 else 'hips', 'frill%d' % r), int(d[0] > 1e-6))
    # limbs: bracers of bark and long fingers; toes like roots
    for a, b, bn, w in [('el', 'wr', 'foL', .034), ('kn', 'an', 'shL', .042)]: p, q = A(*J[a]), A(*J[b]); [bl([tuple(p * (1 - s) + q * s + o), tuple(p * (.6 - s * .6) + q * (.4 + s * .6) + o * 2.2), tuple(p * (.35 - s * .35) + q * (.65 + s * .35) + o * 2.6)], [w * .6, w * .8, 0], bn, 'bark', 1, .4, (0, 0, 1)) for s, o in [(.08, A(.020, 0, .008)), (.14, A(-.010, 0, .026)), (.12, A(-.008, 0, -.026))]]
    hand(add, J, .20, .0095, 'horn', 3, 'haL', .35); an = A(*J['an']); [add(sweep([tuple(an), tuple(an + A(np.sin(a) * .07, -.045, np.cos(a) * .08)), tuple(an + A(np.sin(a) * .15, -.075, np.cos(a) * .18))], [.018, .016, 0], n=8, sides=6, mat='horn', bone='ftL', name='root'), 1) for a in (-.6, .1, .9, 3.0)]
    for i in range(3): bl([(.05 + .05 * i, 1.06 - .02 * i, -.02), (.12 + .06 * i, 1.13 - .03 * i, -.05), (.17 + .09 * i, 1.22 - .07 * i, -.11)], [.018, .026, 0], 'clL', 'prick', 1, .4, (0, 0, 1))
    return L
B = bbones(J, None, [('hat', 'head', (0, 1.36, .01))]); start_ = bstart(J); start = lambda n, V: start_(n, V)
P = Pal(HD=[(0, '#1a2430'), (.35, '#3e5a64'), (.7, '#9ac4bc'), (1, '#e8fff4')], HN=[(0, '#101c26'), (.35, '#2c5058'), (.7, '#6ab4a4'), (1, '#d8ffe8')], BN=('#8a9a9a', '#dcece4', '#ffffff', '#ffffff'), CR=[(0, '#0c1c2a'), (.5, '#2a7a84'), (1, '#c0fff0')], EY=[(0, '#ffffff'), (.5, '#a0ffe8'), (1, '#20d8b8')], EM='#7dffe0', gem='#d8fff4', glow=.7)
hide = lambda k, i, sd: barkskin(i, P.HD, 3, .5, P.EM, .32)
def extra(k, i, sd):
    if i.mat == 'cap':
        st = i.st if i.p.x.get('top') else i.m2; q = i.P - C0; r = np.hypot(q[:, 0], q[:, 2]); R_ = .62 if k.startswith('cap') and 'cap2' not in k else .25; t = np.clip(r / R_, 0, 1.2); a = np.arctan2(q[:, 0], q[:, 2]); n = noise(i.P, 9, 4); n2 = noise(np.stack([a * 7, t * 2.2, a * 0], 1), 1.6, 3); g = np.clip(.95 - t * .80 + (n2 - .5) * .40 + (n - .5) * .25, 0, 1)
        if not i.p.x.get('top'): return .002 * n, ramp(np.clip(t * .8 + (n - .5) * .3, 0, 1), [(0, '#123240'), (.6, '#2a8a8c'), (1, '#a8ffe8')]), .5, 0 * n, .35 * ss(.5, 1, t)
        c = ramp(g, [(0, '#0e1f3c'), (.3, '#1c4a72'), (.55, '#2c8c9c'), (.8, '#7ae0cc'), (1, '#f0fff4')]); e, idc, _ = vorc(i.P, 9 if R_ > .3 else 16, 5); sp = ss(.30, .42, e) * ss(.45, .7, idc); ring = ss(.16, .22, e) * (1 - ss(.28, .34, e)) * ss(.45, .7, idc); c = mixc(c, hexc('#e8fff8'), sp); c = mixc(c, hexc('#0a1830'), ring * .6); m = ss(.030, .012, i.ed) * ss(.62, .80, t); c = mixc(c, hexc('#c8fff0'), m); sr = np.sin(a * 60 + n2 * 9) * .5 + .5; return .005 * sp + .0015 * sr + .003 * m, c * (.86 + .2 * sr)[:, None], .30 + .2 * (n - .5) - .1 * sp, 0 * n, .70 * sp + .55 * m + .04
    if i.mat == 'gill': a, b = i.ab[:, 0], i.ab[:, 1]; y = np.abs((b * 2) % 1 - .5) * 2; n = noise(i.P, 22, 3); return .001 * n, ramp(np.clip(.15 + a * .5 + y * .3 + (n - .5) * .3, 0, 1), [(0, '#173a48'), (.5, '#3aa8a0'), (1, '#e4fff6')]), .5, 0 * a, np.clip(.22 + .5 * ss(.75, 1, y) + .25 * n, 0, 1)
    if i.mat == 'frill': a, b = i.ab[:, 0], i.ab[:, 1]; y = np.abs((b * 2) % 1 - .5) * 2; n = noise(i.P, 16, 4); ry = np.sin(y * 14 + n * 4) * .5 + .5; return .0015 * ry, ramp(np.clip(.10 + a * .8 + (n - .5) * .35 + .08 * ry, 0, 1), [(0, '#14243e'), (.4, '#2a6a86'), (.75, '#86dccc'), (1, '#f6fff8')]), .42, 0 * a, .45 * ss(.72, 1, a)
if __name__ == '__main__':
    c = clay(); L = parts(c); S = [(c, 'body', 2600, None)]
    if '-l' in sys.argv: look_(S, L, 'mu', [(.45, .0), (1.4, .1), (0, -.15), (2.6, .35)], (0, 1.0, 0), 4.4); sys.exit()
    build('mush', B, S, L, start, paintall(P, hide, extra), dens=dict(body=.8, cap=1.6, cap2=1.6, gill=.8, mask=1.8, frill0=.9), size=2048, eyes=[(s * .04, 1.276, .145) for s in (1, -1)], tint=(.20, .28, .40), lod='.8,.32,.10')
