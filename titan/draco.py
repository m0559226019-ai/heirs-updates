from kit import *
import k2parts as K2, kirin_body as KB
from kirin_body import hp, ZS
rng = np.random.default_rng(8)
SPN = [(0, 2.00, -1.60), (0, 2.06, -.90), (0, 2.00, -.20), (0, 1.94, .50), (0, 2.02, 1.20), (0, 2.46, 1.72), (0, 3.04, 1.92), (0, 3.60, 2.04), (0, 3.90, 2.32)]
TLN = [(0, 2.02, -1.45), (0, 1.94, -2.30), (0, 1.98, -3.15), (0, 2.10, -4.00), (0, 2.12, -4.85), (0, 2.02, -5.70), (0, 1.92, -6.55), (0, 1.94, -7.35), (0, 2.08, -8.10)]
PIV = A(0, 2.62, 1.00); HM = rotm((1, 0, 0), .20) @ np.diag([.80, .88, 1.12]); HT = A(0, 3.90, 2.32); hx = lambda P: (np.asarray(P, float) - PIV) @ HM.T + HT; hw = lambda p: tuple(hx(hp(p)[0]))
world = lambda p, V: hx(V) if p.x.get('hd') else V
LG = {'f': [(.20, 1.92, 1.05), (.42, 1.50, .92), (.50, 1.16, 1.22), (.52, .92, 1.34)], 'b': [(.19, 1.94, -1.10), (.42, 1.56, -1.02), (.48, 1.20, -1.42), (.50, .94, -1.34)]}
def clay(h=.016):
    k_ = int(np.ceil(.85 / h)); c = Clay((-k_ * h, .55, -8.4), (.86, 4.30, 2.75), h); a = c.add
    a(SPN, [.225, .245, .235, .265, .275, .215, .172, .150, .130], 0, (.90, 1.04), n=110, name='trunk'); a(TLN, [.228, .210, .195, .176, .155, .130, .100, .070, .030], .10, (.88, 1.06), n=120, name='tl')
    for f, L in LG.items():
        n = {'f': ('fth', 'fsh', 'fpa'), 'b': ('bth', 'bsh', 'bpa')}[f]; p = [A(*q) for q in L]; a([tuple(p[0] - A(.06, -.08, 0)), tuple((p[0] + p[1]) / 2 + A(.03, .02, 0)), tuple(p[1])], [.17, .155, .100], .10, n=22, name=n[0]); a([tuple(p[1]), tuple(p[1] * .55 + p[2] * .45), tuple(p[2])], [.105, .092, .056], .05, n=20, name=n[1]); a([tuple(p[2]), tuple(p[3])], [.060, .070], .04, n=10, name=n[2])
    return c.smooth(1)
def parts(c, H, J):
    L = [p for p in K2.headparts(H, J, rng) if p.name not in ('antler', 'tine', 'collar', 'horn', 'ear', 'nosehorn', 'brow')]; add = put(L); S = Sleeve(c, SPN, reach=.7); Tl = Sleeve(c, TLN, n=110, reach=.6)
    hd = lambda P, w, n, nm, mat='horn', bone='head', both=1, sec=None, up=(1, 0, 0): add(sweep([tuple(hp(q)[0]) for q in P], np.asarray(w) * ZS, sec if sec is not None else np.stack([np.cos(q := np.linspace(0, 6.283, 9)[:-1]), np.sin(q) * .8], 1), n=n, up=up, mat=mat, bone=bone, name=nm), both, hd=1)
    # long horns that sweep back in two waves, a second pair below, a crown stone
    hd([(.075, 2.86, 1.06), (.120, 3.00, .90), (.190, 3.06, .62), (.270, 3.20, .32), (.330, 3.46, .06), (.350, 3.74, -.04)], [.062, .056, .048, .038, .024, 0], 24, 'antler'); hd([(.140, 2.78, 1.00), (.230, 2.82, .80), (.320, 2.80, .54), (.400, 2.90, .28)], [.038, .034, .024, 0], 15, 'tine'); hd([(.225, 3.10, .52), (.300, 3.26, .52), (.360, 3.42, .42)], [.030, .024, 0], 9, 'tine2')
    b = lambda P, w, nm, th=.2, mat='plate', up=(.5, .8, .3), both=1, bone='head': add(blade([tuple(hp(q)[0]) for q in P], np.asarray(w) * ZS, th, 14, up, mat, bone, nm), both, hd=1)
    b([(.030, 2.760, 1.440), (.105, 2.800, 1.340), (.190, 2.800, 1.200), (.265, 2.830, .980), (.350, 2.930, .740)], [.022, .078, .090, .062, 0], 'brow', .30, up=(.62, .70, .32)); b([(0, 2.80, 1.38), (0, 2.90, 1.28), (0, 2.96, 1.12), (0, 3.04, .92)], [.020, .042, .040, 0], 'crown', .5, 'crystal', (1, 0, 0), 0)
    # frills: three spines with skin between
    for k, (o, tips, bn) in enumerate([((.165, 2.60, .98), [(.46, 3.02, .62), (.60, 2.74, .48), (.58, 2.42, .56)], 'earL'), ((.140, 2.34, 1.06), [(.42, 2.30, .62), (.38, 2.02, .72)], 'jaw')]):
        T_ = [hp(q)[0] for q in tips]; O_ = hp(o)[0]; [add(blade([tuple(O_), tuple(O_ * .5 + t * .5 + A(.03, .02, 0)), tuple(t)], [.020, .024, 0], .7, 9, (1, 0, .6), 'horn', bn, 'spine'), 1, hd=1) for t in T_]
        for q in range(len(T_) - 1):
            nu, nv = 9, 9; u = np.linspace(.04, .96, nu)[:, None, None]; v = np.linspace(0, 1, nv)[None, :, None]; net = O_ + (T_[q] * (1 - v) + T_[q + 1] * v - O_) * u * (1 - .26 * np.sin(np.pi * v) * u) + A(.05, 0, .04) * np.sin(np.pi * v) * u
            class C_: grad = lambda s, X: np.tile(norm(A(1, .1, .7)), (len(X), 1))
            add(plate(C_(), net, .010, 0, .006, mat='membrane', bone=bn, name=f'frill{k}{q}', snapit=False), 1, hd=1, flex=0)
    # belly bands and long scales
    t = np.linspace(0, 1, 5)[:, None]; v = np.linspace(-1, 1, 13)[None]; av = np.abs(v)
    def bands(sl, us, w, sgn, pre, key):
        for i in range(len(us) - 1): ln = abs(us[i + 1] - us[i]) * 1.4; add(lay(sl, us[i] + sgn * (t * ln + ln * .75 * (1 - av) ** 1.1 * (.2 + .8 * t)), np.pi + v * w, .010 + .026 * t ** 1.4 + .012 * (1 - av) ** 2, .018, .010, mat='bone', bone='skin', name=f'{pre}{i}'), 0, key=f'{key}{i % 4}')
    bands(S, np.linspace(.94, .02, 21), 1.0, -1, 'bs', 'band'); bands(Tl, np.linspace(.02, .93, 26), .95, 1, 'bt', 'band')
    for sl, us, sg, big in [(S, np.linspace(.96, .03, 25), -1, 1.), (Tl, np.linspace(.0, .94, 34), 1, 1.)]:
        for i, u in enumerate(us):
            st_ = abs(us[1] - us[0]); r_ = 1 if sg < 0 else 1 - .3 * u
            for r, (a_, w) in enumerate([(.36, .36), (1.02, .40), (1.66, .42)]): uu = u + sg * st_ * .5 * (r % 2); q = f'leaf{(i + r) % 4}'; add(tile(sl, np.clip(uu, 0, 1), np.clip(uu + sg * st_ * 2.0, 0, 1), a_, w, (.008, .050 * r_), 5, 5, keel=.016, thick=.012, rim=.008, mat='plate', bone='skin', name=q), 1, leaf=1, key=q)
    # a sail of bright skin all along the back
    fin = lambda sl, u, sg, l, w, nm: (lambda d, T_, r: add(blade([tuple(r), tuple(r + d * l * .55 + sg * T_ * l * .28), tuple(r + d * l + sg * T_ * l * .95)], [w * .55, w, 0], .10, 9, tuple(np.cross(d, T_)), 'feather', 'skin', nm), 0, stiff=1, flex=.3, key='fin'))(*sl.dir(u, 0), sl.at(np.array(u), np.array(0.), -.02))
    for i in range(20): u = .80 - i * .040; fin(S, u, -1, .44 + .16 * np.sin(np.pi * i / 19), .105, 'fin')
    for i in range(34): u = .01 + i * .028; fin(Tl, u, 1, .52 - .30 * i / 34 + .05 * (i % 2), .100 - .035 * i / 34, 'fin')
    # mane: a bank of cloud round the skull; plume at the tail; tufts at the elbows; long whiskers
    N0 = A(0, 3.96, 2.20); hair = lambda r, d, l, w, bend, side, bone='head', both=1, turn=1, barbs=2: add(tongue(r, d, l * rng.uniform(.92, 1.08), w, bend, side, .17, 11, .26, barbs, bone=bone, rng=rng, turn=turn), both)
    for x, y, z, l, w, tn, bt in [(0, 1., -.8, 1.6, .150, 1, 0), (.34, .95, -.85, 1.55, .145, -1, 1), (.70, .62, -1, 1.25, .140, 1, 1), (.95, .28, -1, 1.15, .135, -1, 1), (1.0, -.10, -1, 1.05, .130, 1, 1), (.85, -.48, -.95, .95, .120, -1, 1), (.50, -.80, -.80, .85, .110, 1, 1), (.18, .5, -1.1, 1.5, .140, 1, 1), (.55, .22, -1.1, 1.35, .135, -1, 1)]: d = A(x, y, z); hair(N0 + norm(d) * A(.15, .14, .08), d, l, w, (.03, .14, -.10), np.cross(norm(d), (.3, .8, .7)), both=bt, turn=tn)
    e, eT = A(*TLN[-1]), norm(A(*TLN[-1]) - A(*TLN[-2]))
    for i in range(13): q = i * 2.399; d = norm(eT + A(np.cos(q) * .8, np.sin(q), 0) * (.12 + .05 * i)); add(tongue(e - eT * (.05 + .06 * i), d, 1.55 - .05 * i, .125, (0, .05, -.05), np.cross(d, A(np.cos(q), np.sin(q), .1)), .16, 12, .26, 2, bone='tl8', rng=rng, turn=1 if i % 2 else -1), 0)
    ch = hx(hp((0, 2.235, 1.600))[0]); [hair(ch + A(x * .8, .02, z), (x * 2, -1, -.30), l, w, (x, .1, -.35), (1, 0, .2), 'jaw', int(x > 0), tn) for x, z, l, w, tn in [(0, 0, .95, .085, 1), (.08, -.08, .75, .075, -1), (.15, -.18, .60, .066, 1)]]
    wk = hx(hp((.090, 2.470, 1.660))[0]); add(sweep([wk, wk + A(.35, -.16, .14), wk + A(.85, -.10, -.15), wk + A(1.15, .22, -.75), wk + A(1.10, .50, -1.45), wk + A(1.25, .46, -2.20)], [.026, .024, .020, .015, .010, 0], n=28, sides=6, mat='gold', bone='head', name='whisker'), 1, flex=1.4)
    # legs: guards, elbow tufts, four hooked claws, each holding a spark
    for f, q in LG.items():
        p = [A(*v_) for v_ in q]; n = f; bn = {'th': n + 'thL', 'sh': n + 'shL', 'pa': n + 'paL'}; s1 = Sleeve(c, [tuple(p[0] + A(.05, 0, 0)), tuple(p[1])], up=(1, .3, 0), reach=.4, soft=1.); s2 = Sleeve(c, [tuple(p[1]), tuple(p[2]), tuple(p[3])], up=(1, .3, 0), reach=.3, soft=1.)
        add(tile(s1, .10, .80, 0., 1.1, (.02, .06), 11, 11, tip=2.4, keel=.03, thick=.020, rim=.010, mat='plate', bone=bn['th'], name=n + 'thp'), 1, trim=.012, rmax=.036, gems=1); add(tile(s1, .50, 1.05, 0., .95, (.012, .035), 9, 9, tip=2.4, keel=.02, thick=.016, rim=.009, mat='plate', bone=bn['th'], name=n + 'thq'), 1, trim=.010); add(tile(s2, .02, .62, 0., 1.15, (.012, .030), 9, 9, tip=2.6, keel=.016, thick=.014, rim=.008, mat='plate', bone=bn['sh'], name=n + 'shp'), 1, trim=.010)
        back_ = norm(p[1] - p[2]); [hair(p[1] + A(0, .02, -.04 * k), norm(back_ + A(.12 * k, .25 * (1 - k), -.5)), .62 - .1 * k, .075, (0, .2, -.1), (0, 1, .3), bn['sh'], 1, 1 if k % 2 else -1, 1) for k in range(3)]
        for a_, l in [(-.75, .30), (-.25, .36), (.25, .36), (.75, .30), (np.pi, .24)]: d = A(np.sin(a_) * .9, -.10, np.cos(a_)); o = p[3]; add(sweep([o, o + d * l * .40 + A(0, .04, 0), o + d * l * .80 + A(0, -.03, 0), o + d * l * .92 + A(0, -.20, 0)], [.050, .044, .036, 0], n=10, sides=7, mat='claw', bone=bn['pa'], name='claw'), 1)
    add(place(ring(.62, .014, 80, 5, 1, 'gold', 'halo', 'halo'), rotm((1, 0, 0), .2), (0, 4.42, 1.52)), rep=12); add(place(ring(.52, .008, 72, 5, 1, 'gold', 'halo', 'halo'), rotm((1, 0, 0), .2), (0, 4.42, 1.52)), rep=12); [add(place(blade([d * .62, d * .68, d * (.98 if i % 2 == 0 else .78)], [.010, .024, 0], .3, 5, (0, 0, 1), 'core' if i % 2 == 0 else 'gold', 'halo', 'ray%d' % (i % 2)), rotm((1, 0, 0), .2), (0, 4.42, 1.52))) for i in range(12) for d in [A(np.sin(i / 12 * 6.283), np.cos(i / 12 * 6.283), 0)]]
    return L
B = [('hips', None, (0, 2.04, -.50)), ('chest', 'hips', (0, 1.95, .55)), ('neck', 'chest', (0, 2.06, 1.30)), ('neck1', 'neck', (0, 2.52, 1.74)), ('neck2', 'neck1', (0, 3.12, 1.94)), ('head', 'neck2', (0, 3.86, 2.22)), ('jaw', 'head', hw((0, 2.43, 1.04))), ('halo', 'neck2', (0, 4.42, 1.52))]
for s, q in (('L', 1), ('R', -1)): B += [(n + s, p + s if len(p) == 3 else p, tuple(A(*v) * A(q, 1, 1))) for n, p, v in [('ear', 'head', hw((.165, 2.60, .98))), ('fth', 'chest', LG['f'][0]), ('fsh', 'fth', LG['f'][1]), ('fpa', 'fsh', LG['f'][2]), ('bth', 'hips', LG['b'][0]), ('bsh', 'bth', LG['b'][1]), ('bpa', 'bsh', LG['b'][2])]]
B = [(n, p, v) for n, p, v in B]; TB = [(0, 2.03, -1.35)] + TLN[1:]
B += [(f'tl{i}', f'tl{i - 1}' if i else 'hips', p) for i, p in enumerate(TB)]
def start(n, V):
    y, z = V[:, 1], V[:, 2]
    if n == 'trunk': k = ss(1.35, 1.7, z) * ss(2.1, 2.4, y); a = tri([-.60, .50, 1.35], z); d = tri([2.25, 2.80, 3.40], y); return dict(hips=a[0] * (1 - k), chest=a[1] * (1 - k), neck=a[2] * (1 - k) + d[0] * k, neck1=d[1] * k, neck2=d[2] * k)
    if n == 'tl': c_ = [(p[2] + q[2]) / 2 for p, q in zip(TB, TB[1:] + [(0, 0, -8.6)])]; a = tri([-x for x in [-.9] + c_], -z); o = {f'tl{i}': a[i + 1] for i in range(len(TB))}; o['hips'] = a[0]; return o
    return {n + 'L': 1.}
P = Pal(CR=[(0, '#3a1c06'), (.25, '#7a4410'), (.5, '#c88422'), (.75, '#f0bc4a'), (1, '#fff0b8')], HD=[(0, '#2a1608'), (.4, '#6a3e14'), (.75, '#b47c2c'), (1, '#e6b860')], HN=[(0, '#1a3a4a'), (.3, '#2f7f94'), (.6, '#8fd8dc'), (1, '#ffffff')], FL=[(0, '#0f5a6a'), (.14, '#1f98a4'), (.32, '#7fd8d4'), (.55, '#d8f6ee'), (1, '#ffffff')], FE=[(0, '#0c4a5c'), (.35, '#1a9aa8'), (.7, '#7ae8dc'), (1, '#f4fff8')], MB=[(0, '#0c4a5c'), (.5, '#25a8b0'), (1, '#c8fff0')], BN=('#6a5a4a', '#cbb898', '#f6ecd8', '#ffffff'), XT=[(0, '#2ac8d8'), (.5, '#a8fff0'), (1, '#ffffff')], EY=[(0, '#ffffff'), (.4, '#b8fff4'), (1, '#18b0c0')], EM='#ffce4a', gem='#5af0e0', HF=('#0c1c24', '#1f4a58', '#5aa8b0'), fe=.35, glow=.6)
def hide(k, i, sd):
    if k == 'body': return list(scales(i, i.p, lambda P: np.full(len(P), .042), lambda P, N: np.tile(A(0, 0, -1), (len(P), 1)), P.HD, gap='#1a0e04', edge='#ffd27a', kind=dict(tilt=.3)))
    o = list(scales(i, i.p, lambda P: np.clip(.018 + .020 * ss(1.35, 1.0, P[:, 2]), .015, .036), lambda P, N: np.tile(A(0, .25, -1), (len(P), 1)), P.CR, gap='#3a1c06', edge='#fff0b0', kind=dict(tilt=.14, dome=.10, wd=.8), cloudy=.25, edgek=.3)); X = i.P; sock = np.exp(-(np.linalg.norm((X - hp((.150, 2.695, 1.268))[0]) * [1, 1.15, .8], axis=1) / .10) ** 4); o[1] = mixc(o[1], hexc('#06141a'), sock * .9); pal = ss(.0, -.5, i.N[:, 1]) * ss(.10, .06, X[:, 0]) if k == 'headskin' else ss(.3, .7, i.N[:, 1]) * ss(.09, .05, X[:, 0]); o[1] = mixc(o[1], hexc('#4a1420'), pal * .9); return o
if __name__ == '__main__':
    c = clay(); H, J = KB.head(); L = parts(c, H, J); S = [(c, 'body', 9000, None), (H, 'headskin', 2400, 'head', dict(hd=1)), (J, 'jawskin', 900, 'jaw', dict(hd=1))]
    if '-l' in sys.argv:
        for p in L: p.V = world(p, p.V)
        S = S[:1]; look_(S, L, 'dr', [(1.35, .05), (.45, .1), (0, .02), (2.6, .3)], (0, 2.3, -2.4), 20); sys.exit()
    build('draco', B, S, L, start, paintall(P, hide), dens=dict(body=.55, headskin=1.7, jawskin=1.5, mask=2., brow=1.8, cheek=1.8, cheek2=1.6, jawg=1.5, leaf0=2., leaf1=2., leaf2=2., leaf3=2., band0=1.3, plate=1.4, fin=1.1, whisker=.25, halo=1.4, flame=.95, antler=1.), size=4096, eyes=[(x * s, y, z) for s in (1, -1) for x, y, z in [hw((.162, 2.700, 1.285))]], tint=(.34, .22, .30), lod='.52,.22,.07', warp=world)
