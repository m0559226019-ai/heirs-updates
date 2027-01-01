"""the glass scorpion: a low blade of a body, plates like panes, a tail that carries a lit needle"""
from bugkit import *
rng = np.random.default_rng(91)
LG = [((.22, .56, .42), (.62, .92, .70), (1.02, .0, .98), 'chest'), ((.24, .56, .18), (.74, 1.0, .24), (1.20, .0, .34), 'chest'), ((.24, .56, -.06), (.74, 1.0, -.20), (1.18, .0, -.34), 'hips'), ((.20, .56, -.28), (.60, .96, -.62), (.94, .0, -1.0), 'hips')]
SP = [(0, .58, -.70), (0, .62, -.40), (0, .60, -.05), (0, .58, .32), (0, .54, .62)]; TL = [(0, .60, -.62), (0, .82, -.98), (0, 1.26, -1.20), (0, 1.76, -1.16), (0, 2.12, -.84), (0, 2.22, -.44)]
def clay(h=.011): k = int(np.ceil(.5 / h)); c = Clay((-k * h, .25, -1.0), (.5, .95, .95), h); a = c.add; a(SP, [.13, .20, .23, .22, .12], 0, [(1.05, .62), (1.15, .66), (1.18, .66), (1.12, .66), (1.1, .7)], n=40, name='trunk'); return c.smooth(1)
def parts(c):
    L = []; add = put(L); S = Sleeve(c, SP, reach=.4)
    # overlapping panes on the back, each drawn to three points
    t = np.linspace(0, 1, 7)[:, None]; v = np.linspace(-1, 1, 15)[None]; av = np.abs(v)
    for i, u in enumerate(np.linspace(.96, .10, 8)): b = 1 + .25 * np.sin(np.pi * i / 7); add(lay(S, u - t * .165 * b - (.045 * (1 - av) ** 1.2 + .030 * (av > .6) * (av - .6) / .4 * (1.6 - av)) * t, v * 1.62, .012 + .055 * t ** 1.4 + .030 * (1 - av) ** 2, .020, .010, mat='plate', bone='chest' if i < 4 else 'hips', name='pane%d' % i), 0, trim=.012, rmax=.030, gems=0, key='pane%d' % (i % 4))
    for i in range(6): u = .84 - i * .13; r = S.at(np.array(u), np.array(0.), .05); add(blade([tuple(r), tuple(r + A(0, .10, -.05)), tuple(r + A(0, .20 + .06 * (i % 2), -.18))], [.04, .045, 0], .5, 7, (1, 0, 0), 'crystal', 'chest' if i < 3 else 'hips', 'spine'), 0, hard=1)
    # head: a wedge between the claws, a row of eyes, small sickle jaws
    add(blade([(0, .60, .50), (0, .66, .72), (0, .58, .98)], [.16, .15, 0], .42, 10, (0, 1, .2), 'plate', 'head', 'brow'), 0); [add(ball((x, y, z), r, 9, 6, 'eye', 'head', 'eye'), 1) for x, y, z, r in [(.050, .665, .74, .022), (.095, .640, .70, .017), (.030, .650, .82, .014)]]; add(blade([(.05, .52, .74), (.09, .48, .88), (.035, .45, 1.0)], [.03, .034, 0], .6, 8, (0, 1, 0), 'horn', 'jaw', 'fang'), 1)
    for i, (h, k, f, p) in enumerate(LG): leg(add, i, h, k, f, .070 - .004 * abs(i - 1.5))
    # claws: arm, forearm, and two blades that close on each other
    P0, P1, P2 = A(.20, .54, .62), A(.58, .72, .86), A(.62, .56, 1.24); add(seg_([P0, (P0 + P1) / 2 + A(0, .06, 0), P1], [.06, .085, .065], 'arL', 'arma'), 1); add(seg_([P1, (P1 + P2) / 2 + A(.05, .04, 0), P2], [.065, .095, .07], 'foL', 'armb'), 1); add(blade([tuple(P1 + A(.02, .04, 0)), tuple(P1 + A(.12, .16, -.02)), tuple(P1 + A(.20, .36, -.14))], [.05, .05, 0], .5, 7, (0, 0, 1), 'crystal', 'arL', 'spine'), 1, hard=1)
    add(seg_([P2 + A(0, 0, -.05), P2 + A(.03, .02, .16), P2 + A(.06, .02, .34)], [.07, .155, .10], 'pnL', 'palm', th=.62), 1); add(blade([tuple(P2 + A(.10, .02, .26)), tuple(P2 + A(.17, .02, .52)), tuple(P2 + A(.10, .02, .82)), tuple(P2 + A(-.03, .0, 1.0))], [.075, .085, .055, 0], .42, 12, (0, 1, 0), 'plate', 'pnL', 'nipa'), 1); add(blade([tuple(P2 + A(.00, .02, .26)), tuple(P2 + A(-.05, .02, .50)), tuple(P2 + A(-.05, .02, .74)), tuple(P2 + A(-.01, .0, .92))], [.055, .060, .040, 0], .42, 11, (0, 1, 0), 'plate', 'tbL', 'nipb'), 1); [add(blade([tuple(P2 + A(.09 - .02 * j, .02, .40 + .13 * j)), tuple(P2 + A(.05 - .02 * j, .02, .45 + .13 * j))], [.022, 0], .6, 4, (0, 1, 0), 'crystal', 'pnL', 'spine'), 1, hard=1) for j in range(4)]
    # tail
    for i in range(5):
        a, b = A(*TL[i]), A(*TL[i + 1]); d = norm(b - a); up_ = norm(A(0, 1, 0) - d * d[1]) if i < 4 else A(0, 1, 0); up_ = norm(np.cross((1, 0, 0), d)); w = .150 - .018 * i; bn = f'tl{i}'; add(seg_([a - d * .02, a + (b - a) * .45, b + d * .03], [w * .74, w, w * .66], bn, f'tseg', n=9, th=.9, up=tuple(up_)), 0); add(blade([tuple(a + (b - a) * .30 + up_ * w * .7), tuple(a + (b - a) * .55 + up_ * w * 1.5), tuple(b + up_ * w * 2.2)], [w * .32, w * .36, 0], .5, 7, (1, 0, 0), 'crystal', bn, 'spine'), 0, hard=1); add(blade([tuple(a + (b - a) * .35 + A(w * .7, 0, 0)), tuple(a + (b - a) * .6 + A(w * 1.35, 0, 0)), tuple(b + A(w * 1.5, 0, 0) + d * w * .4)], [w * .28, w * .3, 0], .5, 7, tuple(up_), 'horn', bn, 'tside'), 1)
    e = A(*TL[-1]); add(seg_([e + A(0, 0, -.04), e + A(0, .02, .12), e + A(0, -.02, .28)], [.08, .135, .07], 'tl5', 'bulb', th=1., mat='core', hard=0), 0); add(blade([tuple(e + A(0, -.01, .24)), tuple(e + A(0, -.02, .46)), tuple(e + A(0, -.20, .66)), tuple(e + A(0, -.46, .72))], [.06, .055, .036, 0], .6, 13, (1, 0, 0), 'crystal', 'tl5', 'sting'), 0, hard=1); [add(blade([tuple(e + A(.05, 0, .04)), tuple(e + A(.18, .04, .16)), tuple(e + A(.14, -.02, .36))], [.03, .04, 0], .4, 8, (0, 1, 0), 'plate', 'tl5', 'guard'), 1)]
    return L
B = bugbones(LG, [('hips', None, (0, .60, -.28)), ('chest', 'hips', (0, .60, .05)), ('head', 'chest', (0, .58, .50)), ('jaw', 'head', (0, .50, .72))], [(n + s, p + s if p != 'chest' else p, tuple(A(*v) * A(q, 1, 1))) for s, q in (('L', 1), ('R', -1)) for n, p, v in [('ar', 'chest', (.20, .54, .62)), ('fo', 'ar', (.58, .72, .86)), ('pn', 'fo', (.62, .56, 1.24)), ('tb', 'pn', (.62, .58, 1.50))]] + [(f'tl{i}', f'tl{i - 1}' if i else 'hips', p) for i, p in enumerate(TL)])
def start(n, V): k = ss(-.25, .10, V[:, 2]); return dict(hips=1 - k, chest=k)
CR = [(0, '#0c2430'), (.3, '#1c5a68'), (.55, '#3aa0a8'), (.8, '#96e4e0'), (1, '#f4ffff')]
P = Pal(CR=CR, HD=[(0, '#081018'), (1, '#1c3a44')], HN=[(0, '#4a2a10'), (.4, '#a8702c'), (.75, '#ecc070'), (1, '#fff4d0')], XT=[(0, '#1ab0c8'), (.45, '#7df5ff'), (1, '#ffffff')], EY=[(0, '#ffffff'), (.5, '#ffe0a0'), (1, '#ff8a20')], EM='#7df5ff', gem='#d0ffff', glow=.6)
hide = lambda k, i, sd: scales(i, i.p, lambda Q_: np.full(len(Q_), .035), lambda Q_, N: np.tile(A(0, 0, -1), (len(Q_), 1)), P.HD, edge='#4ac0c8')
if __name__ == '__main__':
    c = clay(); L = parts(c); S = [(c, 'body', 1600, None)]
    if '-l' in sys.argv: look_(S, L, 'sc', [(.55, .25), (1.4, .08), (0, .1), (2.6, .35)], (0, .85, -.05), 6.8); sys.exit()
    build('scorp', B, S, L, start, paintall(P, hide), dens=dict(body=.6, plate=1.1, nipa=1.3, tseg=1.1), size=2048, eyes=[(s * .050, .665, .75) for s in (1, -1)], tint=(.22, .30, .42), lod='.85,.35,.10', meta=feet(LG))
