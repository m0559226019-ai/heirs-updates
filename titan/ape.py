"""the snow ghoul: a long-armed climber, white mane, ice grown through its back and fists"""
from bipkit import *
rng = np.random.default_rng(51)
J = dict(hips=(0, .98, -.22), waist=(0, 1.18, -.12), chest=(0, 1.50, .10), neck=(0, 1.72, .30), head=(0, 1.86, .46), sh=(.40, 1.58, .16), el=(.58, 1.06, .10), wr=(.60, .56, .30), ha=(.60, .40, .33), hp=(.19, .94, -.22), kn=(.30, .58, -.02), an=(.28, .14, -.18), to=(.31, .05, .02))
R_ = dict(hips=.20, waist=.185, chest=.29, neck=.15, sh=.165, ar=.115, el=.095, fo=.120, wr=.085, ha=.095, th=.150, kn=.090, sh2=.092, an=.062, tf=[(1.05, .9), (1.0, .86), (1.12, .95), (1, 1)])
def hd(c):
    a = c.add; a([(0, 1.90, .42), (0, 1.94, .50), (0, 1.88, .58)], [.125, .130, .100], .06, (.92, 1), n=14, name='head'); a([(0, 1.86, .58), (0, 1.80, .66), (0, 1.77, .70)], [.085, .078, .058], .04, (1.05, .85), n=12, name='head'); a([(.02, 1.965, .625), (.075, 1.955, .605), (.120, 1.915, .545)], [.030, .034, .022], .02, n=10, name='head'); a([(.055, 1.905, .630), (.066, 1.905, .640)], [.023, .021], .010, cut=1, name='head'); a([(.022, 1.838, .735), (.020, 1.846, .70)], [.013, .008], .008, cut=1, name='head'); a([(0, 1.748, .60), (0, 1.752, .72)], [.040, .030], .012, (1.7, .5), cut=1, name='head')
def jaw(h=.008):
    k = int(np.ceil(.2 / h)); c = Clay((-k * h, 1.56, .40), (.2, 1.82, .80), h); a = c.add; a([(.095, 1.80, .48), (.085, 1.715, .56), (.045, 1.690, .665), (0, 1.692, .690)], [.034, .040, .038, .036], 0, n=16, name='jaw'); a([(0, 1.70, .55), (0, 1.69, .64)], [.05, .05], .04, (1.1, .7), name='jaw'); return c.smooth(1)
def parts(c):
    L = []; add = put(L); S = Sleeve(c, [(0, .92, -.30), (0, 1.18, -.12), (0, 1.50, .10), (0, 1.72, .30)], up=(0, .3, -1), reach=.6)
    e = ball((.058, 1.905, .640), .020, 10, 7, 'eye', 'head', 'eye', (1, .6, .5)); add(e, 1)
    for x, z, l, up_ in [(.058, .700, .085, 0), (.026, .725, .030, 0), (.050, .680, .100, 1), (.022, .710, .030, 1), (.072, .650, .034, 0), (.070, .640, .034, 1)]: p = A(x, 1.765 if not up_ else 1.705, z); s_ = 1 if up_ else -1; add(sweep([p, p + A(.004, s_ * l * .55, .006), p + A(.0, s_ * l, -.004)], [.014 * (.6 + l * 5), .011 * (.6 + l * 5), 0], n=6, sides=6, mat='tooth', bone='jaw' if up_ else 'head', name='tooth'), 1)
    b = lambda P, w, nm, bone='head', up=(.6, .7, .3), mat='crystal', both=1, th=.3: add(blade(P, w, th, 9, up, mat, bone, nm), both)
    b([(.050, 2.04, .52), (.120, 2.20, .42), (.150, 2.42, .30), (.120, 2.60, .24)], [.040, .040, .026, 0], 'horn', up=(1, 0, 0), th=.7); b([(.105, 1.99, .47), (.24, 2.06, .36), (.34, 2.20, .26)], [.034, .030, 0], 'horn2', up=(0, 1, .4), th=.7)
    for i in range(16):  # ice through the back
        u = rng.uniform(.30, .92); ph = rng.uniform(0, .95) if i > 3 else 0.; d, t = S.dir(u, ph); l = rng.uniform(.22, .50) * (1.25 - ph * .5); r = S.at(np.array(u), np.array(ph), -.04); dd = norm(d + A(0, .55, 0)); add(sweep([r, r + dd * l * .62, r + dd * l], [.036 + l * .05, .044 + l * .06, 0], n=5, sides=5, mat='crystal', bone='chest' if u > .55 else 'spine', name='crys'), int(ph > 0), hard=1)
    wr, el = A(*J['wr']), A(*J['el'])
    for i in range(7): t = .15 + .13 * i; o = el * (1 - t) + wr * t; a_ = -.5 + 1.0 * (i % 3) / 2; d = norm(A(.9, .25, -.9 + a_)); l = .15 + .12 * rng.random(); add(sweep([o + d * .06, o + d * (.08 + l * .6), o + d * (.08 + l) + A(0, l * .3, 0)], [.026, .034, 0], n=5, sides=5, mat='crystal', bone='foL', name='crys'), 1, hard=1)
    # the coat: long white locks from crown, shoulders, arms, back of the legs
    T = lambda r, d, l, w, bn, bend=(0, -.25, 0), nm='mane': add(tongue(r, d, l * rng.uniform(.85, 1.15), w, bend, None, .10, 8, .30, 1, 'fur', bn, nm, rng, 1 if rng.random() < .5 else -1), 1)
    for i in range(46): u = rng.uniform(.35, .97); ph = rng.uniform(.25, 2.9); d, t = S.dir(u, ph); T(S.at(np.array(u), np.array(ph), -.03), norm(d * .55 - t * .55 + A(0, -.55, 0)), .34, .055, 'chest' if u > .55 else 'spine')
    for i in range(26): t = rng.uniform(.0, 1.); q = A(*J['neck']) * (1 - t) + A(*J['sh']) * t; a_ = rng.uniform(-1.3, 1.3); d = norm(A(.35, np.cos(a_), np.sin(a_))); r = c.snap([q + d * .26], -.03)[0]; T(r, norm(d * .5 + A(.35, -.55, -.10)), .32, .055, 'clL' if t > .4 else 'chest')
    for i in range(14): a_ = rng.uniform(.4, 2.8); T(A(np.sin(a_) * .10, 1.93 + .10 * np.cos(a_) * .4, .44), norm(A(np.sin(a_), -.15 + .5 * np.cos(a_), -.55)), .30, .046, 'head')
    Sa = limb(c, J['sh'], J['el']); Sf = limb(c, J['el'], J['wr']); Sl = limb(c, J['hp'], J['kn']); Ss = limb(c, J['kn'], J['an'])
    for sl, n, l, bn, u1 in [(Sa, 16, .26, 'arL', .95), (Sf, 24, .24, 'foL', .92), (Sl, 12, .22, 'thL', .95), (Ss, 12, .16, 'shL', .8)]:
        for i in range(n): u = rng.uniform(.0, u1); ph = rng.uniform(-3.1, 3.1); d, t = sl.dir(u, ph); T(sl.at(np.array(u), np.array(ph), -.02), norm(d * .40 + t * .9), l, .044, bn, (0, -.1, 0), 'coat')
    [T((x, 1.70, .62 - .05 * abs(i)), (x * 2, -1, .1), .26, .034, 'jaw', (0, .1, -.3), 'beard') for i, x in enumerate([.01, .04, .075])]
    hand(add, J, .24, .042, 'hide', 4, name='finger', curl=.75); [add(sweep([(J['to'][0] + (i - 1.5) * .040, .05, .03), (J['to'][0] + (i - 1.5) * .046, .05, .10), (J['to'][0] + (i - 1.5) * .048, .01, .15)], [.028, .024, 0], n=6, sides=6, mat='claw', bone='ftL', name='claw'), 1) for i in range(4)]
    add(tile(limb(c, tuple(A(*J['chest']) * .4 + A(*J['sh']) * .6), J['sh'], J['el']), .10, .78, .1, 1.1, (.03, .10), 9, 9, tip=2.4, keel=.03, thick=.022, rim=.010, mat='crystal', bone='arL', name='icepad'), 1); return L
B = bbones(J, (0, 1.80, .50)); start = bstart(J)
FU = [(0, '#5a6c8c'), (.25, '#93a8c8'), (.5, '#c4d4e8'), (.75, '#eaf2fb'), (1, '#ffffff')]
P = Pal(HD=[(0, '#141c2c'), (.4, '#2f4260'), (.75, '#5a7a9e'), (1, '#93b4d0')], FL=FU, XT=[(0, '#1a78c8'), (.5, '#7ad4ff'), (1, '#f4ffff')], EY=[(0, '#ffffff'), (.5, '#a8f0ff'), (1, '#2a9aff')], EM='#7fe0ff', gem='#aef0ff', HF=('#0c1420', '#22344c', '#5a7a98'), hair=0.)
def hide(k, i, sd):
    X = i.P; o = list(furskin(i, i.p, lambda Q_: np.full(len(Q_), .040 * (1.4 if Q else 1)), lambda Q_, N: np.tile(A(.1, -1, -.25), (len(Q_), 1)), FU)); fc = ss(.13, .10, np.hypot(X[:, 0], (X[:, 1] - 1.87) * .8)) * ss(.50, .58, X[:, 2]) if k == 'body' else np.ones(len(X)) * ss(.60, .66, X[:, 2]); ch = ss(.20, .10, X[:, 0]) * ss(.3, .6, i.N[:, 2]) * ss(1.22, 1.34, X[:, 1]) * ss(1.66, 1.56, X[:, 1]) if k == 'body' else 0; hn = ss(.52, .44, X[:, 1]) * (X[:, 0] > .4) if k == 'body' else 0; f = np.clip(fc + ch + hn, 0, 1); n = noise(X, 30, 3); s = ramp(np.clip(.35 + (n - .5) * .9, 0, 1), P.HD); o[1] = mixc(o[1], s, f); o[0] = o[0] * (1 - f) + .003 * n * f; o[2] = o[2] * (1 - f) + .5 * f; return o
if __name__ == '__main__':
    c = bclay(J, R_, .0105, hd, top=.45); j_ = jaw(); L = parts(c); S = [(c, 'body', 6400, None), (j_, 'jawskin', 500, 'jaw')]
    if '-l' in sys.argv: look_(S, L, 'ap', [(.45, .08), (1.4, .05), (0, 0), (2.6, .2)], (0, 1.2, 0), 6.); sys.exit()
    build('ape', B, S, L, start, paintall(P, hide), dens=dict(body=1., crys=1.2, fur=1., tooth=1.2), size=2048, eyes=[(s * .058, 1.905, .652) for s in (1, -1)], tint=(.36, .42, .62), lod='.55,.22,.07')
