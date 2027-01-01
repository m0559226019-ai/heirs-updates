"""the giant of ice: a dead king of the peaks, armoured in glacier, a blade frozen to his arm"""
from bipkit import *
rng = np.random.default_rng(71)
J = dict(hips=(0, 1.22, 0), waist=(0, 1.46, .0), chest=(0, 1.92, .03), neck=(0, 2.18, .08), head=(0, 2.36, .14), sh=(.48, 2.06, .02), el=(.66, 1.52, -.04), wr=(.72, 1.04, .12), ha=(.73, .90, .16), hp=(.19, 1.18, 0), kn=(.25, .68, .07), an=(.26, .15, -.04), to=(.28, .06, .18))
R_ = dict(hips=.175, waist=.135, chest=.255, neck=.10, sh=.125, ar=.095, el=.075, fo=.095, wr=.062, ha=.078, th=.125, kn=.078, sh2=.082, an=.056, tf=[(1.1, .85), (1.05, .82), (1.25, .84), (1, 1)])
def hd(c): a = c.add; a([(0, 2.36, .09), (0, 2.44, .13), (0, 2.36, .20)], [.100, .110, .075], .05, (.86, 1), n=12, name='head'); a([(0, 2.32, .19), (0, 2.23, .19)], [.062, .040], .03, name='head'); a([(.046, 2.395, .245), (.056, 2.395, .260)], [.026, .024], .008, cut=1, name='head'); a([(0, 2.335, .275), (0, 2.36, .25)], [.014, .010], .006, cut=1, name='head'); [a([(x, 2.29, .262), (x, 2.255, .255)], [.0065, .0065], .004, cut=1, name='head') for x in (.012, .034)]
def parts(c):
    L = []; add = put(L); cr = lambda P, w, bn, both=1, nm='crys', n=7, sd=5: add(sweep([tuple(q) for q in P], w, n=n, sides=sd, mat='crystal', bone=bn, name=nm), both, hard=1); bl = lambda P, w, bn, both=1, nm='ice', th=.24, up=(1, .1, .2), n=11, mat='plate': add(blade(P, w, th, n, up, mat, bn, nm), both)
    e = ball((.050, 2.395, .246), .017, 10, 7, 'eye', 'head', 'eye', (1, .8, .5)); add(e, 1)
    for x, y, z, l, lean in [(0, 2.50, .20, .46, 0), (.055, 2.50, .18, .36, .12), (.100, 2.47, .13, .44, .26), (.115, 2.44, .05, .30, .40), (.09, 2.44, -.03, .34, .30)]: o = A(x, y, z); d = norm(A(lean, 1, -.12 - (.10 - z) * .4)); cr([o - d * .05, o + d * l * .45, o + d * l], [.026, .034, 0], 'head', int(x > 0), 'crown')
    bl([(.020, 2.44, .262), (.070, 2.46, .235), (.125, 2.44, .14), (.16, 2.42, .03)], [.010, .030, .034, 0], 'head', 1, 'brow'); bl([(.06, 2.33, .23), (.105, 2.26, .15), (.12, 2.16, .06)], [.022, .034, 0], 'head', 1, 'brow')
    S = Sleeve(c, [(0, 1.18, 0), (0, 1.46, 0), (0, 1.92, .03), (0, 2.18, .08)], up=(0, 0, -1), reach=.6)
    for r, (u, w, n) in enumerate([(.80, .50, 4), (.60, .46, 4), (.42, .44, 4)]):
        for i in range(n): ph = np.pi - (i + (.0 if r % 2 == 0 else .5)) * .78; add(tile(S, u + .16, u - .12, ph, w, (.016, .055), 9, 9, tip=2.2, keel=.030, thick=.022, rim=.010, mat='plate', bone='chest' if r < 2 else 'spine', name=f'cu{r}{i}'), int(abs(ph - np.pi) > .01), trim=.010, rmax=.034, key=f'cu{r}{i}')
    add(ball(tuple(S.at(np.array(.66), np.array(np.pi), .07)), .048, 12, 8, 'core', 'chest', 'heart', (1, 1.5, .6)))
    # shoulders: three tongues of glacier each side; back: a fan of spears
    bl([(.36, 2.14, .06), (.56, 2.34, .02), (.76, 2.44, -.04), (.98, 2.42, -.12)], [.09, .165, .13, 0], 'arL', th=.30, up=(0, .9, .4)); bl([(.42, 2.08, .10), (.64, 2.16, .08), (.86, 2.14, .02)], [.08, .15, 0], 'arL', th=.30, up=(.2, .8, .5)); bl([(.44, 2.00, .14), (.62, 1.96, .13), (.76, 1.82, .08)], [.07, .125, 0], 'arL', th=.30, up=(.5, .5, .6))
    for x, y, l, dx, dz in [(0, 2.10, .95, 0, -.5), (.13, 2.08, .84, .24, -.55), (.25, 2.02, .70, .50, -.6), (.10, 1.90, .60, .15, -1.0), (.26, 1.86, .52, .55, -1.0)]: o = A(x, y, -.17); d = norm(A(dx, 1, dz)); cr([o - d * .08, o + d * l * .35, o + d * l * .7, o + d * l], [.04, .070, .052, 0], 'chest', int(x > 0), 'spear', 8)
    Sa, Sf, St, Ss = limb(c, J['sh'], J['el']), limb(c, J['el'], J['wr']), limb(c, J['hp'], J['kn']), limb(c, J['kn'], J['an'])
    for sl, u0, u1, a_, w, nm, bn in [(Sa, .45, 1.0, 0, 1.2, 'arm', 'arL'), (Sf, .0, .60, 0, 1.4, 'fore0', 'foL'), (Sf, .42, 1.0, 0, 1.4, 'fore1', 'foL'), (St, .0, .60, .2, 1.3, 'th0', 'thL'), (St, .45, 1.02, .5, 1.2, 'th1', 'thL'), (Ss, .0, .62, .9, 1.5, 'gr0', 'shL'), (Ss, .45, 1.0, .9, 1.5, 'gr1', 'shL')]: add(tile(sl, u0, u1, a_, w, (.014, .050), 9, 11, tip=2.4, keel=.030, thick=.020, rim=.010, mat='plate', bone=bn, name=nm), 1, trim=.010, rmax=.030)
    bl([(.26, .70, .17), (.29, .86, .26), (.32, 1.06, .28)], [.055, .060, 0], 'shL', th=.4); bl([(.66, 1.56, -.08), (.74, 1.70, -.22), (.80, 1.92, -.34)], [.055, .070, 0], 'foL', th=.35)
    # icicles hang from belt and arms
    for i in range(11): q = i / 10 * 3.0 + .06; d = A(np.sin(q), 0, np.cos(q)); l = .30 + .28 * rng.random(); o = A(0, 1.22, 0) + d * A(.20, 1, .16); bl([o, o + A(0, -l * .4, 0) + d * .05, o + A(0, -l, 0) + d * .04], [.055, .062, 0], 'hips', 1, 'belt', .35, tuple(d), 8)
    # the blade frozen to his right arm (built on the left, shown on one side only)
    w_ = A(-.73, 1.0, .14); d = norm(A(-.05, -.42, 1)); up_ = A(1, 0, 0); s = np.cross(d, up_); pts = [w_ - d * .42, w_ - d * .05, w_ + d * .55, w_ + d * 1.15, w_ + d * 1.62]; add(blade([tuple(p + s * o) for p, o in zip(pts, [.0, .0, .03, .02, -.08])], [.05, .13, .185, .150, 0], .10, 18, (1, 0, 0), 'crystal', 'foR', 'sword'), 0, hard=1); [add(blade([tuple(w_ + d * t + s * .10), tuple(w_ + d * (t + .12) + s * .26), tuple(w_ + d * (t + .30) + s * .34)], [.05, .05, 0], .3, 6, (1, 0, 0), 'crystal', 'foR', 'crys'), 0, hard=1) for t in (.15, .45, .78)]
    hand(add, J, .20, .032, 'hide', 4, curl=.5); [add(sweep([(.28 + (i - 1) * .055, .06, .14), (.285 + (i - 1) * .06, .07, .22), (.285 + (i - 1) * .062, .01, .30)], [.036, .034, 0], n=6, sides=5, mat='crystal', bone='ftL', name='crys'), 1, hard=1) for i in range(3)]; return L
B = bbones(J); start = bstart(J)
IC = [(0, '#0e2648'), (.25, '#1f5488'), (.5, '#4a94c8'), (.75, '#9ad4f0'), (1, '#f0fbff')]
P = Pal(CR=IC, HD=[(0, '#0a1020'), (.35, '#1c2a44'), (.65, '#3a5274'), (1, '#8aa6c4')], XT=[(0, '#1a5aa8'), (.4, '#4ab0f0'), (.75, '#b0ecff'), (1, '#ffffff')], EY=[(0, '#ffffff'), (.5, '#b8f0ff'), (1, '#2a9cff')], EM='#8fdcff', gem='#d8f6ff', glow=.6, gold=None)
def hide(k, i, sd): return rockskin(i, P.HD, 5, .30, ('#8fb0cc', '#d4e6f4', '#ffffff'), P.EM, .35, .75)
if __name__ == '__main__':
    c = bclay(J, R_, .012, hd, top=.45); L = parts(c); S = [(c, 'body', 5200, None)]
    if '-l' in sys.argv: look_(S, L, 'tt', [(.45, .08), (1.4, .05), (0, 0), (2.6, .2)], (0, 1.6, 0), 7.4); sys.exit()
    build('titan', B, S, L, start, paintall(P, hide), dens=dict(body=.9, plate=1.4, sword=.9), size=2048, eyes=[(s * .050, 2.395, .262) for s in (1, -1)], tint=(.24, .30, .50), lod='.62,.25,.08')
