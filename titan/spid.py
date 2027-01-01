"""the weaver of the void: long needles for legs, a dark gem for a belly, a pale mask with eight lights"""
from bugkit import *
LG = [((.16, .74, .38), (.62, 1.44, .92), (.86, .0, 1.62), 'chest'), ((.18, .74, .20), (.86, 1.56, .36), (1.46, .0, .62), 'chest'), ((.18, .74, .02), (.86, 1.54, -.22), (1.44, .0, -.52), 'chest'), ((.15, .74, -.14), (.60, 1.46, -.80), (.86, .0, -1.50), 'chest')]
def clay(h=.012):
    k = int(np.ceil(.55 / h)); c = Clay((-k * h, .35, -1.65), (.55, 1.55, .95), h); a = c.add; a([(0, .76, -.18), (0, .80, .12), (0, .76, .40)], [.12, .175, .12], 0, [(1.05, .7), (1.05, .72), (1, .8)], n=24, name='chest'); a([(0, .76, -.18), (0, .84, -.34)], [.07, .06], .04, name='ab'); a([(0, .90, -.44), (0, 1.02, -.78), (0, .98, -1.12), (0, .80, -1.36)], [.15, .33, .27, .06], .05, (1, 1.05), n=30, name='ab'); a([(0, .74, .42), (0, .76, .60), (0, .66, .72)], [.11, .115, .06], .04, (1, .9), n=12, name='head'); return c.smooth(1)
def parts(c):
    L = []; add = put(L); cr = lambda P, w, bn, both=1, nm='crys', n=7, sd=5: add(sweep([tuple(q) for q in P], w, n=n, sides=sd, mat='crystal', bone=bn, name=nm), both, hard=1); S = Sleeve(c, [(0, .84, -.34), (0, .96, -.60), (0, 1.02, -.84), (0, .96, -1.12), (0, .82, -1.34)], up=(0, 1, 0), reach=.55); C2 = Sleeve(c, [(0, .78, -.20), (0, .80, .12), (0, .76, .40)], up=(0, 1, 0), reach=.4)
    t = np.linspace(0, 1, 7)[:, None]; v = np.linspace(-1, 1, 13)[None]; av = np.abs(v)
    for i, u in enumerate(np.linspace(.04, .72, 5)): add(lay(S, u + t * .24 + .07 * (1 - av) ** 1.2 * t, v * (1.75 - .12 * i), .012 + .05 * t ** 1.4 + .03 * (1 - av) ** 2, .018, .010, mat='plate', bone='ab', name=f'ab{i}'), 0, trim=.012, rmax=.040, gems=1 if i in (1, 2) else 0)
    for i, u in enumerate((.98, .62, .28)): add(lay(C2, u - t * .36 - .06 * (1 - av) ** 1.2 * t, v * 1.5, .010 + .05 * t ** 1.4 + .02 * (1 - av) ** 2, .016, .009, mat='plate', bone='chest', name=f'th{i}'), 0, trim=.010, rmax=.03)
    for u, ph, l in [(.20, 0, .46), (.42, 0, .56), (.64, 0, .44), (.30, .75, .36), (.52, .75, .38), (.84, .3, .30)]: d, T_ = S.dir(u, ph); r = S.at(np.array(u), np.array(ph), .0); q = norm(d + T_ * .55); cr([r, r + q * l * .5, r + q * l], [.040, .050, 0], 'ab', int(ph > 0))
    # face: a narrow mask with lights set in it, and two long curved fangs
    vv = np.abs(np.linspace(-1, 1, 11))[None]; sy = lambda r: np.vstack([r, (np.asarray(r, float) * A(-1, 1, 1))[::-1][1:]]); add(plate(c, loft([sy([(.07, .92, .56), (.035, .94, .60), (0, .95, .62)]), sy([(.125, .84, .60), (.065, .85, .68), (0, .855, .70)]), sy([(.095, .72, .66), (.05, .72, .735), (0, .72, .755)]), sy([(.025, .60, .70), (.012, .595, .72), (0, .59, .725)])], 14, 11), .014, .010 + .02 * (1 - vv), .007, mat='bone', bone='head', name='mask'))
    for x, y, z, r in [(.040, .800, .735, .022), (.075, .845, .690, .016), (.030, .880, .690, .014), (.095, .790, .690, .013)]: add(ball((x, y, z), r, 9, 6, 'eye', 'head', 'eye', (1, 1.2, .7)), 1)
    add(blade([(.045, .64, .70), (.085, .56, .80), (.070, .40, .84), (.030, .27, .78)], [.040, .045, .030, 0], .7, 12, (0, .3, 1), 'crystal', 'jaw', 'fang'), 1, hard=1); add(blade([(.06, .92, .56), (.13, 1.06, .48), (.17, 1.26, .34)], [.03, .034, 0], .5, 9, (0, .4, 1), 'horn', 'head', 'crown'), 1); add(blade([(0, .94, .60), (0, 1.10, .54), (0, 1.34, .38)], [.03, .036, 0], .5, 9, (1, 0, 0), 'horn', 'head', 'crown'), 0)
    for i, (h, k, f, p) in enumerate(LG): leg(add, i, h, k, f, .052, 3)
    for i, (P_, w) in enumerate([([(.12, .70, .52), (.30, .86, .74), (.26, .56, 1.0)], .030)]): add(seg_([A(*P_[0]), A(*P_[1])], [w, w * .9], 'arL', 'palp', n=6), 1); add(blade([P_[1], tuple((A(*P_[1]) + A(*P_[2])) / 2 + A(.03, .02, .03)), P_[2]], [w * .9, w * 1.1, 0], .5, 8, (0, 1, 0), 'crystal', 'arL', 'palpb'), 1, hard=1)
    # silk that never stops falling from the spinnerets
    rng = np.random.default_rng(4); [add(tongue((x, .80, -1.34), (x * 3, -.55, -1), .85, .040, (0, -.35, 0), None, .14, 9, .2, 1, 'flame', 'ab', 'silk', rng), int(x > 0)) for x in (0, .04, .08)]
    return L
B = bugbones(LG, [('hips', None, (0, .78, .06)), ('chest', 'hips', (0, .78, .10)), ('ab', 'chest', (0, .82, -.30)), ('head', 'chest', (0, .76, .44)), ('jaw', 'head', (0, .66, .66))], [('ar' + s, 'head', (.12 * q, .70, .52)) for s, q in (('L', 1), ('R', -1))])
start = lambda n, V: {n: 1.}
CR = [(0, '#0a0616'), (.3, '#24123e'), (.55, '#4a2684'), (.8, '#8a58d8'), (1, '#e0c8ff')]
P = Pal(CR=CR, HD=[(0, '#08050f'), (1, '#2a1a44')], HN=[(0, '#1a0e2a'), (.4, '#5a2f9a'), (.75, '#c088ff'), (1, '#ffffff')], FL=[(0, '#8a4ad0'), (.4, '#d8b8ff'), (1, '#ffffff')], XT=[(0, '#a020e0'), (.45, '#f080ff'), (1, '#ffffff')], BN=('#3a2c4e', '#8a7aa4', '#cabcd8', '#f4ecff'), EY=[(0, '#ffffff'), (.5, '#ffb0ff'), (1, '#e020ff')], EM='#e070ff', gem='#ff9af0', glow=.7, hair=.4, xe=.32)
hide = lambda k, i, sd: scales(i, i.p, lambda Q_: np.full(len(Q_), .035), lambda Q_, N: np.tile(A(0, 0, -1), (len(Q_), 1)), P.HD, edge='#7a4ac0')
if __name__ == '__main__':
    c = clay(); L = parts(c); S = [(c, 'body', 2200, None)]
    if '-l' in sys.argv: look_(S, L, 'sp', [(.55, .2), (1.4, .08), (0, .05), (2.6, .35)], (0, .85, 0), 6.8); sys.exit()
    build('spid', B, S, L, start, paintall(P, hide), dens=dict(body=.6, plate=1.1, mask=1.8), size=2048, eyes=[(s * .040, .800, .75) for s in (1, -1)], tint=(.26, .18, .40), lod='.85,.35,.10', meta=feet(LG))
