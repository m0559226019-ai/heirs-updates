"""the stone giant: broken slabs held together by a light that has not gone out"""
from bipkit import *
rng = np.random.default_rng(41)
J = dict(hips=(0, 1.02, 0), waist=(0, 1.22, .01), chest=(0, 1.62, .04), neck=(0, 1.86, .08), head=(0, 2.00, .16), sh=(.52, 1.74, .03), el=(.72, 1.22, -.02), wr=(.76, .74, .10), ha=(.76, .60, .12), hp=(.21, .98, 0), kn=(.27, .56, .06), an=(.28, .16, -.02), to=(.30, .06, .16))
def box(P, c, h, ax, an, tp=0., r=.022):
    R_ = rotm(ax, an); q = (P - A(*c)) @ R_; k = 1 + tp * np.clip(q[:, 1] / h[1], -1, 1); q = np.abs(np.stack([q[:, 0] / k, q[:, 1], q[:, 2] / k], 1)) - (A(*h) - r); return (np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0) - r) * .8
SL = [('trunk', (0, 1.68, .02), (.30, .25, .20), (0, 0, 1), 0, .34), ('trunk', (.19, 1.74, .13), (.17, .20, .12), (.3, .2, .6), .30, .3), ('trunk', (0, 1.36, .02), (.155, .12, .13), (0, 1, 0), .2, .2), ('trunk', (0, 1.09, 0), (.185, .10, .14), (1, 0, 0), .1, -.25), ('trunk', (.12, 1.00, .10), (.075, .15, .035), (0, .2, 1), .25, .5), ('trunk', (.14, 1.95, -.07), (.13, .09, .13), (0, .3, 1), .5, -.3), ('head', (0, 2.04, .19), (.095, .145, .115), (1, 0, 0), .18, .18), ('head', (0, 2.13, .24), (.115, .035, .07), (1, 0, 0), .35, 0), ('head', (0, 1.92, .25), (.060, .045, .055), (1, 0, 0), .1, .3),
      ('ar', (.55, 1.78, .02), (.15, .20, .16), (.2, .4, 1), -.7, .25), ('ar', (.68, 1.92, -.02), (.10, .22, .13), (.1, .1, 1), -.85, -.55), ('ar', (.65, 1.42, 0), (.082, .15, .088), (0, .3, 1), .2, .15), ('fo', (.745, .98, .04), (.125, .25, .13), (.1, .5, .1), .3, -.32), ('fo', (.80, 1.06, .02), (.055, .24, .10), (.1, .3, 1), -.12, -.5), ('ha', (.765, .63, .12), (.105, .085, .110), (0, 1, .1), .3, 0),
      ('th', (.225, .80, .03), (.100, .165, .110), (0, 1, 0), .2, .22), ('sh', (.275, .39, .03), (.110, .20, .120), (0, .6, .2), .3, -.22), ('sh', (.28, .56, .12), (.070, .100, .055), (1, 0, 0), .4, .4), ('ft', (.29, .085, .07), (.115, .085, .20), (0, 1, 0), .1, -.2)]
def clay(h=.011):
    k = int(np.ceil(1.08 / h)); c = Clay((-k * h, -.04, -.50), (1.08, 2.45, .60), h); n = c.n; G = np.stack(np.meshgrid(*[np.arange(q) for q in n], indexing='ij'), -1).reshape(-1, 3) * h + c.lo; F = np.full(len(G), .5); I = np.zeros(len(G), int)
    for nm, ce, hf, ax, an, tp in SL:
        for sg in (1, -1) if abs(ce[0]) > 1e-6 else (1,):
            M_ = A(sg, 1, 1); near = (np.abs(G * M_ - A(*ce)) < np.linalg.norm(hf) * 1.25 + .06).all(1); d = box(G[near] * M_, ce, hf, ax, an, tp); 
            if nm not in c.names: c.names.append(nm)
            j = c.names.index(nm); f = F[near]; w = d < f; ii = I[near]; ii[w] = j; I[near] = ii; F[near] = np.minimum(f, d)
    s = np.abs(F) < .10; F[s] -= rnd_rock(G[s] * A(1, 1, 1), None, 5, 7., .020) + (noise(G[s], 26, 2) - .5) * .010; c.F = F.reshape(n).astype(np.float32); c.I = I.reshape(n).astype(np.int16); return c.smooth(1)
def parts(c):
    L = []; add = put(L); cr = lambda P, w, bn, nm='crys', both=1: add(sweep([tuple(q) for q in P], w, n=6, sides=5, mat='crystal', bone=bn, name=nm), both, hard=1)
    # the light inside: a heart, cords through every joint
    add(ball((0, 1.60, .285), .070, 16, 10, 'core', 'chest', 'heart', (1, 1.3, .7))); cord = lambda P, w, bn, both=1: add(sweep(P, w, n=8, sides=6, mat='core', bone=bn, name='cord'), both)
    cord([(0, 1.05, 0), (0, 1.45, .02)], [.075, .075], 'spine', 0); cord([(0, 1.84, .06), (0, 2.0, .16)], [.05, .04], 'neck', 0); cord([(.42, 1.72, .02), J['sh'], (.66, 1.38, 0)], [.06, .06, .05], 'arL'); cord([(.66, 1.38, 0), J['el'], (.75, 1.02, .04)], [.05, .06, .05], 'foL'); cord([(.76, .80, .10), (.77, .62, .12)], [.05, .05], 'haL'); cord([J['hp'], (.24, .78, .03)], [.07, .06], 'thL'); cord([(.25, .70, .05), J['kn'], (.28, .42, .03)], [.05, .055, .05], 'shL'); cord([(.28, .30, .0), J['an']], [.05, .045], 'ftL')
    e = ball((.058, 2.03, .335), .019, 8, 6, 'eye', 'head', 'eye', (1.6, .55, .5)); add(e, 1)
    for x, y, z, l, dx, dz, b_ in [(0, 1.98, -.20, .52, 0, -.45, 0), (.13, 2.00, -.16, .44, .30, -.40, 1), (.24, 1.94, -.12, .32, .55, -.35, 1), (.07, 1.86, -.24, .34, .15, -.95, 1)]: o = A(x, y, z); d = norm(A(dx, 1, dz)); cr([o - d * .08, o + d * l * .6, o + d * l], [.040, .050, 0], 'chest', both=b_)
    bl = lambda P_, w, bn, both=1: add(blade(P_, w, .30, 10, (1, .1, .2), 'stone', bn, 'shard'), both); bl([(.60, 1.92, .02), (.78, 2.16, -.06), (.92, 2.48, -.20)], [.09, .11, 0], 'arL'); bl([(.74, 1.80, 0), (.94, 1.92, -.06), (1.10, 2.10, -.16)], [.06, .08, 0], 'arL'); bl([(.82, .92, .0), (.92, 1.14, -.08), (.96, 1.40, -.18)], [.06, .085, 0], 'foL'); bl([(0, 2.16, .10), (0, 2.34, .02), (0, 2.58, -.12)], [.05, .06, 0], 'head', 0); bl([(.09, 2.12, .12), (.17, 2.28, .04), (.22, 2.46, -.08)], [.04, .05, 0], 'head'); bl([(.30, .56, .14), (.33, .72, .20), (.35, .90, .20)], [.045, .05, 0], 'shL')
    for o, d, l, bn in [((.62, 1.94, 0), (.7, 1, -.2), .26, 'arL'), ((.70, 1.88, -.06), (1, .6, -.5), .20, 'arL'), ((.86, 1.06, -.04), (1, .4, -.4), .22, 'foL'), ((.88, .94, .04), (1, .1, 0), .16, 'foL'), ((.34, .48, .14), (.6, .5, 1), .12, 'shL')]: o, d = A(*o), norm(A(*d)); cr([o - d * .06, o + d * l * .6, o + d * l], [.030, .038, 0], bn)
    hand(add, J, .26, .050, 'stone', 4, name='finger'); return L
B = bbones(J, (0, 1.95, .20)); start = bstart(J)
RK = [(0, '#26232c'), (.3, '#4e4853'), (.55, '#7d747a'), (.8, '#b0a49c'), (1, '#e4d8c4')]
P = Pal(HD=RK, ST=RK, XT=[(0, '#d8781a'), (.5, '#ffc85a'), (1, '#fff6d0')], EY=[(0, '#ffffff'), (.5, '#ffe08a'), (1, '#ff9a20')], EM='#ffb040', gem='#ffe08a', moss=('#2c4a24', '#5c8a38', '#a4cc5c'), veins=.42)
hide = lambda k, i, sd: rockskin(i, RK, 3, .42, P.moss, P.EM, .42, .55)
if __name__ == '__main__':
    c = clay(); L = parts(c); S = [(c, 'body', 7200, None)]
    if '-l' in sys.argv: look_(S, L, 'go', [(.45, .08), (1.4, .05), (0, 0), (2.6, .2)], (0, 1.2, 0), 6.2); sys.exit()
    build('golem', B, S, L, start, paintall(P, hide), dens=dict(body=1., crys=1.3, finger=1.), size=2048, eyes=[(s * .058, 2.03, .345) for s in (1, -1)], tint=(.26, .22, .34), lod='.75,.28,.08')
