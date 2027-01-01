"""the red qilin, third and true: a compact deer-lion body, a tall plated neck, columns for legs, a crown of pale fire"""
from kit import *
rng = np.random.default_rng(7)
SP = [(0, 2.30, -1.12), (0, 2.40, -.78), (0, 2.30, -.28), (0, 2.30, .18), (0, 2.42, .54), (0, 2.86, .76), (0, 3.32, .80), (0, 3.72, .78), (0, 4.00, .84)]
F = dict(sh=(.34, 2.48, .46), ua=(.43, 2.08, .52), el=(.455, 1.66, .46), kn=(.46, 1.12, .53), cn=(.46, .70, .52), an=(.46, .38, .52), pw=(.465, .18, .62))
Bk = dict(hp=(.24, 2.36, -.78), th=(.38, 2.02, -.62), kn=(.45, 1.62, -.42), sh=(.455, 1.28, -.70), hk=(.455, 1.00, -1.00), cn=(.455, .66, -.96), an=(.46, .38, -.93), pw=(.465, .18, -.82))
TL = [(0, 2.40, -1.06), (0, 2.42, -1.42), (0, 2.46, -1.84), (0, 2.72, -2.24), (0, 3.18, -2.46), (0, 3.68, -2.38), (0, 4.02, -2.08)]
def body(h=.015):
    k_ = int(np.ceil(.86 / h)); c = Clay((-k_ * h, -.03, -2.7), (.86, 4.35, 1.3), h); a = c.add
    a(SP, [.20, .35, .30, .36, .42, .325, .245, .205, .185], 0, [(.92, 1), (.90, 1), (.84, 1.02), (.86, 1.10), (.88, 1.10), (.96, 1.05), (1, 1), (1, 1), (1, 1)], n=90, name='trunk')
    a([(0, 2.60, .72), (0, 2.22, .66), (0, 1.98, .34), (0, 2.02, -.10)], [.27, .30, .22, .14], .14, (.9, 1), n=24, name='trunk')
    g = lambda *k: [F[q] for q in k]; a(g('sh', 'ua', 'el'), [.24, .245, .190], .10, (.82, 1.08), n=24, name='fth'); a(g('el', 'kn', 'cn', 'an'), [.190, .158, .140, .140], .06, (.94, 1.04), n=30, name='fsh'); a([F['kn'], (.46, 1.02, .60)], [.13, .10], .06, name='fsh')
    a([(.46, .40, .52), F['pw']], [.145, .165], .06, name='fft'); [a([(.465 + x, .22, .66), (.465 + x * 1.35, .115, .80 - abs(x) * .5)], [.082, .088], .035, n=6, name='fft') for x in (-.105, 0, .105)]
    g = lambda *k: [Bk[q] for q in k]; a(g('hp', 'th', 'kn'), [.34, .30, .205], .12, (.78, 1.08), n=26, name='bth'); a(g('kn', 'sh', 'hk'), [.200, .160, .125], .06, (.92, 1.05), n=24, name='bsh'); a(g('hk', 'cn', 'an'), [.128, .120, .132], .05, n=16, name='bpa')
    a([(.46, .40, -.93), Bk['pw']], [.138, .158], .06, name='bft'); [a([(.465 + x, .22, -.78), (.465 + x * 1.35, .115, -.64 - abs(x) * .5)], [.080, .086], .035, n=6, name='bft') for x in (-.10, 0, .10)]
    a(TL, [.20, .155, .140, .130, .115, .085, .03], .08, [(.9, 1)] * 7, n=70, name='tl'); return c.smooth(1)
# the head has its own clay: a short wedge, broad in the brow, with the jaw hanging under it
HZ = 1.30; HO = A(0, 4.14, .92); HR = rotm((1, 0, 0), .34); hw = lambda P: np.asarray(P, float) * HZ @ HR.T + HO
def skull(h=.0085):
    k = int(np.ceil(.34 / h)); c = Clay((-k * h, -.30, -.34), (.34, .34, .74), h); a = c.add
    a([(0, .06, -.16), (0, .08, .06), (0, .03, .20)], [.190, .195, .165], .05, [(1.04, .92)] * 3, n=16, name='head'); a([(0, .02, .18), (0, -.035, .36), (0, -.065, .52)], [.145, .108, .088], .06, [(1, .92), (1, .90), (1.08, .86)], n=18, name='head')
    a([(0, .11, .16), (0, .035, .36), (0, -.005, .50)], [.055, .050, .050], .05, (1, .8), n=14, name='head'); a([(.055, -.035, .56), (.045, -.070, .59)], [.040, .030], .03, name='head'); a([(.070, .135, .14), (.145, .165, .02), (.19, .18, -.14)], [.045, .055, .035], .04, n=12, name='head')
    a([(.15, -.02, .08), (.155, -.06, .20), (.09, -.085, .34)], [.075, .062, .035], .05, n=12, name='head'); a([(.118, .068, .190), (.166, .088, .110)], [.040, .036], .018, cut=1, n=8, name='head'); a([(.052, -.045, .61), (.066, -.040, .585)], [.014, .012], .008, cut=1, name='head'); return c.smooth(1)
def jaw(h=.0085):
    k = int(np.ceil(.26 / h)); c = Clay((-k * h, -.36, -.16), (.26, -.02, .66), h); a = c.add; a([(.12, -.12, .0), (.095, -.185, .20), (.055, -.195, .38)], [.060, .052, .036], 0, (.8, 1.05), n=18, name='jaw'); a([(0, -.175, .20), (0, -.195, .40), (0, -.190, .49)], [.065, .056, .044], .05, (1.1, .7), n=12, name='jaw'); return c.smooth(1)
def lock(r, d, l, w, bn, nm='mane', hook=.16, bend=(0, .10, 0), side=None, barbs=1, turn=1, th=.30, seg=20, prof=(.34, .74, 1, 1, .84, .52, 0), mat='flame'):
    """one big lick of pale fire: fat in the middle, hooked at the tip, a smaller lick leaving its side"""
    return tongue(tuple(A(*r)), tuple(A(*d)), l, w, bend, side, hook, seg, th, barbs, mat, bn, nm, rng, turn, prof)
def parts(c, H, J):
    L = []; add = put(L); hd = lambda p, both=0, **x: [(q.x.update(hd=1), setattr(q, 'V', hw(q.V))) for q in (p if isinstance(p, list) else [p])] and add(p, both, **x)
    bl = lambda P, w, bn, nm, both=1, th=.24, up=(0, 1, .2), mat='plate', n=14, **x: add(blade(P, w, th, n, up, mat, bn, nm), both, **x); hb = lambda P, w, bn, nm, both=1, th=.3, up=(0, 1, .2), mat='plate', n=12, **x: hd(blade(P, w, th, n, up, mat, bn, nm), both, **x)
    t = np.linspace(0, 1, 9)[:, None]; v = np.linspace(-1, 1, 21)[None]; av = np.abs(v)
    # the breast: broad white shields from the throat to the belly, each with a point, each lying on the next
    FS = Sleeve(c, [(0, 3.86, .78), (0, 3.45, .79), (0, 3.02, .74), (0, 2.60, .52), (0, 2.26, .28), (0, 2.16, -.06), (0, 2.18, -.40)], up=[(0, .1, 1), (0, 0, 1), (0, -.05, 1), (0, -.35, 1), (0, -1, .55), (0, -1, .05), (0, -1, 0)], reach=.8)
    N_ = 11
    for i in range(N_):
        u = .015 + .90 * (i / N_) ** .96; du = .115; wd = np.interp(u, [0, .3, .55, .8, 1], [.95, .92, .80, .62, .45]); bn = 'neck3' if u < .10 else 'neck2' if u < .24 else 'neck1' if u < .38 else 'neck' if u < .50 else 'chest' if u < .80 else 'spine'
        add(lay(FS, np.clip(u + t * du + .042 * (1 - av) ** 1.3 * t, 0, 1), v * wd * (1 - .10 * t ** 3), .012 + .050 * t ** 1.3 + .035 * (1 - av) ** 1.6, .030, .014, mat='bone', bone=bn, name=f'shield{i}'), 0, key=f'shield{i % 4}')
    # gold edging that runs beside the shields, from the jaw down to the breast
    for i in range(6): u = .05 + .095 * i; a = np.interp(u, [0, .3, .55, .8], [1.02, 1.0, .90, .74]); add(lay(FS, u + np.linspace(0, 1, 7)[:, None] * .145, a + (np.linspace(0, 1, 7)[:, None]) * .05 + np.linspace(-.13, .22, 7)[None] * np.sin(np.pi * np.clip(np.linspace(0, 1, 7)[:, None] * .9 + .1, 0, 1)) ** .7, .030 + .030 * t[:7] * 0 + .02 * np.linspace(0, 1, 7)[:, None], .024, .010, mat='gold2', bone='neck2' if u < .2 else 'neck1' if u < .36 else 'neck' if u < .46 else 'chest', name='edge'), 1, key=f'edge{i % 2}')
    # shoulders: one tall kite each side, its point standing over the back, two more leaves behind it
    Fa = Sleeve(c, [tuple(A(*F['sh']) + A(0, .22, -.04)), F['ua'], F['el']], up=(1, 0, .55), reach=.5, soft=1.)
    def kite(P, w, bn, nm, up, th=.16, n=18, prof=None, mat='plate'): R_ = np.interp(np.linspace(0, 1, 9), np.linspace(0, 1, len(w)), w); add(sweep([tuple(p) for p in crom(A(*P), 9)], R_, np.array([[1, 0], [.62, .45], [.22, .86], [0, 1], [-.5, .5], [-.5, -.5], [0, -1], [.22, -.86], [.62, -.45]]) * [th, 1], n=n, up=up, mat=mat, bone=bn, name=nm), 1)
    kite([(.60, 1.60, .74), (.68, 1.98, .84), (.72, 2.45, .78), (.70, 2.92, .58), (.66, 3.42, .22)], [0, .150, .235, .185, 0], 'fscL', 'kite', (.75, .1, .75), .24)
    kite([(.58, 1.72, .30), (.66, 2.12, .34), (.68, 2.52, .18), (.66, 2.92, -.14)], [0, .125, .150, 0], 'fscL', 'kite2', (1, .1, .25), .20); kite([(.50, 1.90, .04), (.58, 2.24, .02), (.60, 2.50, -.16), (.58, 2.74, -.46)], [0, .095, .115, 0], 'fscL', 'kite3', (1, .1, .1), .20)
    # the legs wear pointed guards: elbow, knee, ankle; the same behind
    Fl = Sleeve(c, [F['el'], F['kn'], F['cn'], F['an']], up=(.18, 0, 1), reach=.34, soft=1.); Bu = Sleeve(c, [Bk['hp'], Bk['th'], Bk['kn']], up=(1, 0, 0), reach=.5, soft=1.); Bl = Sleeve(c, [Bk['kn'], Bk['sh'], Bk['hk']], up=(.3, .6, 1), reach=.34, soft=1.); Bp = Sleeve(c, [Bk['hk'], Bk['cn'], Bk['an']], up=(.2, 0, 1), reach=.3, soft=1.)
    def guard(S, u0, u1, pt, w, bn, nm, lift=(.018, .045), mat='plate'): W_ = np.linspace(-1, 1, 19)[None]; aw = np.abs(W_); T_ = np.linspace(0, 1, 9)[:, None]; add(lay(S, np.clip(u0 - .05 * (1 - aw) * (1 - T_) + (u1 - u0) * T_ + pt * (1 - aw) ** 1.15 * T_ - .03 * aw * T_, 0, 1), W_ * w, lift[0] + (lift[1] - lift[0]) * T_ ** 1.3 + .022 * (1 - aw) ** 1.5, .030, .014, mat=mat, bone=bn, name=nm), 1, trim=.030, key=nm)
    guard(Fl, .03, .30, .16, 1.75, 'fshL', 'gu0'); guard(Fl, .40, .60, .14, 1.85, 'fshL', 'gu1'); guard(Fl, .72, .88, .11, 2.1, 'fpaL', 'gu2'); guard(Bl, .10, .46, .20, 1.7, 'bshL', 'gv0'); guard(Bp, .04, .34, .20, 1.85, 'bpaL', 'gv1'); guard(Bp, .58, .84, .15, 2.1, 'bpaL', 'gv2')
    for i, (a0, l, w) in enumerate([(-.55, .92, .50), (.05, .98, .50), (.62, .90, .44)]): add(tile(Bu, .02 + .05 * i, l, a0, w, (.020, .060), 12, 13, tip=2.1, shift=.30, keel=.040, thick=.030, rim=.014, mat='plate', bone='bthL', name=f'th{i}'), 1, trim=.024)
    # paws: black claws, each out of a gold cuff
    for (an, pw, bn, k) in [(F['an'], F['pw'], 'fftL', 1.), (Bk['an'], Bk['pw'], 'bftL', .94)]:
        for x in (-.105, 0, .105): o = A(pw[0] + x * 1.32, .155, pw[2] + .165 - abs(x) * .5); add(sweep([o + A(0, .035, -.07), o + A(x * .15, .03, .06), o + A(x * .30, -.035, .17), o + A(x * .36, -.135, .225)], [.060 * k, .072 * k, .050 * k, 0], np.array([[1, 0], [.6, .7], [-.3, .9], [-.8, .45], [-.8, -.45], [-.3, -.9], [.6, -.7]]), n=12, up=(0, 1, .2), mat='claw', bone=bn, name='claw'), 1); add(sweep([o + A(0, .075, -.12), o + A(x * .1, .070, -.02), o + A(x * .2, .028, .075)], [.050 * k, .062 * k, 0], np.array([[.8, 0], [.3, 1], [-.5, .9], [-.5, -.9], [.3, -1]]), n=7, up=(0, 1, .1), mat='gold2', bone=bn, name='toe'), 1)
    # pale fire on the legs: at the elbow, behind the cannon, over the heel
    for (x, y, z), d, l, w, bn, tn in [((.50, 1.72, .26), (.25, .55, -1), .72, .105, 'fthL', 1), ((.50, 1.36, .36), (.35, .35, -1), .52, .085, 'fshL', -1), ((.50, .92, .40), (.35, .55, -1), .56, .090, 'fshL', 1), ((.50, .52, .38), (.35, .60, -1), .48, .080, 'fpaL', -1), ((.49, 1.52, -.66), (.20, .9, -.9), .62, .095, 'bshL', 1), ((.49, 1.08, -1.12), (.25, .65, -1), .66, .100, 'bpaL', -1), ((.49, .56, -1.06), (.25, .60, -1), .50, .082, 'bpaL', 1)]: add(lock((x, y, z), d, l, w, bn, 'heel', .15, (0, .28, 0), (.15, 1, .3), 1, tn), 1, key='heel0')
    # ---- the head ----
    sy = lambda r: np.vstack([r, (np.asarray(r, float) * A(-1, 1, 1))[::-1][1:]]); vv = np.abs(np.linspace(-1, 1, 13))[None]
    for i, (z0, z1, w0, w1) in enumerate([(.56, .44, .050, .070), (.47, .35, .060, .078), (.38, .25, .066, .088), (.28, .12, .072, .104)]): y = lambda z: float(np.interp(z, [.10, .20, .36, .50, .58], [.185, .150, .080, .038, .010])); hd(plate(H, loft([sy([(w0, y(z0) - .012, z0), (w0 * .5, y(z0), z0 + .012), (0, y(z0), z0 + .030)]), sy([(w1, y(z1) - .020, z1), (w1 * .5, y(z1), z1), (0, y(z1) + .006, z1 - .012)])], 7, 13), .012, .012 + .016 * (1 - vv), .006, mat='plate', bone='head', name=f'nose{i}'), 0, trim=.006)
    # brows of gold: they meet over the nose like a drawn bow and run back into the horns
    hb([(.020, .135, .345), (.085, .185, .250), (.165, .250, .110), (.235, .345, -.10)], [.018, .050, .056, 0], 'head', 'brow', th=.55, up=(.3, 1, .35), mat='gold2', n=16); hb([(0, .165, .300), (0, .235, .180), (0, .330, .02)], [.022, .052, 0], 'head', 'crest', 0, .6, (1, 0, 0), 'gold2', 12); hb([(.040, .215, .205), (.085, .300, .110), (.115, .430, -.02)], [.026, .036, 0], 'head', 'crest2', 1, .6, (1, 0, .2), 'gold2', 12)
    hb([(.105, .030, .255), (.170, .035, .150), (.225, .075, .01), (.300, .150, -.18)], [.020, .052, .060, 0], 'head', 'cheek', th=.34, up=(1, .25, .3), n=14, trim=.010); hb([(.085, -.090, .345), (.150, -.085, .210), (.215, -.060, .05), (.290, -.020, -.14)], [.016, .046, .056, 0], 'head', 'cheek2', th=.34, up=(1, -.1, .3), n=14, trim=.010)
    # eyes: slits of light under the brow
    hd(blade([(.078, .078, .262), (.118, .094, .214), (.158, .122, .136), (.196, .168, .050)], [.008, .030, .026, 0], .55, 14, (.25, 1, .1), 'eye', 'head', 'eye'), 1)
    # branching horns, gold at the root, dark at the tips
    def horn_(P, R_, both=1, n=26, bn='head', nm='horn'): hd(sweep(P, R_, np.array([[np.cos(a) * 1.0, np.sin(a) * .74] for a in np.arange(9) / 9 * 6.283]), n=n, up=(0, .2, 1), mat='horn', bone=bn, name=nm), both)
    horn_([(.095, .225, .06), (.175, .400, .00), (.285, .560, -.06), (.300, .760, -.10), (.235, .960, -.10), (.270, 1.130, -.18)], [.056, .050, .044, .036, .024, 0]); horn_([(.245, .520, -.05), (.360, .600, .06), (.420, .730, .12)], [.036, .026, 0], n=12); horn_([(.300, .740, -.10), (.410, .820, -.10), (.450, .950, -.15)], [.030, .022, 0], n=12)
    # teeth, a small tusk, whiskers, the beard
    for x, z, l, r in [(.024, .600, .040, .014), (.056, .575, .085, .020), (.074, .520, .045, .015), (.084, .465, .042, .015), (.092, .410, .038, .014)]: hd(sweep([(x, -.112, z), (x * 1.03, -.112 - l * .55, z + .008), (x * .97, -.112 - l, z - .006)], [r, r * .8, 0], n=6, sides=6, mat='tooth', bone='head', name='tooth'), 1)
    for x, z, l, r in [(.020, .500, .034, .012), (.046, .478, .066, .016), (.062, .425, .036, .013), (.072, .370, .034, .012)]: hd(sweep([(x, -.170, z), (x * 1.03, -.170 + l * .55, z + .006), (x * .97, -.170 + l, z - .004)], [r, r * .8, 0], n=6, sides=6, mat='tooth', bone='jaw', name='tooth'), 1)
    hd(sweep([(.070, -.060, .560), (.26, -.14, .66), (.50, -.02, .58), (.62, .26, .40), (.52, .46, .20), (.66, .56, .02)], [.016, .015, .012, .010, .007, 0], n=34, sides=6, mat='whisk', bone='head', name='whisker'), 1, flex=1.)
    for x, z, l, w, b in [(0, .44, .95, .075, 0), (.050, .34, .66, .062, 1), (.085, .20, .46, .056, 1)]: hd(lock((x, -.205, z), (x * 2.2, -1, .10 - .5 * (x > .06)), l / 1.3, w / 1.3, 'jaw', 'beard', .10, (0, 0, -.16), (1, 0, .2), 1, 1 if x < .06 else -1), b, key='beard0')
    # the crown of fire: few, great, each with its own hook
    for (x, y, z), d, l, w, tn, b in [((0, .24, -.10), (0, 1, -.28), 1.02, .150, 1, 0), ((.085, .23, -.10), (.34, 1, -.30), .92, .140, 1, 1), ((.150, .19, -.13), (.78, .88, -.35), .84, .132, -1, 1), ((.185, .11, -.15), (1, .46, -.38), .76, .124, 1, 1), ((.190, .02, -.15), (1, .06, -.42), .70, .116, -1, 1), ((.175, -.07, -.13), (1, -.36, -.40), .60, .104, 1, 1), ((.140, -.14, -.09), (.72, -.80, -.30), .50, .090, -1, 1)]: hd(lock((x, y, z), d, l / 1.3, w / 1.3, 'head', 'crown', .17, (0, .16, -.10), (-d[1], d[0], .12) if x else (1, 0, 0), 1, tn), b, key='crown0')
    for (x, y, z), d, l, w, tn, b in [((.06, .20, -.20), (.20, .95, -.75), .88, .125, -1, 1), ((.13, .12, -.24), (.75, .55, -.85), .80, .120, 1, 1), ((.14, -.02, -.24), (.85, .0, -.90), .72, .112, -1, 1)]: hd(lock((x, y, z), d, l / 1.3, w / 1.3, 'head', 'crown', .15, (0, .14, -.12), (-d[1], d[0], .12), 1, tn), b, key='crown1')
    # down the nape and along the back to the tail
    R_ = Sleeve(c, SP[::-1], up=(0, 1, -.001), reach=.8); BK = [((3.78, .60), .84, .13, 'neck3'), ((3.42, .56), .84, .13, 'neck2'), ((3.06, .50), .80, .125, 'neck1'), ((2.78, .34), .72, .115, 'neck'), ((2.66, .08), .62, .10, 'chest'), ((2.62, -.20), .56, .095, 'spine'), ((2.66, -.50), .56, .095, 'hips'), ((2.70, -.82), .60, .10, 'hips')]
    for i, ((y, z), l, w, bn) in enumerate(BK): s = 1 if i % 2 else -1; add(lock((0, y, z), (0, .62 if i < 3 else .72, -1), l, w, bn, 'nape', .15, (0, .20, 0), (0, 1, .5), 1, s), 0, key='nape0'); add(lock((.07, y - .03, z + .04), (.42 if i < 4 else .34, .42, -1), l * .88, w * .92, bn, 'nape', .15, (0, .18, 0), (.2, 1, .4), 1, -s), 1, key='nape1')
    # the tail: a red whip wrapped in pale fire, curling over the back
    Tp = crom(A(*TL), 60); tb = lambda k: f'tl{min(6, int(k / 60 * 7))}'
    for i, k in enumerate(np.linspace(6, 56, 11).astype(int)):
        g = norm(Tp[min(k + 1, 59)] - Tp[k - 1]); o = norm(np.cross((1, 0, 0), g)); big = .62 + .50 * np.sin(np.pi * (k / 60) ** .8); s = 1 if i % 2 else -1
        add(lock(Tp[k] + o * -.05 * 1, g * .62 - o * .85, big, .125 * big + .03, tb(k), 'plume', .16, tuple(g * .30), tuple(g), 1, 1), 0, key='plume0'); add(lock(Tp[k], g * .75 + o * .62, big * .80, .105 * big + .03, tb(k), 'plume', .16, tuple(g * .25), tuple(g), 1, -1), 0, key='plume1')
        i % 2 == 0 and add(lock(Tp[k] + A(.05, 0, 0), g * .9 + A(.55, 0, 0) - o * .25, big * .78, .100 * big + .03, tb(k), 'plume', .15, tuple(g * .25), tuple(np.cross(g, (1, 0, 0))), 1, s), 1, key='plume2')
    e, g = Tp[-1], norm(Tp[-1] - Tp[-4]); o = norm(np.cross((1, 0, 0), g)); [add(lock(e - g * .12, g + o * q, l, w, 'tl6', 'plume', .18, tuple(-o * .25), tuple(o), 1, tn), 0, key='plume0') for q, l, w, tn in [(0, 1.0, .15, 1), (.55, .78, .125, -1), (-.55, .86, .13, 1)]]
    St = Sleeve(c, TL, n=70, reach=.3); [add(tile(St, u, u + .16, 0, 1.15, (.014, .045), 7, 11, tip=2.2, keel=.035, thick=.022, rim=.010, mat='plate', bone=f'tl{min(6, int(u * 7))}', name='tp'), 0, trim=.018, key=f'tp{i % 2}') for i, u in enumerate((.03, .17, .31, .45, .59, .73))]
    return L
if __name__ == '__main__' and '-b' in sys.argv:
    import view; c = body(); H, J = skull(), jaw(); W_ = []; L = parts(c, H, J)
    for q, n in ((c, 0), (H, 1), (J, 1)): V, F_, _ = q.mesh(); W_.append(Part(hw(V) if n else V, F_, None, 'hide'))
    for p in L: q = Part(p.V, p.F, None, p.mat); W_.append(q); p.x.get('both') and W_.append(q.mirror())
    view.PAINT.update(hide=(.42, .03, .04), plate=(.62, .03, .05), gold2=(.85, .45, .08), flame=(.92, .80, .58), bone=(.90, .86, .86), claw=(.03, .03, .04), horn=(.75, .40, .10), eye=(1, .9, .4), tooth=(.95, .95, .9), whisk=(.6, .05, .05)); view.parts(W_, [(.42, -.04), (1.5, .0), (0, .0), (2.5, .15)], '/tmp/k3b.png', at=(0, 2.15, -.3), dist=13, W=470, H=640)
