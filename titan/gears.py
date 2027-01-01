"""who wears what"""
from gear import *
WEAR = {}
def wears(*n):
    def d(f): [WEAR.__setitem__(k, f) for k in n]; return f
    return d
@wears('shihab')
def shihab(K):  # the meteor's heir: indigo steel, silver edges, a violet spark; the left side trails like a comet
    J = K.J; K.metal = SILVER; K.P = Pal(CR=[(0, '#090a1a'), (.3, '#181a3c'), (.55, '#2e2c70'), (.8, '#6a58d0'), (1, '#d8ccff')], XT=[(0, '#5a2ae0'), (.5, '#b48cff'), (1, '#ffffff')], EM='#a878ff', gem='#e4d4ff', glow=.9, xe=.5); K.P.CL = [(0, '#0a0a1c'), (.45, '#201c50'), (.8, '#5a3ad0'), (1, '#c8a8ff')]; K.P.ce = .7
    ar, fo, sn, tr = K.arm(), K.fore(), K.shin(), K.trunk(); aL = J['arL']
    for i in range(3): K.tl(ar, .02 + .16 * i, .46 + .17 * i, -.10, 1.05 - .08 * i, (.010 - .002 * i, .030), 'arL' if i else 'clL', f'sh{i}', 0, gems=int(i == 0), keel=.014)
    K.wingpad([(.055, .150, .10, .30, .034), (.040, .105, .16, .36, .036), (.020, .050, .22, .40, .034), (.000, -.010, .24, .36, .030)], 0); K.gem(aL + A(.045, .075, .060), .014, 'clL', 0); K.star(aL + A(.045, .075, .058), .034, 'clL', 0, up=(.5, .5, .8))
    for i in range(2): r = A(-1, 1, 1) * (aL + A(.0, .055 - .035 * i, .0)); K.bl([r, r + A(-.060, .030, .02), r + A(-.115, .020 - .02 * i, .0), r + A(-.170, .055 - .05 * i, -.06)], [.022, .036, .028, 0], 'clR', 'pad', 0, .2, (-.25, 1, .1))
    for i, (u, l) in enumerate([(.10, .15), (.34, .13), (.58, .11)]): d, t = fo.dir(u, -.3); o = fo.at(u, -.3, .004); K.bl([o, o + d * l * .30 - t * l * .25, o + d * l * .46 - t * l], [.014, .022, 0], 'foL', 'fin', 1, .25, tuple(np.cross(d, t)), n=8)
    K.tl(fo, .02, .98, -.3, 1.0, (.006, .022), 'foL', 'brace', 1, gems=1, keel=.010); K.tl(fo, .10, .80, 2.6, .9, (.005, .014), 'foL', 'braceb', 1)
    K.tl(sn, .10, .96, 0, 1.0, (.008, .020), 'shL', 'greave', 1, gems=1, keel=.014); o = sn.at(.06, 0., .012); K.bl([o + A(0, -.05, 0), o + A(0, .03, .018), o + A(0, .125, .020)], [.020, .032, 0], 'shL', 'knee', 1, .4, (1, 0, 0), n=8); K.star(o + A(0, .01, .030), .022, 'shL', 1)
    for i in range(3): o = sn.at(.80, 1.35 + .22 * i, .002); K.bl([o, o + A(.030, .030 - .012 * i, -.05), o + A(.036, .085 - .035 * i, -.135)], [.010, .018, 0], 'shL', 'spur', 1, .3, (1, 0, 0), n=8)
    # a belt of silver with blades at the hips, a shard on a chain, and the comet's tail behind
    w = lambda u, a, o=.006: tr.at(u, a, o); [K.bl([w(.16, a), w(.16, a) + A(np.sin(a) * .030, -.11, np.cos(a) * .020), w(.16, a) + A(np.sin(a) * .055, -.23, np.cos(a) * .030), w(.16, a) + A(np.sin(a) * .075, -l, np.cos(a) * .02)], [.020, .034, .028, 0], 'hips', 'tasset', 1, .2, (np.sin(a), 0, np.cos(a)), n=12) for a, l in [(1.05, .40), (1.45, .46), (1.85, .40)]]
    K.star(w(.17, 0., .022), .050, 'hips'); K.gem(w(.17, 0., .030), .015, 'hips', 0, (1, 1, .6)); K.chain([w(.17, .25, .016), w(.10, .62, .030), w(.16, 1.0, .018)], .0035, 'hips'); K.chain([w(.17, .25, .016), w(.05, .66, .034), w(.16, 1.1, .018)], .0028, 'hips')
    for x, l, a in [(0, 1.02, 0), (.075, .90, .10), (.145, .74, .22)]: o = A(x, J['hips'][1] + .03, tr.at(.20, np.pi, .03)[2] + .02 * (x > .1)); K.ribbon(o, (a, -1, -.34), l, .058, 'hips', int(x > 0), side=(1, 0, 0), sw=.018, prof=(.50, .72, .88, 1, .96, .62, 0))
    K.star(w(.80, 0., .020), .046, 'chest', long=1.7); K.gem(w(.80, 0., .026), .014, 'chest', 0, (1, 1.3, .6)); [K.bl([w(.90, a, .006), w(.97, a, .030), w(1., a, .030) + A(np.sin(a) * .05, .085, np.cos(a) * .010)], [.012, .024, 0], 'chest', 'collar', 1, .2, (np.sin(a), .1, np.cos(a)), n=8) for a in (.55, .95, 1.4)]
    h = J['head']; o = h + A(.088, .065, -.02); K.bl([o + A(0, -.02, .02), o + A(.012, .02, -.03), o + A(.030, .055, -.12)], [.006, .014, 0], 'head', 'pin', 0, .3, (1, 0, 0), 'gold', 8); K.gem(o + A(.006, 0, 0), .009, 'head', 0)
CL_ = lambda *c: [(0, c[0]), (.45, c[1]), (.8, c[2]), (1, c[3])]
def common(K, br=1, gr=1, mat='plate', gems=1):
    """what nearly everyone has: guards for the forearm and the shin, with a point at the knee"""
    fo, sn = K.fore(), K.shin()
    if br: K.tl(fo, .02, .98, -.3, 1.0, (.006, .020), 'foL', 'brace', 1, gems=gems, keel=.010, mat=mat); K.tl(fo, .10, .80, 2.6, .9, (.005, .014), 'foL', 'braceb', 1, mat=mat)
    if gr: K.tl(sn, .10, .96, 0, 1.0, (.008, .020), 'shL', 'greave', 1, gems=gems, keel=.014, mat=mat); o = sn.at(.06, 0., .012); K.bl([o + A(0, -.05, 0), o + A(0, .03, .018), o + A(0, .12, .018)], [.020, .032, 0], 'shL', 'knee', 1, .4, (1, 0, 0), n=8)
    return fo, sn
def belt(K, tr, tass, u=.17, star=.045, chains=1, mat='plate', w=(.020, .034, .028)):
    f = lambda u, a, o=.006: tr.at(u, a, o)
    for a, l in tass: o = f(u - .01, a); d = A(np.sin(a), 0, np.cos(a)); K.bl([o, o + d * .022 + A(0, -l * .28, 0), o + d * .050 + A(0, -l * .60, 0), o + d * .062 + A(0, -l, 0)], [*w, 0], 'hips', 'tasset', 1, .2, tuple(d), mat, n=12)
    if star: K.star(f(u, 0., .022), star, 'hips'); K.gem(f(u, 0., .030), star * .30, 'hips', 0, (1, 1, .6))
    if chains: K.chain([f(u, .25, .016), f(u - .07, .62, .030), f(u - .01, 1.0, .018)], .0035, 'hips'); K.chain([f(u, .25, .016), f(u - .12, .66, .034), f(u - .01, 1.1, .018)], .0028, 'hips')
    return f
def plumes(K, root, dirs, bn, both=1, w=.030, bow=0., key='plume', up=(0, .4, 1), flex=.05):
    for i, (d, l) in enumerate(dirs): K.add(quill(tuple(root), d, l, w, up, .05, bn, 'feather', 8, (.45, .85, 1, .95, .8, .5, 0), bow=bow), both, flex=flex * (1 + i * .1), key=key)
@wears('saqr')
def saqr(K):  # the falcon captain: gold feathers on both shoulders, a winged clasp, spurs like talons
    J = K.J; K.metal = GOLDEN; K.P = Pal(CR=[(0, '#2a060a'), (.3, '#6a1018'), (.55, '#b02028'), (.8, '#f06a4a'), (1, '#ffe0c0')], FE=[(0, '#6a3a0c'), (.35, '#b8741c'), (.65, '#f0b440'), (.88, '#ffe49a'), (1, '#ffffff')], EM='#ff6a3c', gem='#ffd0a0', fe=.05); K.P.CL = CL_('#2a060a', '#7a1420', '#c83a30', '#ffc080')
    fo, sn = common(K); ar, tr = K.arm(), K.trunk(); aL = J['arL']
    for r, (n, l, y, w) in enumerate([(7, .30, .045, .034), (6, .22, .062, .030), (5, .15, .074, .026)]): plumes(K, aL + A(-.005, y, -.01), [((np.cos(a), -np.sin(a) * .55 - .02, .55 * np.cos(a * 1.3) * (1 if i % 2 else .8) - .55 * i / n), l * (1 - .05 * i)) for i in range(n) for a in [-.25 + 1.15 * i / (n - 1)]], 'clL', 1, w, .10, f'plume{r}')
    K.tl(ar, .0, .30, -.1, .9, (.014, .036), 'clL', 'cap', 1, gems=1, keel=.012)
    f = belt(K, tr, [(1.1, .30), (1.6, .36)]); c = f(.80, 0., .020); K.star(c, .034, 'chest', n=8); K.gem(c + A(0, 0, .006), .012, 'chest', 0); [K.bl([c + A(.01, .0, 0), c + A(.06, .030 - .012 * i, .0), c + A(.13 - .012 * i, .060 - .035 * i, -.03)], [.010, .016, 0], 'chest', 'wing', 1, .25, (0, .2, 1), 'gold', 9) for i in range(4)]
    for i in range(4): o = sn.at(.84 - .05 * i, 1.35, .002); K.bl([o, o + A(.035, .03 - .01 * i, -.05), o + A(.040, .10 - .035 * i, -.15 + .015 * i)], [.010, .019, 0], 'shL', 'spur', 1, .25, (1, 0, 0), 'gold', n=8)
    for i, (u, l) in enumerate([(.10, .13), (.32, .12), (.54, .10)]): d, t = fo.dir(u, -.3); o = fo.at(u, -.3, .004); K.bl([o, o + d * l * .25 - t * l * .25, o + d * l * .36 - t * l], [.012, .020, 0], 'foL', 'fin', 1, .25, tuple(np.cross(d, t)), 'gold', n=8)
@wears('nowara')
def nowara(K):  # the flower dancer: petals at the shoulder and the hip, a great blossom in her hair
    J = K.J; K.metal = GOLDEN; K.P = Pal(CR=[(0, '#7a1c3c'), (.3, '#d84a70'), (.55, '#ff8a9a'), (.8, '#ffc8c0'), (1, '#fff6ee')], HN=[(0, '#0e3a34'), (.4, '#1f8a70'), (.75, '#8ae0b0'), (1, '#f4ffe8')], EM='#ff8ac0', gem='#ffe0f0'); K.P.CL = CL_('#0e4a50', '#1f8a8a', '#ffb060', '#fff0c0')
    fo, sn, tr, ar = K.fore(), K.shin(), K.trunk(), K.arm(); aL, h = J['arL'], J['head']
    def bloom(c, n_, r, bn, both, up, layers=3, cup=.5):
        n_ = norm(A(*n_)); e1 = norm(np.cross(n_, up)); e2 = np.cross(n_, e1); c = A(*c)
        for q in range(layers):
            m = 6 - (q == layers - 1); rr = r * (1 - .28 * q)
            for i in range(m): a = (i + .5 * q) / m * 6.2832; d = e1 * np.cos(a) + e2 * np.sin(a); cu = cup * (.25 + .4 * q); K.bl([c + d * rr * .08 + n_ * .002 * q, c + d * rr * .50 + n_ * rr * cu * .55, c + d * rr * .86 + n_ * rr * cu * .85, c + d * rr * 1.02 + n_ * rr * cu * .75], [rr * .14, rr * .40, rr * .30, 0], bn, f'petal{q}', both, .10, tuple(n_ - d * cu * .5), n=8, leaf=1)
        K.gem(c + n_ * r * .18, r * .16, bn, both, (1, 1, 1))
        for i in range(6): a = i / 6 * 6.2832; d = e1 * np.cos(a) + e2 * np.sin(a); K.chain([c + n_ * r * .12 + d * r * .1, c + n_ * r * .42 + d * r * .26], r * .018, bn, both, 5, 'stamen')
        for s in (-1, 1): d = norm(e1 * s + e2 * -.4); K.bl([c - n_ * r * .05, c + d * r * .9 - n_ * r * .02, c + d * r * 1.5], [r * .1, r * .28, 0], bn, 'leaf', both, .15, tuple(n_), 'horn', 8)
    bloom(h + A(-.105, .145, .020), (-.9, .45, .35), .072, 'head', 0, (0, 1, 0)); bloom(aL + A(.020, .060, .015), (.6, .8, .25), .060, 'clL', 1, (0, 0, 1)); bloom(tr.at(.17, .9, .016), (.75, .1, .7), .050, 'hips', 0, (0, 1, 0))
    for i in range(3): K.tl(ar, .02 + .13 * i, .32 + .14 * i, -.1, 1.0 - .1 * i, (.008, .026), 'arL' if i else 'clL', f'pet{i}', 1, keel=.010, leaf=1)
    K.tl(fo, .05, .95, -.3, .95, (.005, .016), 'foL', 'brace', 1, gems=1); [K.add(place(ring(.046, .0035, 40, 6, 1, 'gold', 'foL', 'bang'), np.stack([np.cross(norm(fo.T[40]), (0, 1, 0)), (0, 1, 0), norm(fo.T[40])], 1), tuple(fo.P[50 + 3 * i])), 1, rep=3) for i in range(3)]
    for i in range(7): a = .35 + .42 * i; o = tr.at(.15, a, .010); d = A(np.sin(a), 0, np.cos(a)); K.bl([o, o + d * .040 + A(0, -.06, 0), o + d * .075 + A(0, -.15, 0), o + d * .070 + A(0, -.24 - .03 * (i % 2), 0)], [.022, .040, .032, 0], 'hips', 'skirt', 1, .12, tuple(d), n=10, leaf=1, key='skirt%d' % (i % 3))
    K.tl(sn, .06, .60, 0, .9, (.006, .014), 'shL', 'greave', 1, gems=1); [K.bl([sn.at(.86, a, .003), sn.at(.80, a, .020), sn.at(.66, a, .032)], [.010, .018, 0], 'shL', 'ankle', 1, .15, (np.sin(a), 0, np.cos(a)), 'horn', n=7) for a in (.3, 1.1, 1.9, 2.7)]
    for x, l, a in [(.04, .95, .22), (.06, .74, .5)]: K.ribbon(A(x, J['hips'][1] + .05, tr.at(.22, np.pi, .02)[2]), (a, -.9, -.5), l, .040, 'hips', 1, side=(1, 0, 0), sw=.035)
@wears('sakhr')
def sakhr(K):  # the man of stone: short heavy plates with amber growing out of them
    J = K.J; K.metal = BRONZE; K.P = Pal(CR=[(0, '#1a120e'), (.3, '#4a3424'), (.55, '#806044'), (.8, '#c8a478'), (1, '#fff0d0')], XT=[(0, '#d86a10'), (.5, '#ffc050'), (1, '#ffffff')], EM='#ffb43c', gem='#ffe4a0', glow=.8, ST=[(0, '#2a2622'), (.5, '#7a6c5c'), (1, '#d8c8a8')]); K.P.CL = CL_('#1c100a', '#5a2c18', '#a8602c', '#ffd890')
    fo, sn = common(K); tr, th = K.trunk(), K.thigh(); cr = lambda o, d, l, w, bn, both=1: K.bl([A(*o), A(*o) + norm(A(*d)) * l * .5, A(*o) + norm(A(*d)) * l], [w * .8, w, 0], bn, 'crys', both, .75, (1, 0, .2), 'crystal', 6, hard=1)
    for S_, bn, us in [(fo, 'foL', (.12, .30, .50)), (sn, 'shL', (.16, .30))]:
        for i, u in enumerate(us): d, t = S_.dir(u, -.3 if bn == 'foL' else 1.2); o = S_.at(u, -.3 if bn == 'foL' else 1.2, .006); cr(o, d - t * .5, .085 - .015 * i, .016, bn); cr(o + t * .02, d - t * .1, .050, .011, bn)
    for i in range(3): K.tl(tr, .96 - .20 * i, .66 - .20 * i, 0, .80 - .12 * i, (.014, .030), 'chest' if i < 2 else 'spine', f'bp{i}', 0, gems=int(i == 0), keel=.018)
    f = belt(K, tr, [(.95, .30), (1.35, .34), (1.75, .30)], star=.055); K.tl(th, .05, .80, 0., 1.0, (.012, .028), 'thL', 'cuisse', 1, keel=.014); [cr(J['arL'] + A(.03 + .03 * i, .09 - .01 * i, -.03 + .02 * i), (.5 + .2 * i, 1, -.2), .16 - .03 * i, .024, 'clL') for i in range(3)]
@wears('kusuf')
def kusuf(K):  # the eclipse: a black sun with a thin gold edge behind her, crescents on the shoulders
    J = K.J; K.metal = GOLDEN; K.P = Pal(CR=[(0, '#0c0618'), (.3, '#261048'), (.55, '#50208a'), (.8, '#a860e0'), (1, '#f4d8ff')], XT=[(0, '#8a2ae0'), (.5, '#dc9aff'), (1, '#ffffff')], EM='#c45bff', gem='#f4dcff', glow=.9); K.P.CL = CL_('#0c0618', '#34145e', '#9040c8', '#ffd890'); K.P.ce = .3
    fo, sn = common(K); tr = K.trunk(); aL, h = J['arL'], J['head']; O = J['chest'] + A(0, .24, -.24); K.rays(O, .36, 32, (.20, .05, .08, .05), 'chest', .013, rings=2, r=.006)
    for s_, l, w in [(1, .30, .040), (.72, .24, .030)]:
        a = np.linspace(-2.3, 1.1, 9); P_ = [aL + A(.03, .05, 0) + A(np.cos(t) * .11 * s_ + .06, np.sin(t) * .11 * s_ + .06, -.01) for t in a]; K.add(sweep([tuple(p) for p in P_], [0, w * .25, w * .42, w * .5, w * .52, w * .48, w * .36, w * .2, 0], lens(8, .35), n=24, up=(0, 0, 1), mat='gold' if s_ == 1 else 'plate', bone='clL', name='crescent'), 1, hard=1)
    K.gem(aL + A(.09, .11, 0), .018, 'clL', 1, (1, 1, .8)); f = belt(K, tr, [(1.0, .44), (1.4, .52), (1.8, .44)], star=.050); K.star(f(.84, 0, .02), .042, 'chest', n=12); K.gem(f(.84, 0, .026), .014, 'chest', 0)
    for a in (.5, .9): K.chain([f(.95, a, .012), f(.72, a * 1.1, .030), f(.60, a * 1.9, .018)], .0028, 'chest')
@wears('ramad')
def ramad(K):  # ash and frost: ice grown like feathers, silver thread, pale ribbons
    J = K.J; K.metal = SILVER; K.P = Pal(CR=[(0, '#1c3a6a'), (.3, '#4a84c0'), (.55, '#8cc4ec'), (.8, '#d4f0ff'), (1, '#ffffff')], XT=[(0, '#4aa8e8'), (.45, '#a8e4ff'), (1, '#ffffff')], EM='#8fe4ff', gem='#e8fbff', glow=.6, xe=.30); K.P.CL = CL_('#2a5a9c', '#8cc0ea', '#dcf2ff', '#ffffff')
    fo, sn = common(K); tr = K.trunk(); aL, h = J['arL'], J['head']
    K.wingpad([(.050, .17, .08, .26, .030), (.036, .12, .14, .33, .032), (.018, .06, .20, .36, .030), (.0, -.01, .22, .30, .026)], 1); [K.bl([aL + A(.02 * i, .05, -.01), aL + A(.035 + .03 * i, .11, -.02), aL + A(.045 + .045 * i, .22 - .035 * i, -.04)], [.010, .016, 0], 'clL', 'ice', 1, .7, (1, 0, 0), 'crystal', 7, hard=1) for i in range(4)]
    f = belt(K, tr, [(.9, .30), (1.3, .38), (1.7, .42), (2.1, .38)], star=.046, mat='crystal', w=(.014, .026, .020)); K.star(f(.86, 0, .02), .044, 'chest', n=12, mat='crystal'); K.gem(f(.86, 0, .026), .013, 'chest', 0)
    for i in range(5): a = -.9 + .45 * i; K.bl([h + A(np.sin(a) * .115, .20 + .02 * np.cos(a), -.05), h + A(np.sin(a) * .14, .26 + .02 * np.cos(a), -.075), h + A(np.sin(a) * .18, .27 + .11 * np.cos(a), -.11)], [.008, .014, 0], 'head', 'tiara', 0, .6, (0, 0, 1), 'crystal', 7, hard=1)
    for x, l, a in [(0, 1.05, 0), (.075, .92, .10), (.14, .74, .22)]: K.ribbon(A(x, J['hips'][1] + .03, f(.20, np.pi, .03)[2]), (a, -1, -.34), l, .054, 'hips', int(x > 0), side=(1, 0, 0), sw=.02, prof=(.50, .72, .88, 1, .96, .62, 0))
    for i, (u, l) in enumerate([(.14, .12), (.34, .11), (.54, .09)]): d, t = fo.dir(u, -.3); o = fo.at(u, -.3, .004); K.bl([o, o + d * l * .4 - t * l * .25, o + d * l * .62 - t * l * .9], [.010, .016, 0], 'foL', 'fin', 1, .6, tuple(np.cross(d, t)), 'crystal', n=7, hard=1)
@wears('dab3')
def dab3(K):  # the hunter: jaws for a shoulder, claws on the arms, a tail of his own
    J = K.J; K.metal = BRONZE; K.P = Pal(CR=[(0, '#200c08'), (.3, '#5a2014'), (.55, '#a04428'), (.8, '#e89a5a'), (1, '#ffe8c0')], BN=('#5a4434', '#c0a47c', '#f4e4c0', '#fffaf0'), HN=[(0, '#4a3424'), (.35, '#b89468'), (.7, '#f0dcb0'), (1, '#fffaf0')], FL=[(0, '#241008'), (.4, '#8a5028'), (.75, '#e0a860'), (1, '#fff0d0')], EM='#ff9a3c', gem='#ffd890'); K.P.CL = CL_('#200c08', '#7a2a18', '#d06a34', '#ffe0a0')
    fo, sn = common(K, mat='bone', gems=0); tr, ar = K.trunk(), K.arm(); aL = J['arL']
    for i in range(3): K.tl(ar, .0 + .16 * i, .40 + .15 * i, -.1, 1.05 - .1 * i, (.014, .034), 'arL' if i else 'clL', f'jaw{i}', 0, mat='bone', keel=.016)
    for i in range(6): a = -1.2 + .48 * i; o = ar.at(.30, a, .020); d, t = ar.dir(.30, a); K.bl([o, o + d * .03 + t * .03, o + d * .030 + t * .085], [.009, .010, 0], 'clL', 'fang', 0, .7, tuple(np.cross(d, t)), 'horn', 7)
    for i in range(4): o = aL + A(.01 + .035 * i, .07 - .008 * i, -.02); K.bl([o, o + A(.03, .07, -.03), o + A(.03, .15 - .02 * i, -.10)], [.014, .016, 0], 'clL', 'horn', 0, .7, (1, 0, 0), 'horn', 8)
    for i, a in enumerate((-.9, -.3, .3)): d, t = fo.dir(.9, a); o = fo.at(.80, a, .006); K.bl([o, o + d * .020 + t * .07, o + d * .030 + t * .16, o - d * .004 + t * .24], [.010, .013, .010, 0], 'haL', 'claw9', 1, .5, tuple(np.cross(d, t)), 'horn', 11)
    f = belt(K, tr, [(1.3, .30), (1.75, .36)], star=0, mat='bone'); [K.bl([f(.15, a, .012), f(.15, a, .018) + A(0, -.035, 0), f(.15, a, .012) + A(0, -.075, 0)], [.008, .010, 0], 'hips', 'tooth', 1, .7, (1, 0, 0), 'horn', 6) for a in (.15, .35, .55, .75)]
    r = A(0, J['hips'][1] + .01, f(.16, np.pi, .0)[2]); pt = [r, r + A(.02, .02, -.16), r + A(-.02, -.10, -.32), r + A(.02, -.20, -.48), r + A(.0, -.20, -.64)]; Q_ = crom(A(*pt), 22)
    for i in range(20): u = norm(Q_[i + 1] - Q_[i]); [K.add(tongue(tuple(Q_[i]), tuple(norm(u + A(np.sin(i * 2.4 + q * 2.1), np.cos(i * 2.4 + q * 2.1), 0) * .42)), .17 - .002 * i, .026, (0, .02, 0), None, .1, 6, .32, 1, 'fur', 'hips', 'tail', K.rng), 0) for q in range(3)]
@wears('rasool')
def rasool(K):  # the messenger: plates like folded letters, a thin ring of light, wings at the heel
    J = K.J; K.metal = SILVER; K.P = Pal(CR=[(0, '#3a2a5c'), (.3, '#7a64a8'), (.55, '#b8a4dc'), (.8, '#ecdffa'), (1, '#ffffff')], XT=[(0, '#e03a8a'), (.5, '#ffa8d4'), (1, '#ffffff')], FE=[(0, '#8a78b8'), (.5, '#dccff0'), (1, '#ffffff')], EM='#ff7ab8', gem='#ffe4f2'); K.P.CL = CL_('#4a3870', '#a890d0', '#eadcf8', '#ffffff')
    fo, sn = common(K); tr, ar = K.trunk(), K.arm(); aL, h = J['arL'], J['head']
    for i in range(3): K.tl(ar, .0 + .13 * i, .34 + .13 * i, -.1, 1.05 - .1 * i, (.018, .036), 'arL' if i else 'clL', f'fold{i}', 1, gems=int(i == 0), keel=.014)
    plumes(K, aL + A(.0, .065, -.03), [((1, .55 - .22 * i, -.9), .30 - .035 * i) for i in range(4)], 'clL', 1, .026, .06); O = h + A(0, .30, -.03); K.add(place(ring(.150, .0045, 64, 6, 1, 'gold', 'head', 'halo'), rotm((1, 0, 0), 1.35), O), 0, rep=10); [K.bl([O + d * .150, O + d * .170 + A(0, .01, 0), O + d * (.215 if i % 3 else .25) + A(0, .03, 0)], [.004, .010, 0], 'head', 'ray', 0, .4, (0, 1, 0), 'crystal' if i % 3 == 0 else 'gold', 6) for i in range(12) for d in [A(np.sin(i / 12 * 6.283), 0, np.cos(i / 12 * 6.283))]]
    f = belt(K, tr, [(1.0, .36), (1.45, .44), (1.9, .36)], star=.046); K.star(f(.88, 0, .02), .050, 'chest', n=8); K.gem(f(.88, 0, .028), .015, 'chest', 0)
    o = sn.at(.86, 1.45, .004); plumes(K, o, [((.45, .75 - .30 * i, -1), .17 - .018 * i) for i in range(4)], 'shL', 1, .018, 0, 'heel', (1, 0, 0))
@wears('zohan')
def zohan(K):  # the swordsman: black iron, red under it, one shoulder like a closing maw
    J = K.J; K.metal = BLACKG; K.P = Pal(CR=[(0, '#08060a'), (.3, '#1c1014'), (.55, '#4a1418'), (.8, '#b02a24'), (1, '#ffb890')], XT=[(0, '#c01020'), (.5, '#ff6a4a'), (1, '#fff0d8')], HN=[(0, '#060408'), (.45, '#2a1014'), (.8, '#a02820'), (1, '#ffb080')], EM='#ff2a34', gem='#ffb0a0', glow=.8); K.P.CL = CL_('#0a0608', '#2c0c10', '#7a1418', '#ff6a40'); K.P.ce = .25
    fo, sn = common(K); tr, ar = K.trunk(), K.arm(); aL = J['arL']
    for i in range(3): K.tl(ar, .0 + .15 * i, .42 + .15 * i, -.1, 1.05 - .1 * i, (.016, .038), 'arL' if i else 'clL', f'maw{i}', 0, gems=int(i == 0), keel=.018)
    for i in range(5): o = aL + A(-.02 + .032 * i, .085 - .012 * i, .010); K.bl([o, o + A(.02, .06, -.02), o + A(.05 + .01 * i, .15 - .018 * i, -.07), o + A(.045, .24 - .035 * i, -.15)], [.014, .022, .016, 0], 'clL', 'spike', 0, .5, (.2, .2, 1), 'horn', 10)
    K.tl(ar, .0, .34, -.1, .95, (.012, .030), 'clL', 'capr', 1, keel=.012); f = belt(K, tr, [(.95, .40), (1.35, .50), (1.8, .44)], star=.046); K.chain([f(.16, .2, .016), f(.02, .8, .05), f(.14, 1.5, .02)], .0045, 'hips')
    for i, (u, l) in enumerate([(.08, .14), (.28, .13), (.48, .12), (.68, .10)]): d, t = fo.dir(u, -.3); o = fo.at(u, -.3, .004); K.bl([o, o + d * l * .30 - t * l * .25, o + d * l * .46 - t * l], [.012, .018, 0], 'foL', 'fin', 1, .4, tuple(np.cross(d, t)), 'horn', n=8)
def lord(K, tass=((.95, .46), (1.35, .56), (1.8, .60), (2.25, .56)), star=.060, **k):
    fo, sn = common(K); tr = K.trunk(); f = belt(K, tr, tass, star=star, w=(.026, .044, .036), **k); return fo, sn, tr, f
@wears('king')
def king(K):
    J = K.J; K.metal = GOLDEN; K.P = Pal(CR=[(0, '#060c24'), (.3, '#10286a'), (.55, '#2458c0'), (.8, '#74b4ff'), (1, '#e8f6ff')], XT=[(0, '#1a6ae8'), (.5, '#80c8ff'), (1, '#ffffff')], HN=[(0, '#060a18'), (.45, '#1c3a80'), (.8, '#6ab0ff'), (1, '#ffffff')], EM='#3f9cff', gem='#d0ecff', glow=.9); K.P.CL = CL_('#060c24', '#16347c', '#3a80e0', '#c8ecff'); K.P.ce = .5
    fo, sn, tr, f = lord(K); aL = J['arL']; ar = K.arm(); K.star(f(.80, 0, .03), .070, 'chest', n=12); K.gem(f(.80, 0, .04), .022, 'chest', 0)
    for i in range(3): K.tl(ar, .12 + .18 * i, .56 + .16 * i, -.1, 1.1 - .1 * i, (.030 - .006 * i, .050), 'arL', f'lame{i}', 1, keel=.016)
    for i, (u, l) in enumerate([(.06, .18), (.26, .17), (.46, .15), (.66, .12)]): d, t = fo.dir(u, -.3); o = fo.at(u, -.3, .006); K.bl([o, o + d * l * .32 - t * l * .25, o + d * l * .46 - t * l], [.014, .024, 0], 'foL', 'fin', 1, .25, tuple(np.cross(d, t)), n=8)
    for i, a in enumerate((-.7, -.15, .4)): d, t = fo.dir(.9, a); o = fo.at(.86, a, .008); K.bl([o, o + d * .020 + t * .08, o + d * .024 + t * .18, o - d * .010 + t * .27], [.011, .015, .011, 0], 'haL', 'claw9', 1, .5, tuple(np.cross(d, t)), 'crystal', 11)
    O = J['chest'] + A(0, .22, -.30); [K.bl([O + A(.05, -.05 * i, 0), O + A(.26, .26 - .16 * i, -.05), O + A(.50 - .03 * i, .52 - .27 * i, -.13), O + A(.60 - .05 * i, .86 - .40 * i, -.20)], [.030, .056, .044, 0], 'chest', f'back{i}', 1, .18, (0, .15, 1), 'plate', 18) for i in range(4)]
@wears('emperor')
def emperor(K):
    J = K.J; K.metal = GOLDEN; K.P = Pal(CR=[(0, '#1a0608'), (.3, '#4a0e12'), (.55, '#8a1c1c'), (.8, '#e0783a'), (1, '#fff0c0')], XT=[(0, '#ff8a10'), (.5, '#ffd870'), (1, '#ffffff')], FE=[(0, '#6a3a0c'), (.35, '#b8741c'), (.65, '#f0b440'), (.88, '#ffe49a'), (1, '#ffffff')], EM='#ffc23a', gem='#fff0c0', glow=1., fe=.08); K.P.CL = CL_('#200608', '#6a1216', '#c84a28', '#ffe090'); K.P.ce = .3
    fo, sn, tr, f = lord(K); aL = J['arL']; O = J['chest'] + A(0, .30, -.30); K.rays(O, .52, 36, (.34, .07, .13, .07, .20, .07, .13, .07, ), 'chest', .020, rings=2, r=.009)
    for r in range(3): plumes(K, aL + A(.02, .09 - .03 * r, -.02), [((1, .62 - .20 * i - .25 * r, -.25 - .12 * i), (.46 - .035 * i) * (1 - .18 * r)) for i in range(5)], 'clL', 1, .040, .06, f'plume{r}')
    K.star(f(.80, 0, .04), .080, 'chest', n=12); K.gem(f(.80, 0, .05), .024, 'chest', 0)
@wears('e_salaf', 'zsalaf')
def e_salaf(K):
    J = K.J; K.metal = GOLDEN; K.P = Pal(CR=[(0, '#08060e'), (.3, '#1c1430'), (.55, '#3e2870'), (.8, '#9a78e0'), (1, '#f0e4ff')], XT=[(0, '#6a2ae0'), (.5, '#c09aff'), (1, '#ffffff')], FE=[(0, '#050408'), (.4, '#1a1426'), (.75, '#4a3478'), (1, '#c8a8ff')], EM='#a45cff', gem='#eadcff', glow=.9, fe=.25); K.P.CL = CL_('#08060e', '#2a1a4c', '#6a3ac0', '#d8b8ff'); K.P.ce = .6
    fo, sn, tr, f = lord(K); aL = J['arL']; O = J['chest'] + A(0, .34, -.30)
    for r in range(3): plumes(K, aL + A(.01, .09 - .03 * r, -.03), [((1, .85 - .24 * i - .2 * r, -.35 - .14 * i), (.52 - .035 * i) * (1 - .18 * r)) for i in range(6)], 'clL', 1, .038, .07, f'plume{r}')
    K.rays(O, .44, 24, (.30, .06, .12, .06), 'chest', .016, rings=2, r=.007, arc=-.55); K.star(f(.80, 0, .03), .060, 'chest', n=8); K.gem(f(.80, 0, .04), .018, 'chest', 0)
@wears('e_zalam', 'zzalam')
def e_zalam(K):
    J = K.J; K.metal = SILVER; K.P = Pal(CR=[(0, '#050406'), (.3, '#160a10'), (.55, '#3c0c18'), (.8, '#c01c34'), (1, '#ffc8c8')], XT=[(0, '#d00828'), (.5, '#ff5a6a'), (1, '#fff0f0')], HN=[(0, '#040306'), (.5, '#1c0a12'), (.85, '#b0142c'), (1, '#ffb0b0')], EM='#ff2038', gem='#ffc0c8', glow=1.); K.P.CL = CL_('#050406', '#24080e', '#a01024', '#ff8a90'); K.P.ce = .6
    from fenix import bolt
    fo, sn, tr, f = lord(K, mat='horn'); aL = J['arL']; O = J['chest'] + A(0, .20, -.28); K.wingpad([(.10, .30, .12, .30, .040), (.075, .20, .20, .42, .044), (.045, .08, .26, .44, .040), (.01, -.04, .28, .36, .034)], 1)
    for k, (d, l) in enumerate([((.75, 1, -.15), .95), ((1, .45, -.2), .90), ((1, -.1, -.2), .80), ((.8, -.7, -.2), .70)]): d = norm(A(*d)); s_ = norm(np.cross(d, (0, 0, 1))); P_ = [O + d * l * q + s_ * z * l for q, z in [(.10, 0), (.30, .07), (.38, -.05), (.62, .06), (.70, -.05), (1., .01)]]; K.add(bolt([tuple(p) for p in P_], [.016, .030, .034, .030, .030, 0], bone='chest', name='bolt'), 1)
    K.star(f(.80, 0, .03), .062, 'chest', n=8); K.gem(f(.80, 0, .04), .019, 'chest', 0)
    for i, a in enumerate((-.7, -.15, .4)): d, t = fo.dir(.9, a); o = fo.at(.86, a, .008); K.bl([o, o + d * .020 + t * .08, o + d * .024 + t * .18, o - d * .010 + t * .27], [.010, .014, .010, 0], 'haL', 'claw9', 1, .5, tuple(np.cross(d, t)), 'horn', 11)
@wears('e_lahab', 'zlahab')
def e_lahab(K):
    J = K.J; K.metal = GOLDEN; K.P = Pal(CR=[(0, '#240604'), (.3, '#6a1408'), (.55, '#c83a10'), (.8, '#ff9a30'), (1, '#fff0b8')], XT=[(0, '#ff3a08'), (.5, '#ffae30'), (1, '#fffbe0')], FL=[(0, '#8a1804'), (.35, '#f0500c'), (.7, '#ffb838'), (1, '#fffbd8')], EM='#ff7a1c', gem='#fff0b0', glow=1., hair=1.1); K.P.CL = CL_('#240604', '#8a1c08', '#f0600c', '#ffe080'); K.P.ce = .7
    fo, sn, tr, f = lord(K); aL = J['arL']; rng = K.rng
    for i in range(7): a = -.3 + .26 * i; K.add(tongue(tuple(aL + A(.0 + .012 * i, .085 - .012 * i, -.02)), (np.sin(a) + .25, np.cos(a), -.30), .50 - .035 * abs(i - 2), .060, (0, .14, 0), None, .14, 12, .3, 2, 'flame', 'clL', 'flame', rng), 1)
    O = J['chest'] + A(0, .22, -.28)
    for i in range(7): a = .25 + .40 * i; K.add(tongue(tuple(O + A(np.sin(a), np.cos(a), 0) * .12), (np.sin(a), np.cos(a), -.15), .80 - .05 * i, .085, (0, .22, 0), None, .13, 15, .3, 3, 'flame', 'chest', 'sun', rng), 1)
    K.star(f(.80, 0, .03), .070, 'chest', n=12); K.gem(f(.80, 0, .04), .021, 'chest', 0)
@wears('e_jalid', 'zjalid')
def e_jalid(K):
    ramad(K); K.L[:] = [p for p in K.L if p.name != 'ribbon']; J = K.J; K.P.XT = [(0, '#3a9ae8'), (.45, '#9adcff'), (1, '#ffffff')]; O = J['chest'] + A(0, .18, -.26)
    for i, (d, l, w) in enumerate([((.55, 1, -.15), .95, .050), ((.9, .72, -.18), 1.0, .054), ((1, .30, -.2), .92, .050), ((1, -.12, -.2), .76, .044), ((.85, -.55, -.2), .58, .036)]): d = norm(A(*d)); K.bl([O + d * .08, O + d * l * .35, O + d * l * .70 + A(0, .02, 0), O + d * l], [w * .5, w, w * .7, 0], 'chest', 'icewing', 1, .45, (0, 0, 1), 'crystal', 12, hard=1); K.bl([O + d * l * .30, O + d * l * .45 + A(.05, .05, .0), O + d * l * .62 + A(.10, .09, .0)], [w * .3, w * .5, 0], 'chest', 'iceb', 1, .5, (0, 0, 1), 'crystal', 7, hard=1)
@wears('e_jabal', 'zjabal')
def e_jabal(K):
    J = K.J; K.metal = BRONZE; K.P = Pal(CR=[(0, '#0c1a10'), (.3, '#1e4a30'), (.55, '#3a8a54'), (.8, '#98d898'), (1, '#f4ffe4')], XT=[(0, '#1aa84a'), (.5, '#8cf0a0'), (1, '#ffffff')], EM='#5adc7a', gem='#dcffe0', glow=.8, ST=[(0, '#1e1a16'), (.5, '#6a5c4a'), (1, '#c8b890')]); K.P.CL = CL_('#14100a', '#4a3820', '#8a7a40', '#e8f0a8')
    fo, sn, tr, f = lord(K); aL = J['arL']; ar = K.arm(); cr = lambda o, d, l, w, bn, both=1: K.bl([A(*o), A(*o) + norm(A(*d)) * l * .5, A(*o) + norm(A(*d)) * l], [w * .8, w, 0], bn, 'crys', both, .8, (1, 0, .2), 'crystal', 6, hard=1)
    for i in range(3): K.tl(ar, -.0 + .17 * i, .46 + .16 * i, -.1, 1.15 - .1 * i, (.045 - .010 * i, .070), 'arL' if i else 'clL', f'rock{i}', 1, keel=.026, gems=int(i == 0), thick=.010)
    for i in range(6): a = -.5 + .32 * i; cr(aL + A(.02 + .03 * i, .11 - .016 * i, -.05 + .03 * (i % 2)), (np.sin(a) * .8 + .2, 1, -.3), .34 - .04 * abs(i - 1), .038, 'clL')
    O = J['chest'] + A(0, .05, -.24); [cr(O + A(.05 + .06 * i, .02 * i, -.02 * i), (.16 + .28 * i, 1, -.28), .95 - .15 * i, .062 - .006 * i, 'chest') for i in range(5)]; K.star(f(.80, 0, .03), .070, 'chest', n=8); K.gem(f(.80, 0, .04), .024, 'chest', 0)
@wears('e_riyah', 'zriyah')
def e_riyah(K):
    J = K.J; K.metal = SILVER; K.P = Pal(CR=[(0, '#062420'), (.3, '#0e5a4c'), (.55, '#28a88a'), (.8, '#90f0d0'), (1, '#f4fffa')], FE=[(0, '#0e5a4c'), (.35, '#2ab090'), (.7, '#a8f8dc'), (1, '#ffffff')], XT=[(0, '#10c090'), (.5, '#90ffe0'), (1, '#ffffff')], EM='#4affc0', gem='#e0fff4', glow=.8, fe=.25); K.P.CL = CL_('#062a24', '#168a70', '#8af0d0', '#ffffff'); K.P.ce = .4
    fo, sn, tr, f = lord(K); aL = J['arL']; O = J['chest'] + A(0, .16, -.26)
    for r in range(2): plumes(K, O + A(.03, .03 - .05 * r, .01 * r), [((np.sin(a), np.cos(a), -.22), (1.02 - .045 * abs(i - 3)) * (1 - .38 * r)) for i in range(9 - 2 * r) for a in [.42 + .24 * i]], 'chest', 1, .058 - .014 * r, .05, f'wing{r}')
    for r in range(2): plumes(K, aL + A(.0, .085 - .03 * r, -.02), [((1, .55 - .25 * i, -.3 - .1 * i), (.34 - .03 * i) * (1 - .2 * r)) for i in range(4)], 'clL', 1, .032, .07, f'plume{r}')
    K.star(f(.80, 0, .03), .060, 'chest', n=8); K.gem(f(.80, 0, .04), .018, 'chest', 0)
@wears('e_zaman', 'zzaman')
def e_zaman(K):
    J = K.J; K.metal = GOLDEN; K.P = Pal(CR=[(0, '#0a1024'), (.3, '#1c2c5c'), (.55, '#3c5ca8'), (.8, '#a0c0f0'), (1, '#f8fbff')], XT=[(0, '#4a8aff'), (.5, '#b0d4ff'), (1, '#ffffff')], EM='#7ab0ff', gem='#e4f0ff', glow=.8); K.P.CL = CL_('#0a1024', '#2a4488', '#e0b048', '#fff4c8')
    fo, sn, tr, f = lord(K); aL = J['arL']; ar = K.arm(); O = J['chest'] + A(0, .16, -.30); K.rays(O, .56, 12, (.16, .08, .08), 'chest', .030, rings=2, r=.011); K.add(place(ring(.34, .006, 72, 6, 1, 'gold', 'chest', 'halo2'), np.eye(3), O), 0, rep=12)
    for i in range(60): a = i / 60 * 6.283; d = A(np.sin(a), np.cos(a), 0); K.bl([O + d * .50, O + d * (.535 if i % 5 else .555)], [.0035, .0035], 'chest', 'tick', 0, .6, (0, 0, 1), 'gold', 2)
    for a, l, w in [(.9, .44, .024), (-1.1, .30, .030)]: d = A(np.sin(a), np.cos(a), 0); K.bl([O - d * .07 + A(0, 0, .012), O + d * l * .25 + A(0, 0, .012), O + d * l * .70 + A(0, 0, .012), O + d * l + A(0, 0, .012)], [.006, w * .5, w, 0], 'chest', 'hand', 0, .25, (0, 0, 1), 'plate', 12)
    for i in range(3): K.tl(ar, .10 + .17 * i, .52 + .16 * i, -.1, 1.1 - .1 * i, (.030 - .006 * i, .050), 'arL', f'lame{i}', 1, keel=.016)
    K.star(f(.80, 0, .03), .070, 'chest', n=12); K.gem(f(.80, 0, .04), .021, 'chest', 0)
