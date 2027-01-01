"""the coral crab: a shield of shell with a reef growing on it, one hammer and one shear"""
from bugkit import *
from tide import shell, coral
rng = np.random.default_rng(95)
LG = [((.44, .60, .34), (.88, .92, .50), (1.22, .0, .74), 'chest'), ((.50, .60, .08), (1.00, .98, .10), (1.40, .0, .16), 'chest'), ((.46, .60, -.18), (.92, .92, -.32), (1.26, .0, -.50), 'chest')]
def clay(h=.013): k = int(np.ceil(.85 / h)); c = Clay((-k * h, .28, -.75), (.85, 1.25, .85), h); a = c.add; a([(0, .66, -.34), (0, .72, .0), (0, .66, .36)], [.36, .52, .40], 0, [(1.28, .40), (1.36, .42), (1.30, .38)], n=24, name='chest'); return c.smooth(1)
def parts(c):
    L = []; add = put(L); C_ = Sleeve(c, [(0, .66, -.70), (0, .70, -.30), (0, .72, .05), (0, .68, .40), (0, .62, .75)], up=(0, 1, 0), reach=.9)
    t = np.linspace(0, 1, 9)[:, None]; v = np.linspace(-1, 1, 37)[None]; av = np.abs(v); sc = .5 + .5 * np.cos(v * np.pi * 6)
    D = Dome((0, .60, .02), (.80, .30, .70), pw=.80); fold = sum(np.clip(1 - np.abs(v - q) / .24, 0, 1) for q in (-.66, -.33, 0, .33, .66)); saw = np.abs(((v * 4.5 + .5) % 1) - .5) * 2
    for i, (u, l) in enumerate([(.915, .26), (.72, .27), (.50, .25), (.29, .25)]): add(lay(D, np.clip(u - t * l - (.05 * (1 - av) + .050 * (1 - saw)) * t ** 1.5, .015, 1), v * (1.50 - .02 * i), .012 + .050 * t ** 1.3 + .055 * fold * (.35 + .65 * t) + .075 * (1 - av) ** 2, .034, .016, mat='bone', bone='chest', name=f'sh{i}'), 0, trim=.014)
    for i in range(11): a = -1.25 + 2.5 * i / 10; o = A(np.sin(a) * .74, .60, .06 + np.cos(a) * .60); d = norm(A(np.sin(a), .35, np.cos(a))); l = .30 + .16 * (i % 2); (a >= -1e-6) and add(blade([tuple(o), tuple(o + d * l * .5), tuple(o + d * l + A(0, l * .3, 0))], [.055, .065, 0], .5, 7, (0, 1, 0), 'horn', 'chest', 'rim'), int(a > .01))
    [add(coral(o, d, l, w, 'chest'), int(o[0] > .01)) for o, d, l, w in [((0, .98, -.20), (0, 1, -.3), .44, .050), ((.20, .95, -.12), (.35, 1, -.1), .38, .044), ((.40, .86, .06), (.7, 1, .1), .30, .038), ((.14, .95, .14), (.2, 1, .3), .26, .034), ((.32, .84, -.32), (.5, 1, -.6), .32, .040)]]; add(shell((.10, .92, -.34), (.2, .7, -.7), (0, 1, .4), .20, 7, 'chest', 'fan'), 1); add(ball((0, 1.04, .08), .085, 14, 9, 'core', 'chest', 'pearl'), 0)
    for i, u in enumerate((.90, .72, .54, .36)): add(lay(C_, np.clip(u - t * .24, .02, 1), np.pi + v * 1.45, .008 + .035 * t ** 1.4, .016, .010, mat='plate', bone='chest', name=f'un{i}'), 0, key='un%d' % (i % 2))
    # eyes on stalks, a grille of plates for a mouth
    add(sweep([(.13, .74, .44), (.17, .92, .52), (.19, 1.08, .54)], [.034, .028, .036], n=8, sides=7, mat='horn', bone='earL', name='stalk'), 1); add(ball((.19, 1.12, .55), .050, 12, 8, 'eye', 'earL', 'eye'), 1); [add(blade([(x, .66, .56), (x * 1.05, .56, .64), (x * .8, .42, .62)], [.04, .045, 0], .4, 8, (0, .2, 1), 'plate', 'jaw', 'mouth'), 1) for x in (.05, .13, .21)]
    for i, (h, k, f, p) in enumerate(LG): leg(add, i, h, k, f, .078, 2)
    def claw(sx, w, bns):
        P0, P1, P2 = A(.46, .62, .50), A(.80, .80, .78), A(.66, .66, 1.16); M = lambda p: tuple(A(*p) * A(sx, 1, 1)); ar, fo, pn, tb = bns; add(seg_([M(P0), M((P0 + P1) / 2 + A(0, .06, 0)), M(P1)], [.08, .115, .09], ar, 'arma'), 0); add(seg_([M(P1), M((P1 + P2) / 2 + A(.06, .04, 0)), M(P2)], [.09, .13 * w, .10 * w], fo, 'armb'), 0); add(seg_([M(P2 + A(0, 0, -.06)), M(P2 + A(.02, .03, .20 * w)), M(P2 + A(.0, .02, .46 * w))], [.09 * w, .24 * w, .16 * w], pn, 'palm', th=.62), 0, key='palm'); o = P2 + A(0, .02, .38 * w)
        add(blade([M(o + A(.12, 0, 0) * w), M(o + A(.20, .01, .26) * w), M(o + A(.12, .01, .54) * w), M(o + A(-.04, 0, .70) * w)], np.array([.11, .125, .08, 0]) * w, .5, 12, (0, 1, 0), 'plate', pn, 'nipa'), 0); add(blade([M(o + A(-.06, 0, .0) * w), M(o + A(-.13, .01, .22) * w), M(o + A(-.10, .01, .44) * w), M(o + A(-.02, 0, .60) * w)], np.array([.085, .09, .06, 0]) * w, .5, 11, (0, 1, 0), 'plate', tb, 'nipb'), 0); [add(blade([M(P2 + A(.06, .12, .02 + .12 * j) * A(1, w, w)), M(P2 + A(.10, .26, .0 + .12 * j) * A(1, w, w)), M(P2 + A(.12, .40, -.06 + .12 * j) * A(1, w, w))], [.04, .04, 0], .5, 6, (0, 0, 1), 'horn', pn, 'rim'), 0) for j in range(3)]
    claw(1, 1.35, ('arL', 'foL', 'pnL', 'tbL')); claw(-1, .92, ('arR', 'foR', 'pnR', 'tbR')); return L
B = bugbones(LG, [('hips', None, (0, .68, 0)), ('chest', 'hips', (0, .68, .02)), ('head', 'chest', (0, .70, .40)), ('jaw', 'head', (0, .66, .54)), ('earL', 'head', (.13, .74, .44)), ('earR', 'head', (-.13, .74, .44))], [(n + s, p + s if p != 'chest' else p, tuple(A(*v) * A(q, 1, 1))) for s, q in (('L', 1), ('R', -1)) for n, p, v in [('ar', 'chest', (.46, .62, .50)), ('fo', 'ar', (.80, .80, .78)), ('pn', 'fo', (.66, .66, 1.16)), ('tb', 'pn', (.62, .68, 1.62))]])
start = lambda n, V: {'chest': 1.}
CR = [(0, '#0e3a4c'), (.3, '#1c6e84'), (.55, '#38a8b0'), (.8, '#92e0d4'), (1, '#f2fff8')]
P = Pal(CR=CR, HD=[(0, '#0c2430'), (1, '#1f5464')], HN=[(0, '#8a2448'), (.35, '#e8588a'), (.7, '#ffa8bc'), (1, '#fff2ee')], BN=('#1f5a68', '#58b0b0', '#c0ece0', '#ffffff'), EY=[(0, '#ffffff'), (.35, '#ffe0f0'), (.7, '#ff6aa8'), (1, '#8a1048')], EM='#ff9ad0', gem='#ffffff', glow=.35)
hide = lambda k, i, sd: scales(i, i.p, lambda Q_: np.full(len(Q_), .045), lambda Q_, N: np.tile(A(0, 0, -1), (len(Q_), 1)), P.HD, edge='#5ac0c0')
if __name__ == '__main__':
    c = clay(); L = parts(c); S = [(c, 'body', 1800, None)]
    if '-l' in sys.argv: look_(S, L, 'cb', [(.55, .2), (1.4, .08), (0, .05), (2.6, .35)], (0, .7, .2), 6.6); sys.exit()
    build('crab', B, S, L, start, paintall(P, hide), dens=dict(body=.5, bone=1.2, plate=1.1, coral=.7), size=2048, eyes=[(s * .19, 1.12, .60) for s in (1, -1)], tint=(.24, .30, .42), lod='.80,.33,.10', meta=feet(LG))
