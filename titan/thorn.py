"""the mother of thorns: a stag of living wood, roots for legs, a crown of briars in flower"""
from quadkit import *
from bipkit import barkskin
rng = np.random.default_rng(81)
SP = [(0, 1.80, -.98), (0, 1.90, -.72), (0, 1.80, -.26), (0, 1.76, .20), (0, 1.84, .60), (0, 2.10, .92), (0, 2.46, 1.12), (0, 2.68, 1.24)]
F = [(.24, 1.66, .66), (.29, 1.24, .38), (.30, .74, .54), (.30, .24, .50), (.30, .03, .70)]; Bk = [(.19, 1.76, -.76), (.29, 1.22, -.56), (.28, .78, -1.04), (.28, .25, -.96), (.28, .03, -.78)]; TL = [(0, 1.86, -.96), (0, 1.92, -1.24), (0, 1.76, -1.56), (0, 1.62, -1.90)]; HP = [(0, 1.88, -.74), (0, 1.82, -.22), (0, 1.80, .32)]; NK = [(0, 2.00, .84), (0, 2.34, 1.06)]
def hd(c):
    a = c.add; a([(0, 2.74, 1.24), (0, 2.78, 1.38), (0, 2.70, 1.52)], [.135, .145, .115], .07, (.9, 1), n=14, name='head'); a([(0, 2.68, 1.52), (0, 2.56, 1.70), (0, 2.46, 1.85), (0, 2.42, 1.91)], [.110, .084, .066, .054], .05, [(.9, 1), (.84, 1.05), (.92, 1), (1, .9)], n=24, name='head'); a([(.05, 2.80, 1.48), (.105, 2.77, 1.54), (.09, 2.70, 1.62)], [.034, .036, .014], .025, n=10, name='head'); a([(.098, 2.715, 1.555), (.125, 2.71, 1.56)], [.026, .024], .010, cut=1, name='head'); a([(.036, 2.445, 1.935), (.026, 2.455, 1.89)], [.014, .009], .008, cut=1, name='head')
    for i in range(7): z = -.62 + i * .20; a([(.06, 1.98 - .02 * (i % 2), z), (.22, 1.86, z + .05), (.24, 1.66, z + .02), (.12, 1.50, z + .08)], [.020, .034, .030, .016], .05, n=14, name='trunk')  # roots wound round the ribs
def clay(h=.012): return qclay((-.7, -.03, -1.98), (.62, 3.0, 2.02), h, SP, [.17, .245, .215, .285, .310, .225, .165, .140], [(.88, 1), (.86, 1.02), (.80, 1), (.76, 1.1), (.76, 1.16), (.8, 1.1), (.86, 1), (.9, 1)], F, Bk, TL, [.09, .075, .05, .016], m=.95, mw=1.10, hoof=True, extra=hd)
def branch(o, d, l, w, bone, depth, bend, name='briar', mat='horn', both=1):
    o, d = A(*o), norm(A(*d)); n = 7; P_ = [o]; q = d.copy()
    for i in range(n): q = norm(q + A(*bend) * .22 + rng.normal(size=3) * .13); P_.append(P_[-1] + q * l / n)
    P_ = np.array(P_); R_ = np.interp(np.linspace(0, 1, n + 1), [0, .7, 1], [w, w * .55, 0]); out = [(sweep(P_, R_, n=12, sides=6, mat=mat, bone=bone, name=name), P_[-1])]
    for t in np.linspace(.18, .9, max(3, int(l * 7))): i = t * n; j = int(i); b = P_[j] + (P_[j + 1] - P_[j]) * (i - j); e = norm(np.cross(P_[j + 1] - P_[j], rng.normal(size=3))); L_ = .045 + .05 * (1 - t); out.append((sweep([b, b + e * L_ * .5, b + e * L_ + q * L_ * .3], [w * .34 * (1.1 - t), w * .22 * (1.1 - t), 0], n=4, sides=4, mat='bone', bone=bone, name='prick'), None))
    if depth:
        for t, s in ((.30, 1), (.55, -1), (.75, 1)): i = t * n; j = int(i); b = P_[j]; e = norm(q * .5 + norm(np.cross(q, A(.3 * s, .2, 1.))) * s * .9 + A(0, .35, 0)); out += branch(b, e, l * (.62 - .2 * t), w * .62 * (1.1 - .4 * t), bone, depth - 1, bend, name, mat)
    return out
def parts(c):
    L = []; add = put(L); S = Sleeve(c, SP, reach=.6); e = ball((.108, 2.715, 1.562), .028, 10, 7, 'eye', 'head', 'eye', (.5, .6, 1.25)); add(e, 1)
    tips = []
    for o, d, l, w, dp, bend in [((.075, 2.86, 1.34), (.55, .9, -.30), 1.15, .055, 2, (.10, .30, -.05)), ((.06, 2.84, 1.44), (.35, .8, .45), .62, .036, 1, (0, .3, .2)), ((.10, 2.80, 1.26), (.8, .35, -.6), .80, .040, 1, (.1, .25, -.1))]:
        for p, t in branch(o, d, l, w, 'head', dp, bend): add(p, 1); t is not None and tips.append((t, 'head'))
    for i in range(9):  # a thicket along the back
        u = .86 - i * .092; d, t = S.dir(u, 0); r = S.at(np.array(u), np.array(.25 if i % 2 else 0.), -.03); q = norm(d - t * .75 + A(.45 * (i % 2), 0, 0))
        for p, tp in branch(r, q, .52 + .22 * np.sin(np.pi * i / 8), .034, 'chest' if u > .42 else 'spine' if u > .2 else 'hips', 1 if i % 2 == 0 else 0, (0, .1, -.25)): add(p, i % 2); tp is not None and tips.append((tp, p.bone))
    def flower(p, bn, r):  # five red petals and a lit heart
        n_ = norm(A(p[0] * .6, .8, .55)); a = norm(np.cross(n_, A(0, .2, 1))); b = np.cross(n_, a); add(ball(p + n_ * r * .12, r * .22, 8, 5, 'core', bn, 'pollen'), int(p[0] > .02))
        for k in range(5): q = k * 1.2566; d = a * np.cos(q) + b * np.sin(q); add(blade([tuple(p), tuple(p + d * r * .55 + n_ * r * .28), tuple(p + d * r + n_ * r * .22)], [r * .16, r * .40, 0], .12, 6, tuple(n_), 'petal', bn, 'petal'), int(p[0] > .02), hard=0)
    for p, bn in tips[::2]: flower(p, bn, .085 + .03 * rng.random())
    # moss that hangs from throat, brow and belly; leaves at the shoulder
    for i in range(30):
        u = rng.uniform(.30, .95); ph = rng.uniform(1.7, 3.1); d, t = S.dir(u, ph); add(tongue(S.at(np.array(u), np.array(ph), -.03), norm(d * .25 + A(0, -1, -.05)), rng.uniform(.28, .55), .050, (0, -.02, -.05), None, .09, 8, .3, 1, 'fur', 'skin', 'moss', rng, 1 if i % 2 else -1), 1)
    [add(tongue((x, 2.42, 1.80 - .05 * i), (x * 2, -1, -.1), .40 - .05 * i, .040, (0, .05, -.3), (1, 0, 0), .1, 8, .3, 1, 'fur', 'jaw', 'moss', rng), int(x > 0)) for i, x in enumerate([0, .03, .055])]
    add(blade([(.115, 2.80, 1.28), (.26, 2.82, 1.20), (.42, 2.74, 1.10)], [.03, .062, 0], .16, 9, (.2, 1, .3), 'leafy', 'earL', 'ear'), 1, hard=0); [add(blade([(0, 2.44, 1.925), (0, 2.62, 1.76), (0, 2.80, 1.54), (0, 2.94, 1.38)], [.02, .045, .055, 0], .4, 12, (0, .7, .7), 'bark', 'head', 'nose'), 0)]
    Fa, Fb = limb_(c, (.16, 1.96, .44), F[0], F[1]), limb_(c, F[1], F[2], F[3]); Th, Tb = limb_(c, (.12, 1.92, -.74), Bk[0], Bk[1]), limb_(c, Bk[1], Bk[2])
    for sl, u0, u1, a_, w, nm, bn in [(Fa, .02, .66, 0, 1.0, 'sh0', 'fscL'), (Fa, .42, .98, -.1, .9, 'sh1', 'fthL'), (Th, .02, .72, 0, 1.0, 'hp0', 'bthL'), (Fb, .02, .46, -.6, 1.2, 'gr0', 'fshL'), (Tb, .05, .85, -.6, 1.1, 'gr1', 'bshL')]: add(tile(sl, u0, u1, a_, w, (.014, .060), 9, 9, tip=2.6, keel=.028, thick=.022, rim=.011, mat='bark', bone=bn, name=nm), 1)
    for q, bn, d0 in ((F[1], 'fshL', -1), (Bk[2], 'bpaL', -1)):
        for p, _ in branch(A(*q) + A(.02, .02, -.05), (.25, .8, d0), .34, .028, bn, 0, (0, .3, 0)): add(p, 1)
    for i in range(14): u = .06 + .88 * i / 13; T_ = Sleeve(c, TL, n=50, reach=.3) if i == 0 else T_; ph = i * 2.4; d, t = T_.dir(u, ph); add(tongue(T_.at(np.array(u), np.array(ph), -.01), norm(d * .4 + t), .42, .055, (0, -.15, 0), None, .1, 8, .3, 1, 'fur', 'skin', 'moss', rng), 0)
    hoofs(add, F, Bk, .85); return L
limb_ = lambda c, *p: Sleeve(c, list(p), up=(1, 0, 0), reach=.4, soft=1.)
B = qbones(HP, F, Bk, TL, (0, 2.68, 1.26), (0, 2.58, 1.50), (.11, 2.80, 1.28), NK); start = qstart(HP, F, Bk, TL, NK, (.62, .94, 1.75, 2.02))
BK = [(0, '#1a100c'), (.3, '#3c281c'), (.55, '#6a4a32'), (.8, '#9a7650'), (1, '#d0b080')]
P = Pal(HD=BK, FL=[(0, '#16240e'), (.35, '#355a1c'), (.7, '#7aa838'), (1, '#d2ec7a')], HN=[(0, '#2a1a12'), (.4, '#5e3e28'), (.75, '#94704a'), (1, '#d8b888')], BN=('#5a3a28', '#c89a70', '#f4dcb0', '#fff4e0'), EY=[(0, '#ffffff'), (.4, '#ffd0d8'), (1, '#ff3a5a')], EM='#ff4a6a', gem='#ffd080', HF=('#140c08', '#33221a', '#6a4c36'), hair=0., glow=.15)
flow = lambda P_, N: np.tile(A(0, -.3, -1.), (len(P_), 1))
hide = lambda k, i, sd: barkskin(i, BK, 4, .55, P.EM, .30, ('#23401a', '#56862c', '#a8d050'))
def extra(k, i, sd):
    if i.mat == 'bark': return barkskin(i, BK, sd % 9, .45, P.EM, .2, ('#23401a', '#56862c', '#a8d050'))
    a, b = i.ab[:, 0], i.ab[:, 1]
    if i.mat == 'petal': f = np.abs((b * 2) % 1 - .5) * 2; n = noise(np.stack([a * 6, b * 20, a * 0], 1), 1.5, 3); return OUT(i, .002 * n, ramp(np.clip(a * .9 + (n - .5) * .4 + .1 * f, 0, 1), [(0, '#5a0414'), (.4, '#c81432'), (.8, '#ff4a62'), (1, '#ffb0b4')]), .4, 0, .12)
    if i.mat == 'leafy': return leaf_paint(i, [(0, '#1c3a14'), (.5, '#4c8a28'), (1, '#b8e05a')])
def leaf_paint(i, C): a, b = i.ab[:, 0], i.ab[:, 1]; f = np.abs((b * 2) % 1 - .5) * 2; v = np.abs(np.sin((a * 9 - f * 2.2) * np.pi)); n = noise(np.stack([a * 5, b * 9, a * 0], 1), 1.5, 3); c = ramp(np.clip(a * .7 + (n - .5) * .4 + .15 * v, 0, 1), C); return OUT(i, .002 * v, c * (1 - .3 * ss(.12, .03, f))[:, None], .5, 0, 0)
if __name__ == '__main__':
    c = clay(); L = parts(c); S = [(c, 'body', 7000, None)]
    if '-l' in sys.argv: look_(S, L, 'th', [(1.4, .04), (.55, .06), (0, 0), (2.5, .25)], (0, 1.95, -.05), 9.4); sys.exit()
    build('thorn', B, S, L, start, paintall(P, hide, extra), dens=dict(body=.9, briar=.8, prick=.6, petal=1.2, fur=.9, bark=1.1, nose=1.2), size=2048, eyes=[(s * .118, 2.715, 1.57) for s in (1, -1)], tint=(.28, .24, .30), lod='.50,.20,.06')
