"""The people of the six lands, dressed again: layered cloth, woven borders, cross-stitch, belts, pouches and beads."""
import sys; sys.path[:0] = ['/home/claude/new9', '/home/claude/base']
from npc import *
from wear import *
from wrap import kasab, drape
import npc as _old
def shell(b, d, off, sub=1, sm=2, hem=.010, src=None, radial=None, pre=0, edge=6):  # as before, with every cut edge drawn smooth
    p = (src or b.body).copy(); f = np.asarray(d(p.f, p) if callable(d) else d, F)
    for _ in range(pre): p = p.clip(f + .035); p = p.subdiv(); f = np.asarray(d(p.f, p), F)
    p.f['e'] = f; p = p.clip(f); rim_smooth(p, edge)
    for _ in range(sub): p = p.subdiv()
    if sm: p.smooth(sm, .5)
    o = np.broadcast_to(np.asarray(off(p.f, p) if callable(off) else off, F), (len(p.v),)); N = p.n
    if radial is not None: r = p.v * [1, 0, 1] - radial(p) * [1, 0, 1]; N = nrm(N * .35 + nrm(r) * .65)
    p.v = (p.v + N * o[:, None]).astype(F); p.n = vb.vnormals(p.v, p.t); p.f['pos'] = p.v.copy(); p.f['nor'] = p.n.copy(); return p.hem(hem) if hem else p
OR = lambda b: Dome(b, (0, b.Q['chest'][1] + .085, -.012), .285)
def sof(f):
    if 'S' in f: return f['S']
    p = f['pos']; t = np.arctan2(p[..., 0], p[..., 2]) * .13
    return np.where(f['isarm'] > .4, np.arctan2(p[..., 1] - 1.28, p[..., 2]) * .055, t) if 'isarm' in f else t
# ---- cross-stitch, one letter a stitch
BM = dict(tree='''.....a.....
....aaa....
...aabaa...
..aabbbaa..
...aabaa...
..aabbbaa..
.aabbbbbaa.
...aabaa...
..aabbbaa..
.aabbbbbaa.
aabbbbbbbaa
.....b.....
....aba....''', star='''...a.....a...
...aa...aa...
...aba.aba...
aaaabbabbaaaa
.aabbbabbbaa.
..aabbabbaa..
...aaaaaaa...
..aabbabbaa..
.aabbbabbbaa.
aaaabbabbaaaa
...aba.aba...
...aa...aa...
...a.....a...''', dia='''....a....
...aba...
..ab.ba..
.ab.a.ba.
ab.aba.ba
.ab.a.ba.
..ab.ba..
...aba...''', zig='''a.......a
ba.....ab
.ba...ab.
..ba.ab..
...bab...
....b....''', wave='''.aaa......
a...aa...a
b.b...aaa.
.b.b......''')
BMA = {k: np.array([[' .ab'.index(c) - 1 for c in l] for l in v.split('\n')]) for k, v in BM.items()}
def emb(bm, y0, st, ca, cb, m=0., where=None, gl=0.):  # a band of stitches that starts y0 from the edge
    B = BMA[bm]
    def g(i, f, e):
        h, w = B.shape; u = np.floor(sof(f) / st).astype(int) % w; v = np.floor((e - y0) / st).astype(int); ok = (v >= 0) & (v < h); k = np.where(ok, B[np.clip(v, 0, h - 1), u], 0)
        if where: k = np.where(where(f, e), k, 0)
        i.put((k == 1) * 1., ca, m, gl); i.put((k == 2) * 1., cb, 0, gl)
    return g
def field(bm, st, ca, cb, where, gap=3, m=0.):  # a whole field of stitches
    B = BMA[bm]
    def g(i, f, e):
        h, w = B.shape; p = f['pos']; u = np.floor((f['S'] if 'S' in f else p[..., 0]) / st).astype(int) % (w + gap); v = np.floor((f['L'] if 'L' in f else p[..., 1]) / st).astype(int) % (h + gap); k = np.where((u < w) & (v < h), B[np.clip(v, 0, h - 1), np.clip(u, 0, w - 1)], 0) * where(f, e); i.put((k == 1) * 1., ca, m); i.put((k == 2) * 1., cb)
    return g
UP = lambda z: (lambda f, e: ~((f['pos'][..., 1] < z.W + .05) & (f['isarm'] < .3)) if 'isarm' in f else np.ones(e.shape, bool))
def kb(w, tr, where=None): return lambda i, f, e: kasab(i, sof(f), np.where(where(f, e), e, 9.) if where else e, w, tr[0], tr[1], tr[2])
def placket(w, tr, y0=-9., y1=9.):  # down the middle of the front
    def g(i, f, e):
        p = f['pos']; y = p[..., 1]; d = np.abs(p[..., 0]) if 'S' not in f or 'U' not in f else np.minimum(f['S'] - f['S'].min(), f['S'].max() - f['S']); ok = (p[..., 2] > 0) & (y > y0) & (y < y1) & ((f['isarm'] < .1) if 'isarm' in f else True); kasab(i, y, np.where(ok & (d < w), w - d, 9.), w, tr[0], tr[1], tr[2])
    return g
def softfold(k=.28, n=9):  # slow folds for hanging cloth
    return lambda i, f, e: (i.dark(ss(.15, 1., -drape(f['U'], f['V'], n, .6)), k), i.grad(ss(.35, 1., drape(f['U'], f['V'], n, .6)) * .22, '#ffffff')) if 'U' in f else None
def stitch(y0, c='#d8b98a', per=.010): return lambda i, f, e: i.put(band(e - y0, .0009) * ((sof(f) / per) % 1 < .6), c)
def under(c, col, lo=.34, hi=.90, boot='#4a3024', bt='#8a6440', btop=.80, off=.009):  # trousers that never push through the robe, and boots
    b = c.b; z = Zones(b); l = legs(z, hi); lg = lambda f, p: np.minimum(l(f, p), (f['leg'] - lo) * .8 if lo else 9); c.add(shell(b, lg, lambda f, p: off + .008 * ss(0, .3, f['leg']) * ss(hi, hi - .15, f['leg']), 0, 2, .005), brush(col, None, [], None, (24, .25, 3)), 'A'); boot9(c, btop, boot, bt); return l
def boot9(c, top, col, trim, off=.010):
    b = c.b; c.add(boots(b, top, off), brush(col, (.5, .08, lum(col, .7)), [(0, .010, trim), (.013, .0145, trim)], both(stitch(.021, lum(col, 1.35)), lambda i, f, e: (i.put(ss(.020, .017, f['pos'][..., 1]), '#1c1210'), i.put(band(f['leg'] - .90, .007, .002), trim), i.put(band(f['leg'] - .955, .004, .002), lum(col, .55)))), (30, .2, 3)), 'A')
    c.add(shell(b, lambda f, p: np.minimum(f['leg'] - top + .005, top + .062 - f['leg']) * .8, off + .014, 0, 1, .006, pre=1), brush(lum(col, 1.22), None, [(0, .0045, trim, .6)], stitch(.010, lum(col, 1.7)), None), (150, 90))
def robe9(c, col, hem, tr, neck=.05, arm=.93, y1=.10, flare=.10, sleeve=.026, loose=.012, up=.012, hemw=.050, cuffw=.034, neckw=.020, pat=None, hpat=None, front=None, pants=None, folds=(11, .013), boot=('#4a3024', '#8a6440')):
    b = c.b; z = Zones(b); W = z.W; ln = under(c, pants or lum(col, .55), boot=boot[0], bt=boot[1]); tp = torso(z, W - .02, neck, 26, up, 9); nop = lambda i, f, e: None
    t = shell(b, lambda f, p: np.minimum(tp(f, p), np.where(f['isarm'] > .03, (arm - f['arm']) * .5, 9)), lambda f, p: loose + (sleeve * ss(.30, .93, f['arm'])) * ss(.3, .6, f['isarm']), 0, 3, .010)
    cuff = lambda f, e: (f['isarm'] > .4) & (f['arm'] > arm - .22); nk = lambda f, e: (f['isarm'] < .4) & (f['pos'][..., 1] > z.CH)
    fr = placket(front, tr, W - .1, z.NK + .02) if front else nop
    c.add(t, brush(col, (z.NK, W, lum(col, .90)), [], both(pat or nop, fr, kb(cuffw, tr, cuff) if cuffw else nop, kb(neckw, tr, nk) if neckw else nop), (24, .20, 5)), 'A'); rad = Rad([b.body, t])
    p, ch = skirt(b, rad, 'g', 6, W - .012, y1 * b.H / 1.7, (.004, flare), folds, 44, 9, 3); c.add(p, brush(col, (W, .1, hem), [], both(pat or nop, softfold(), placket(front, tr) if front else nop, hpat or nop, kb(hemw, tr) if hemw else nop), None), (900, 260), ch=ch)
    return dict(t=t, sk=p, rad=rad, arm=arm, hd=[lambda f, p: np.where(f['isarm'] > .3, -1, tp(f, p) - .012), lambda f, p: ln(f, p) - .02, lambda f, p: np.where(f['isarm'] > .5, np.minimum(f['arm'] - .05, arm - .08 - f['arm']), -1), lambda f, p: f['leg'] - .78])
def tunic9(c, col, tr, pants, boot, arm=.55, y1=None, neck=.05, up=.01, btop=.66, bulk=.014, slit=26, pat=None, hemw=.034, cuffw=.026, neckw=.018, front=None, cuff2=None):
    b = c.b; z = Zones(b); W = z.W; l0 = legs(z, btop + .10); lax = legaxis(b); nop = lambda i, f, e: None
    c.add(shell(b, l0, lambda f, p: .007 + bulk * ss(.08, .3, f['leg']) * ss(btop + .1, btop - .06, f['leg']), 0, 3, .006, radial=lax), brush(pants, (z.TH, z.KN, lum(pants, .82)), [], lambda i, f, e: i.put(band(np.abs(f['pos'][..., 2]), .002, .001) * ss(.1, .2, f['leg']), lum(pants, .7)), (22, .26, 3)), 'A'); boot9(c, btop, boot[0], boot[1], .012)
    tp = torso(z, W - .02, neck, 30, up, 9); t = shell(b, lambda f, p: np.minimum(tp(f, p), np.where(f['isarm'] > .03, (arm - f['arm']) * .5, 9)), lambda f, p: .009 + .010 * ss(.1, arm, f['arm']) * ss(.3, .6, f['isarm']), 0, 2, .008); cuff = lambda f, e: (f['isarm'] > .4) & (f['arm'] > arm - .2); nk = lambda f, e: (f['isarm'] < .4) & (f['pos'][..., 1] > z.CH)
    c.add(t, brush(col, (z.NK, W, lum(col, .88)), [], both(pat or nop, placket(front, tr, W - .1, z.NK + .02) if front else nop, kb(cuffw, tr, cuff) if cuffw else nop, kb(neckw, tr, nk) if neckw else nop), (26, .20, 5)), 'A'); rad = Rad([b.body, t])
    p, ch = skirt(b, rad, 'g', 6, W - .012, y1 or z.TH - .26, (.008, .070), (10, .010), 40, 7, 2, cut=lambda q, v: np.minimum(np.abs(np.abs(q) - 90) - slit * .35 * v, 99) if slit else 99 * np.ones_like(q)); c.add(p, brush(col, (W, z.KN, lum(col, .82)), [], both(pat or nop, softfold(.24, 8), placket(front, tr) if front else nop, kb(hemw, tr) if hemw else nop), None), (800, 180), ch=ch)
    return dict(t=t, sk=p, rad=rad, arm=arm, hd=[lambda f, p: np.where(f['isarm'] > .3, -1, tp(f, p) - .012), lambda f, p: l0(f, p) - .014, lambda f, p: f['leg'] - btop - .04, lambda f, p: np.where(f['isarm'] > .5, np.minimum(f['arm'] - .05, arm - .08 - f['arm']), -1)])
def coat9(c, o, col, hem, tr, y1=.14, op=24, flare=.10, arm=0., off=.026, w=.030, pre='h', hpat=None, back=None, chest=30, pat=None):  # a long robe worn open over the first
    b = c.b; z = Zones(b); W = z.W; nop = lambda i, f, e: None; tp = torso(z, W - .02, .0, 60, .004, 9, opened=lambda y: np.interp(y, [W, z.CH, z.NK], [op, chest, chest + 14])); lim = max(arm, .10)
    t = shell(b, lambda f, p: np.minimum(tp(f, p), np.where(f['isarm'] > .03, (lim - f['arm']) * .5, 9)), lambda f, p: off + .012 * ss(.1, lim, f['arm']) * ss(.3, .6, f['isarm']), 0, 3, .010); ok = lambda f, e: ~((f['pos'][..., 1] < W + .03) & (np.abs(np.arctan2(f['pos'][..., 0], f['pos'][..., 2])) > np.radians(op + 14)))
    c.add(t, brush(col, (z.NK, W, lum(col, .85)), [], both(pat or nop, kb(w, tr, ok)), (26, .20, 4)), 'A2'); rad = Rad([o['t'], o['sk'], t]); p, ch = skirt(b, rad, pre, 6, W - .010, y1 * b.H / 1.7, (.022, flare + .045), (9, .010), 44, 9, 3, cut=lambda q, v: np.abs(q) - op - 6 * v)
    c.add(p, brush(col, (W, .12, hem), [], both(pat or nop, softfold(.30, 7), hpat or nop, kb(w, tr), back or nop), None), (900, 250), ch=ch); o['co'] = p; o['ct'] = t; return p
def capelet(c, col, tr, drop=.10, op=0, flare=.045, off=.020, w=.026, pat=None, arm=.34, up=.02, sm=6, fringe=None):  # a short cape round the shoulders
    b = c.b; z = Zones(b); y0 = z.NK - drop; tp = torso(z, y0, .0, 60, up, 9, opened=(lambda y: np.full(np.shape(y), float(op))) if op else None); g = shell(b, lambda f, p: np.minimum(np.where(f['isarm'] > .3, 9, tp(f, p)), np.where(f['isarm'] > .03, (arm - f['arm']) * .5, 9)), lambda f, p: off + flare * ss(z.NK - .01, y0 - .02, p.v[:, 1]), 0, sm, .012); nop = lambda i, f, e: None
    c.add(g, brush(col, (z.NK, y0 - .1, lum(col, .84)), [], both(pat or nop, kb(w, tr) if w else nop, (lambda i, f, e: i.put(ss(.020, .018, e) * ((sof(f) / .006) % 1 < .55), fringe)) if fringe else nop), (18, .22, 4)), 'A2'); return g
def sash9(c, o, col, st, h=.055, tail=(10, 26), y=None, ln=None, gap=.0, parts=()):  # a knotted sash with a hanging end
    b = c.b; z = Zones(b); y = z.W - .012 if y is None else y; rad = Rad([b.body, o['t'], *parts]); s = belt(b, rad, y, h, .004 + gap, .013); c.add(s, brush(col, None, [], lambda i, f, e: (i.dark(ss(.15, .9, np.sin(f['V'] * 19 + np.sin(f['S'] * 11) * 1.8)), .36), i.put(ss(.10, .06, np.minimum(f['V'], 1 - f['V'])), st, .8)), None), (560, 60))
    if tail:
        p, ch = panel(b, Rad([b.body, o['t'], o['sk'], s, *parts]), 'sh', tail[0], tail[1], y - .01, ln or z.KN + .06, (.014, .035), (1.2, .006), 7, 10, 3, wide=.25, tip=lambda u: -.03 * np.sin(u * np.pi)); c.add(twosided(p), brush(col, None, [], lambda i, f, e: (lambda x, d: (i.put(ss(.005, .004, x), st, .8), i.put(sum(band(d - q, .0016) for q in (.012, .034, .040)), st, .8), i.put(ss(.010, .008, np.abs(d - .023) + np.abs((f['S'] / .022) % 1 - .5) * .022) * (d < .034) * (d > .012), st, .8), i.dark(ss(.2, .9, np.sin(f['U'] * 12 + f['V'] * 3)), .25)))(np.minimum(f['U'], 1 - f['U']) * np.ptp(f['S']), (1 - f['V']) * np.ptp(f['L'])), None), (130, 220), ch=ch)
    o['sash'] = s; return s
def at_(o, parts, y, a, out=.0): r = float(Rad(parts)(y, np.radians(a))) + out; n = np.array([np.sin(np.radians(a)), 0, np.cos(np.radians(a))]); return n * r + [0, y, 0], n
def pouch(c, o, a, y, w=.040, h=.046, col='#7a4a2a', trim='#d9b25a', d=.040, parts=()):
    p, n = at_(o, [o['t'], o['sk'], *parts], y, a, .004); R = [(-w, -h * .8), (-w * .8, -h), (w * .8, -h), (w, -h * .8), (w, h), (-w, h)]; F_ = [(-w * 1.06, -h * .05), (0, -h * .42), (w * 1.06, -h * .05), (w * 1.06, h * 1.06), (-w * 1.06, h * 1.06)]
    c.solid(plate(R, p, 'hips', tuple(n), d), col); c.solid(plate(F_, p + n * d * .55, 'hips', tuple(n), d * .55), lum(col, 1.18)); c.solid(plate(poly_star(8, .010, .7), p + n * (d * 1.12) - [0, h * .12, 0], 'hips', tuple(n), .005), trim, 1.)
def loop(c, parts, w=.085, drop=.10, r=.004, col=GOLD, n=15, bead=None, br=.008, metal=1., up=.0, bone='chest'):  # a necklace that lies on whatever is worn
    b = c.b; NK = b.Q['neck'][1]; V = np.concatenate([p.v for p in parts]); V = V[V[:, 2] > -.02]
    def s(x, y): k = np.hypot(V[:, 0] - x, V[:, 1] - y); k = k < max(.018, k.min() + .004); return V[k, 2].max()
    P = [(x * w, NK - .005 + up - drop * (1 - abs(x)**2.2), 0) for x in np.linspace(-1, 1, n)]; P = [(x, y, s(x, y) + .006) for x, y, _ in P]
    if r: e0, e1 = [[np.array([sg * w * .97, P[i][1] + .012, P[i][2] - .010]), np.array([sg * w * .80, P[i][1] + .030, P[i][2] - .050])] for sg, i in ((-1, 0), (1, -1))]; c.solid(tube([e0[1], e0[0]] + P + [e1[0], e1[1]], r, bone, 5, 32), col, metal)
    if bead: [c.solid(gem(np.array(p) + [0, -br * .6, .004], br, bone, (0, .2, 1), 1.), bead, .3 if bead[0] == '#' else 0) for p in P[2:-2]]
    return np.array(P[n // 2]), P
def coin(c, p, r=.012, col=GOLD, bone='chest', nor=(0, .1, 1)): c.solid(plate(poly_star(6, r, .92), p, bone, nor, .004), col, 1.)
def apron9(c, o, col, hem, tr, a=46, y0=None, y1=None, w=.030, pat=None, root='hips', gap=(.018, .085), name='ap', parts=(), nu=14):
    b = c.b; z = Zones(b); p, ch = panel(b, Rad([o['t'], o['sk'], *parts]), name, -a, a, z.W - .004 if y0 is None else y0, y1 or z.KN + .02, gap, (1.4, .007), nu, 11, 3, root=root); nop = lambda i, f, e: None
    def pt(i, f, e): x = np.minimum(f['U'], 1 - f['U']) * np.ptp(f['S']); d = (1 - f['V']) * np.ptp(f['L']); (pat or nop)(i, f, np.minimum(x, d)); kasab(i, np.where(d < x, f['S'], f['L']), np.minimum(x, d), w, tr[0], tr[1], tr[2]) if w else None
    q = twosided(p); c.add(q, lined(brush(col, (z.W, z.KN, hem), [], pt, None), lum(col, .7)), (330, 260), ch=ch, par=root); return p
def bracer(c, a0, a1, col, trim, off=.010, metal=0.):
    for s in (-1, 1): c.add(shell(c.b, arms(a0, a1, s), lambda f, p: off + .006 * ss(a0 + .1, a0, f['arm']), 0, 1, .007), brush(col, None, [(0, .006, trim, .8), (.010, .0115, trim, .8)], both(stitch(.018, lum(col, 1.4)), lambda i, f, e: i.dark(ss(.4, .9, np.sin(f['arm'] * 90)) , .16)), (30, .18, 2), None, metal), (150, 120))
def plates(c, col, trim, k=3, off=.040, big=1.):  # a layered shoulder
    b = c.b; Q = b.Q
    def pt(f, sh): i = Ink(col, sh); i.m[:] = .85; e = f['e']; i.grad(ss(0, 1., f['V']) * .5, lum(col, .55)); i.grad(ss(.3, .0, f['V']) * .3, lum(col, 1.6)); i.put(ss(.0072, .0060, e) + band(e - .0112, .0009), trim, 1.); return i
    for s, k_ in ((1, 'L'), (-1, 'R')):
        L = Limb(b, Q['ar' + k_], Q['fo' + k_], (0, 1, 0)); R = float(L.rad(np.array(.02), np.array(0.))) + off; X, V = np.meshgrid(np.linspace(-1, 1, 15), np.linspace(0, 1, 8)); q = np.radians(76) * X; a0 = -36 + 22 * np.abs(X)**1.6; e = 34 + 12 * (1 - np.abs(X)) - 5; T = np.radians(a0 + (e - a0) * V); P = L.A + L.o * .004 + L.d[None, None] * (np.sin(T) * R)[..., None] + (L.o[None, None] * np.cos(q)[..., None] + L.f[None, None] * np.sin(q)[..., None]) * (np.cos(T) * R)[..., None]
        armor(c, grid(P, {'ar' + k_: .35, 'cl' + k_: .65}, L.A), pt, (170, 120), (trim, 1.), .006)
        for j in range(k): armor(c, L.plate(.050 + .046 * j, .118 + .046 * j, 74 - 4 * j, off - .014 - .007 * j, {'ar' + k_: .75 + .1 * j, 'cl' + k_: .25 - .1 * j}, 13, 5, (.010, .010), .003, lambda x: .018 * np.abs(x)**1.5, lambda x: .028 * (1 - np.abs(x)) - .013), pt, (150, 64), (trim, 1.), .005)
def cuirass(c, col, trim, emblem, ec, low=.10, off=.017):
    b = c.b; z = Zones(b); g = shell(b, torso(z, z.CH - low, .055, 50, -.018, .02), off, 0, 3, .010, pre=1)
    def ex(i, f, e): p = f['pos']; ln, st = star8(np.arctan2(p[..., 0], p[..., 2]) * .15, p[..., 1], .030, .06); i.put(ln * ss(.022, .025, e) * .35, lum(col, .55), .8); s8 = starN(p[..., 0], p[..., 1] - z.CH - .045, .052, 8, .55); k = p[..., 2] > 0; i.put(ss(.0012, -.0012, s8) * k, ec, .3); i.put(ss(.0010, -.0010, np.abs(s8) - .0022) * k, trim, 1.); i.put(ss(.0010, -.0010, starN(p[..., 0], p[..., 1] - z.CH - .045, .026, 4, .3)) * k, emblem, .2, .5); i.put(band(np.abs(p[..., 0]) - .085 - .3 * (p[..., 1] - z.CH), .0012) * k, trim, 1.)
    c.add(g, brush(col, (z.NK, z.CH - low, lum(col, .7)), [(0, .0075, trim, 1.), (.011, .0128, trim, 1.)], None, (20, .18, 4), ex, .85), 'A2'); return g
def shawl_hijab(c, col, tr, pat=None, drape_=.08, under_=None, ripple=.14, w=.010):  # a scarf with fewer, softer folds
    b = c.b; z = Zones(b); nop = lambda i, f, e: None
    if under_: c.add(N_shell(b, lambda a, el, v: np.minimum(el - np.interp(a, [0, 40, 62, 76, 95, 180], [34, 24, 0, -30, -50, -60]), 200), .010, 3), brush(under_, None, [], None, None), (160, 130), par='head')
    sw = lambda i, f, e: i.dark(ss(.25, .95, np.sin((f['el'] + .35 * np.abs(f['az'])) * .16 + 1.6 * np.sin(f['az'] * .045))) , ripple) if 'el' in f else None
    c.add(N_shell(b, lambda a, el, v: el - np.interp(a, [0, 40, 62, 76, 95, 180], [40, 28, 2, -44, -74, -84]), lambda a, el, v: .020 + .010 * ss(70, 170, a), 6, 1), brush(col, None, [(0, .004, tr), (.006, .0075, tr)], both(pat or nop, sw), None), (340, 260), par='head')
    co = shell(b, lambda f, p: np.minimum.reduce([p.v[:, 1] - (z.NK - drape_ - .04 * np.cos(np.radians(az(p.v)))), z.NK + .070 - p.v[:, 1], np.where(f['isarm'] > .03, (.10 - f['arm']) * .5, 9)]), lambda f, p: .024 + .014 * ss(z.NK - .1, z.NK + .03, p.v[:, 1]), 0, 7, .012); c.add(co, brush(col, None, [(0, .005, tr), (.0075, .009, tr)], both(pat or nop, lambda i, f, e: i.dark(ss(.3, .95, np.sin(f['pos'][..., 1] * 95 + 22 * np.abs(f['pos'][..., 0]) + 1.6 * nz(f['pos'], 9, 1))), ripple * 1.3)), None), (420, 240)); return co
def N_shell(*a, **k): return head_shell(*a, **k)
def flower(c, s=.040, r=.010, n=6): return lambda i, f, e: (i.put(ss(.0010, -.0010, starN((f['pos'][..., 0] + .5 * s * (np.floor(f['pos'][..., 1] / s) % 2)) % s - s / 2, f['pos'][..., 1] % s - s / 2, r, n, .5)), c), i.put(ss(.0008, -.0008, np.hypot((f['pos'][..., 0] + .5 * s * (np.floor(f['pos'][..., 1] / s) % 2)) % s - s / 2, f['pos'][..., 1] % s - s / 2) - r * .28), '#fff4d8'))
hd_ = lambda c: (lambda q: (np.asarray(q) - vb.J0['head']) * c.b.M['head'][0, 0] + c.b.Q['head'])
def headband(c, col, tr, y=12, w=9): c.add(head_shell(c.b, lambda a, el, v: np.minimum(el - (y - a * .05), y + w - a * .05 - el) , .022, 3), brush(col, None, [(0, .003, tr)], None, None), (260, 60), par='head')
F1 = lambda **k: k
# ---- the night of meteors, worn by everyone: deeper cloth, a band of glowing stars above each hem, a star on the breast
def _deep(col, k=.38):
    import colorsys; r, g, b_ = [int(col[i:i + 2], 16) / 255 for i in (1, 3, 5)]; h, l, s_ = colorsys.rgb_to_hls(r, g, b_)
    if l > .78: return col  # the whites stay white
    s_ = min(1, s_ * (1 + k)); l = l * .90; r, g, b_ = colorsys.hls_to_rgb(h, l, s_); return '#%02x%02x%02x' % (int(r * 255), int(g * 255), int(b_ * 255))
def _night(i, f, e):
    u = sof(f) % .074 - .037; v = e - .074; i.put(ss(.0012, -.0012, starN(u, v, .0125, 4, .22)), '#ffe39a', .5, .55); i.put(band(e - .096, .0011), '#ffe39a', .6, .35); i.put(ss(.0010, -.0010, np.hypot(sof(f) % .074 - .0005, v) - .0028), '#9fe8ff', .2, .8)
def _sign(c, o):
    b = c.b; z = Zones(b); p, n = at_(o, [o['t']], z.CH - .005, 0, .030)
    c.solid(plate(poly_star(8, .030, .46), p, 'chest', tuple(n), .006), '#e8bc54', 1.); c.solid(gem(p + n * .007, .0085, 'chest', tuple(n), 1.), '#8fefff', .2)
_robe, _tunic, _coat = robe9, tunic9, coat9
def robe9(c, col, hem, tr, *a, **k):
    k['hpat'] = both(k.get('hpat') or (lambda i, f, e: None), _night); o = _robe(c, _deep(col), _deep(hem), tr, *a, **k); _sign(c, o); return o
def tunic9(c, col, tr, *a, **k):
    o = _tunic(c, _deep(col), tr, *a, **k); _sign(c, o); return o
def coat9(c, o, col, hem, tr, *a, **k):
    k['hpat'] = both(k.get('hpat') or (lambda i, f, e: None), _night); return _coat(c, o, _deep(col), _deep(hem), tr, *a, **k)
# ---- who wears what
def zahra():
    c = base('zahra', 'female', F1(skin='#b57c56', eye=[eye('brown')], bl=.2, pupil='round'), leg=.98, hip=1.10, waist=1.18, depth=1.12); tr = ('#2e1846', '#e8b83c', '#d8463c'); z = Zones(c.b)
    q = lambda f, e: (np.abs(f['pos'][..., 0]) < .085) & (f['pos'][..., 2] > 0) & (f['pos'][..., 1] > z.CH - .12) & (f['isarm'] < .3) if 'isarm' in f else np.zeros(e.shape, bool)
    o = robe9(c, '#6f3a8c', '#3f2160', tr, .04, .92, .07, .11, pat=field('star', .0034, '#e8b83c', '#d8463c', q), hpat=emb('tree', .056, .0052, '#e8b83c', '#d8463c'), hemw=.050, front=.030)
    apron9(c, o, '#f2e6cc', '#dcc49a', ('#b8522e', '#f0d080', '#6f3a8c'), 40, y1=z.KN + .04, w=.028, pat=emb('dia', .032, .0044, '#b8522e', '#2f7f6c')); sash9(c, o, '#b8522e', '#f0d080', .034, None, parts=(o['sk'],))
    co = shawl_hijab(c, '#e6b84a', '#b8522e', flower('#c8602e', .046, .010), .06, '#f6ead0'); cp = capelet(c, '#c86a48', ('#8a3a2c', '#f0d080', '#f6ead0'), .17, 34, .050, .030, .024, pat=lambda i, f, e: (i.put(band((f['pos'][..., 1] % .034) - .017, .0022), '#f0c890'), i.put(((np.floor(sof(f) / .006) + np.floor(f['pos'][..., 1] / .006)) % 2) * .16, '#6a2a20')), fringe='#f6ead0'); loop(c, [o['t'], co, cp], .075, .17, .0024, '#5a3626', 19, '#8a5a34', .0075, .0); return c, H_none(), o['hd'], '#c9c0ba'
def rayhana():
    c = base('rayhana', 'female', F1(skin='#a86c48', eye=[eye('green')], kohl='#241420')); z = Zones(c.b); tr = ('#7a2f1e', '#f0b63c', '#59c8c0'); o = robe9(c, '#1f7078', '#124650', tr, .09, .90, .06, .12, pat=khatam('#3a9aa0', None, .045, 0, .7, lambda f, e: e > .03), hpat=emb('star', .056, .0048, '#f0b63c', '#e07a30'))
    coat9(c, o, '#24324a', '#141c30', ('#c4522e', '#f0b63c', '#f6e4b8'), .20, 26, .11, .42, .028, .030, hpat=emb('zig', .036, .0056, '#f0b63c', '#c4522e')); sash9(c, o, '#c4522e', GOLD, .056, (10, 27), parts=(o['ct'],)); shawl_hijab(c, '#e07a30', GOLD, None, .05, '#2a1a2a', .16); hp = hd_(c); [c.solid(plate(poly_star(12, .010, .9), hp(on(a, 33 - abs(a) * .28, .036)), 'head', on(a, 30, .1) - on(a, 30, 0), .003), GOLD, 1.) for a in range(-54, 55, 12)]
    _, P = loop(c, [o['t'], o['ct']], .075, .19, .0026, GOLD, 17); [coin(c, np.array(p) + [0, -.010, .003], .011) for p in P[3:-3]]; pouch(c, o, 62, z.W - .085, .036, .042, '#8a4a2a', GOLD, parts=(o['co'],)); return c, H_none(), o['hd'], '#2a1814'
def sokoon():
    c = base('sokoon', 'female', F1(skin='#d2a582', eye=[eye('grey')]), leg=1.04, waist=1.06); z = Zones(c.b); tr = ('#e8edf4', '#dcc07a', '#5a78b8'); o = robe9(c, '#3d5580', '#22304e', tr, .02, .97, .05, .13, .050, up=.02, hpat=emb('star', .060, .0050, '#dcc07a', '#e8edf4'), hemw=.046)
    sash9(c, o, '#dcc88e', '#8a7440', .030, None); st = lambda i, f, e: (i.put(ss(.0010, -.0010, starN(f['S'], (f['L'] % .12) - .06, .020, 8, .5)), '#dcc07a', 1.), i.put(ss(.0008, -.0008, starN(f['S'], (f['L'] % .12) - .06, .009, 4, .3)), '#5a78b8'))
    for a, n in ((-22, 'sa'), (22, 'sb')): p, ch = panel(c.b, Rad([o['t'], o['sk'], o['sash']]), n, a - 9, a + 9, z.CH + .12, z.KN - .06, (.020, .115), (.7, .004), 7, 13, 4, root='chest'); c.add(twosided(p), lined(brush('#eef2f8', None, [], lambda i, f, e: (lambda x, d: (i.put(ss(.005, .004, np.minimum(x, d)), '#dcc07a', 1.), i.put(band(np.minimum(x, d) - .0085, .0008), '#dcc07a', 1.), st(i, f, e)))(np.minimum(f['U'], 1 - f['U']) * np.ptp(f['S']), (1 - f['V']) * np.ptp(f['L'])), None), '#c8d2e4'), (110, 400), ch=ch, par='chest')
    co = shawl_hijab(c, '#eef2f8', '#dcc07a', None, .07, '#ffffff', .12); p, ch = cape(c.b, 'k', z.NK - .02, .10, .15, .32, c.b.Q['chest'][2] - .13, -.34, 3, 4, 13, 12, (3, .016), .05); c.add(p, lined(brush('#2c3f63', (z.NK, .1, '#1a2640'), [(0, .010, '#dcc07a')], both(stars('#ffffff', 46, 3, .5), softfold(.25, 4)), None), '#e8edf4'), (380, 330), ch=ch, par='chest'); hp = hd_(c); [c.solid(plate(poly_star(8, .012 if a else .020, .5), hp(on(a, 38 - abs(a) * .2, .040)), 'head', on(a, 36, .1) - on(a, 36, 0), .004), '#dcc07a', 1.) for a in range(-48, 49, 16)]; loop(c, [o['t'], co], .07, .16, .0022, '#8a7440', 17, '#5a78b8', .0065, .4); return c, H_none(), o['hd'], '#d0ccd0'
def omran():
    c = base('omran', 'male', F1(skin='#9c6442', eye=[eye('brown')])); z = Zones(c.b); tr = ('#1f5a66', '#e8b84c', '#c4522e'); o = robe9(c, '#efe6d2', '#d6c6a2', tr, .07, .90, .08, .09, hemw=.036, cuffw=.024, front=.018, pants='#cdbd9a'); coat9(c, o, '#2a7f8c', '#14444e', ('#1a3a44', '#e8b84c', '#c4522e'), .12, 26, .12, .60, .026, .032, hpat=emb('dia', .036, .0054, '#e8b84c', '#efe6d2')); sash9(c, o, '#b8482e', '#f0d9a0', .050, (6, 24)); turban(c, '#f6efe0', '#2a8a98', '#59f0dc')
    p, n = at_(o, [o['co']], z.W - .11, -58, .010); c.solid(ring(p, .022, .003, 'hips', tuple(n), 16, 5), GOLD, 1.); [c.solid(plate([(-.004, 0), (.004, 0), (.004, -.055), (.014, -.055), (.014, -.066), (-.004, -.066)], p + [0, -.018, 0] + np.cross(n, [0, 1, 0]) * q, 'hips', tuple(n), .004), '#b8902f' if q else '#c9c4b8', 1.) for q in (-.012, 0, .012)]; return c, H_none(), o['hd'], '#241812'
def misbah():
    c = base('misbah', 'male', F1(skin='#8a5638', eye=[eye('amber')]), sh=1.26, waist=.98, leg=1.18); z = Zones(c.b); tr = ('#6f2a48', '#e8b45a', '#3a8a90'); pt = lambda i, f, e: [i.put((np.maximum(np.abs(sof(f) - a) / .034, np.abs(f['pos'][..., 1] - y) / .030) < 1) * 1., co) or i.put(band(np.maximum(np.abs(sof(f) - a) / .034, np.abs(f['pos'][..., 1] - y) / .030) - .88, .05, .02) * ((sof(f) / .007 + f['pos'][..., 1] / .007) % 1 < .55), '#f6e4b8') for a, y, co in ((.10, .42, '#3a6a78'), (.62, .30, '#6f2a48'), (.98, .52, '#c8a03c'))] if 'S' in f else None
    o = robe9(c, '#d98548', '#a4582c', tr, .07, .74, .18, .08, pat=both(stripes('#c26c34', 16, .16, 'U'), pt), hemw=.030, cuffw=.026); coat9(c, o, '#6f2a48', '#48182e', ('#3a1426', '#e8b45a', '#d98548'), .44, 34, .06, 0., .024, .022); sash9(c, o, '#3a6a78', '#e8d9b0', .050, (-26, -10)); turban(c, '#7a2f52', '#e8b45a', '#ffd98a'); b = c.b; q = b.Q['chest']
    c.solid(blob(b, (0, q[1] + .03, q[2] - .245), (.115, .155, .10), 'chest', 16, 10, .06), '#8a5230'); c.solid(tube([(0, q[1] + .16, q[2] - .245), (0, q[1] + .235, q[2] - .245)], .032, 'chest', 10, 4), '#6a3c22'); c.solid(ring((0, q[1] + .235, q[2] - .245), .034, .009, 'chest', (0, 1, 0), 14, 6), GOLD2, .8); [c.solid(tube([(s * .085, q[1] + .13, q[2] - .175), (s * .118, b.Q['neck'][1] - .010, -.02), (s * .100, q[1] + .06, q[2] + .130), (s * .125, q[1] - .08, q[2] + .02)], .010, 'chest', 6, 12), '#4a2c1c') for s in (-1, 1)]
    for a in (48, 64, 80): p, n = at_(o, [o['t'], o['sk'], o['co']], z.W - .075, a, .018); c.solid(ring(p, .020, .004, 'hips', (0, 1, 0), 14, 5), GOLD2, .9); c.solid(tube([p + [0, .002, 0], p - [0, .042, 0]], .017, 'hips', 8, 4, .25), '#c98a3c', .9)
    return c, H_none(), o['hd'], '#2a1a14'
def yam():
    c = base('yam', 'male', F1(skin='#92593c', eye=[eye('blue')]), sh=1.52, waist=1.26, depth=1.18); z = Zones(c.b); tr = ('#1d4a78', '#f0d9a0', '#e06a4c'); o = tunic9(c, '#f4f1e6', tr, '#d8c8a0', ('#5a3a28', '#c9a24b'), .62, z.TH - .20, .13, btop=.72, pat=lambda i, f, e: i.put(((f['pos'][..., 1] / .034) % 1 < .42) * 1., '#4a8cc0'), hemw=0, cuffw=.020, neckw=0); coat9(c, o, '#2f6f9f', '#173f63', ('#1d3a58', '#f0d9a0', '#e06a4c'), .44, 34, .07, .30, .024, .024, hpat=emb('wave', .030, .0062, '#f0d9a0', '#7fc8e8')); s = belt(c.b, Rad([o['t'], c.b.body]), z.W - .012, .060, .006, .014); c.add(s, brush('#b04a34', None, [], lambda i, f, e: (i.dark(ss(.15, .9, np.sin(f['V'] * 19 + np.sin(f['S'] * 11) * 1.8)), .36), i.put(ss(.10, .06, np.minimum(f['V'], 1 - f['V'])), '#f0d9a0')), None), (560, 60)); o['sash'] = s
    b = c.b; [c.solid(tube([(np.sin(a) * .150, z.W - .012 + .012 * np.sin(a * 3 + k), np.cos(a) * .125) for a in np.linspace(-3.14, 3.14, 17)], .0065, 'hips', 6, 40), '#c9a870') for k in (0, 2)] if 0 else None; turban(c, '#fbfbf6', '#3a80b4', '#59c8e8'); m, _ = loop(c, [o['t'], o['ct']], .060, .15, .0030, '#c9a870', 15, metal=0.); m = m + [0, -.026, .006]; c.solid(tube([m + [0, .022, 0], m - [0, .030, 0]], .0036, 'chest', 6, 4), GOLD, 1.); c.solid(tube([m + [-.026, -.012, 0], m + [-.016, -.030, 0], m + [0, -.034, 0], m + [.016, -.030, 0], m + [.026, -.012, 0]], .0036, 'chest', 6, 14), GOLD, 1.); c.solid(ring(m + [0, .028, 0], .008, .0026, 'chest', (0, 0, 1), 12, 5), GOLD, 1.); pouch(c, o, -66, z.W - .085, .036, .040, '#6a4228', parts=(o['co'],)); return c, H_none(), o['hd'], '#efeae0'
def borai():
    c = base('borai', 'male', F1(skin='#8a583c', eye=[eye('amber')]), sh=1.80, hip=1.02, waist=1.46, depth=1.32, thick=(1.70, 1.66, 1.36, 1.32), neck=1.56, hand=1.16, musc=1.6, torso=1.16); z = Zones(c.b); tr = ('#3a1c16', '#e0903c', '#f0d080'); o = tunic9(c, '#7a3428', tr, '#3c342f', ('#4a3022', '#c98a3c'), .14, z.TH - .16, .10, btop=.62, cuffw=.018, hemw=.030); lea = lambda i, f, e: (i.put(ss(.45, .7, nz(f['pos'], 22, 8)) * .35, '#3a241a'), stitch(.030, '#e0b070')(i, f, e), [i.put(ss(.0050, .0038, np.hypot(f['S'] - a, f['L'] - l)), '#c98a3c', 1.) for a in (-.12, .12) for l in (.05, .10, .30, .36)])
    p = apron9(c, o, '#8a5a34', '#4a2e1c', ('#4a2c1a', '#c98a3c', '#e0b070'), 52, z.CH + .09, z.KN - .02, .022, lea, 'chest', (.018, .090)); s = belt(c.b, Rad([o['t'], p]), z.W - .012, .062, .016, .012); c.add(s, brush('#3a241a', None, [], lambda i, f, e: (i.put(ss(.14, .09, np.minimum(f['V'], 1 - f['V'])), '#c98a3c', .8), i.put(ss(.0050, .0038, np.hypot((f['S'] % .05) - .025, f['H'])), '#c98a3c', 1.)), None), (520, 46)); zf = float(Rad([s])(z.W - .012, 0)); c.solid(plate(poly_star(8, .042, .74), (0, z.W - .012, zf + .002), 'hips', d=.010), GOLD, 1.); bracer(c, .58, .98, '#4a3022', '#c98a3c', .011)
    q = c.b.Q; [c.solid(tube([(sg * .105, z.CH + .085, q['chest'][2] + .165), (sg * .120, q['neck'][1] - .012, .055), (sg * .105, q['neck'][1] + .000, -.045), (-sg * .02, z.CH + .02, -.150)], .013, 'chest', 6, 14), '#4a2c1a') for sg in (-1, 1)]; capelet(c, '#b8432e', ('#7a2418', '#f0d080', '#f0d080'), .055, 0, .010, .020, .014, arm=.03, up=.035)
    h_, n = at_(o, [o['t'], o['sk'], p, s], z.W - .05, -84, .016); c.solid(tube([h_ + [0, .06, 0], h_ - [0, .25, -.02]], .014, 'hips', 8, 4), '#8a5a34'); c.solid(plate([(-.066, -.030), (.066, -.030), (.066, .030), (-.066, .030)], h_ + [0, .080, 0] + n * .010, 'hips', tuple(n), .050), '#9aa4b2', .9); return c, H_none(), o['hd'], '#6a5a50'
def salem():
    c = base('salem', 'male', F1(skin='#a86c48', eye=[eye('amber')]), sh=1.40, waist=1.08); z = Zones(c.b); tr = ('#7a3a20', '#e8b85a', '#f6e4b8'); o = tunic9(c, '#f0e4c8', tr, '#5a4634', ('#6a4228', '#c9a24b'), .56, z.TH - .16, .10, btop=.62, cuffw=.022, hemw=.026, neckw=.014, front=.014); coat9(c, o, '#5c7a3e', '#3a5026', ('#3a4a22', '#e8b85a', '#f6e4b8'), .52, 32, .05, 0., .024, .022, hpat=emb('tree', .026, .0042, '#e8b85a', '#f6e4b8')); sash9(c, o, '#b0522e', '#f0d9a0', .050, (8, 24)); pouch(c, o, 60, z.W - .085, .038, .046, '#7a4a2a', parts=(o['co'],)); bracer(c, .72, .97, '#6a4228', '#c9a24b', .008)
    h_, n = at_(o, [o['t'], o['sk'], o['co']], z.W - .05, -74, .014); c.solid(tube([h_ + [0, .05, 0], h_ - [0, .20, -.01]], .010, 'hips', 8, 4), '#b08050'); c.solid(plate([(-.044, -.018), (.044, -.018), (.044, .018), (-.044, .018)], h_ + [0, .062, 0] + n * .006, 'hips', tuple(n), .032), '#8e97a3', .9); headband(c, '#b0522e', '#f0d9a0', 20, 9); return c, H_none(), o['hd'], '#4a2a1e'
def hind():
    c = base('hind', 'kid', F1(skin='#c48a62', eye=[eye('amber')], pupil='star')); z = Zones(c.b); tr = ('#c8482e', '#fff0c0', '#2f8f8c'); st = lambda i, f, e: i.put(ss(.0012, -.0012, star4(sof(f) % .070 - .035, (f['L'] if 'L' in f else f['pos'][..., 1]) % .070 - .035, .018, .2)), '#fff4d0'); o = robe9(c, '#f2b73a', '#e08a2c', tr, .04, .56, .34, .12, pat=st, hpat=emb('zig', .044, .0072, '#c8482e', '#2f8f8c'), hemw=.040, cuffw=.030, neckw=.020, pants='#e8dcc4', folds=(9, .016), boot=('#8a4a2a', '#f0c060'))
    coat9(c, o, '#d95a3c', '#b8402c', ('#a83424', '#fff0c0', '#2f8f8c'), .60, 34, .06, 0., .020, .022); sash9(c, o, '#2f8f8c', '#fff0c0', .040, (8, 26)); pouch(c, o, 58, z.W - .080, .034, .036, '#8a4a2a', '#fff0c0', parts=(o['co'],)); hp = hd_(c); [c.solid(plate(poly_star(4, .024, .5), hp(np.array([s * .092, 1.652, -.040])), 'head', (s, .3, .5), .010), '#ffd35c', 0, .3) for s in (-1, 1)]; loop(c, [o['t'], o['ct']], .060, .085, .0020, '#fff0c0', 13, '#2f8f8c', .008, .1); return c, H_none(), o['hd'], '#4a2a1e'
def sabr():
    c = base('sabr', 'female', F1(skin='#bd8560', eye=[eye('red')]), leg=1.13); z = Zones(c.b); tr = ('#6a1a26', '#f0c060', '#f4e6c4'); o = tunic9(c, '#c23a48', tr, '#5a4634', ('#6a4228', '#f0c060'), .62, z.TH - .20, .05, pat=khatam('#d86068', None, .045, 0, .6, lambda f, e: e > .02), front=.020, btop=.60); p = apron9(c, o, '#f4e6c4', '#e0c890', ('#c23a48', '#f0c060', '#2f8f8c'), 17, y1=z.KN + .06, w=.020, nu=8, pat=emb('zig', .024, .0050, '#c23a48', '#f0c060')); bb(c, z.W - .016, .046, '#4a2c1c', GOLD, Rad([o['t'], c.b.body, p]), .004); q = c.b.Q
    c.solid(tube([(.092, q['neck'][1] - .070, .070), (.052, q['chest'][1] + .062, q['chest'][2] + .158), (0, q['chest'][1] + .02, q['chest'][2] + .140), (-.150, z.W + .02, .090)], .011, 'chest', 6, 12), '#6a4228'); pouch(c, o, -74, z.W - .11, .062, .052, '#8a5a34', GOLD, .050); capelet(c, '#f4e6c4', ('#c23a48', '#f0c060', '#2f8f8c'), .070, 0, .014, .022, .016, arm=.05, up=.045)
    for a, n in ((-.045, 'va'), (.045, 'vb')): g, ch = cape(c.b, n, z.NK - .005, .74, .030, .055, q['chest'][2] - .115, -.36, 1, 5, 6, 12, (1.2, .010), .0); g.v = g.v + np.array([a, 0, 0], g.v.dtype); ch = {k: v + [a, 0, 0] for k, v in ch.items()}; c.add(g, lined(brush('#f4e6c4', (z.NK, .74, '#e8b85a'), [], lambda i, f, e: (lambda d: (i.put(sum(band(d - k, .004) for k in (.020, .040, .060)), '#c23a48'), i.dark(ss(.2, .9, np.sin(f['U'] * 9)), .2)))((1 - f['V']) * np.ptp(f['L'])), None), '#e8d4a4'), (70, 260), ch=ch, par='chest')
    bracer(c, .70, 1.0, '#6a4228', '#f0c060', .007); return c, H_none(), o['hd'], '#4a261e'
def manar():
    c = base('manar', 'female', F1(skin='#d6a480', eye=[eye('violet')]), leg=1.12); z = Zones(c.b); tr = ('#3f6fa8', '#f4d98a', '#f29ab0'); o = robe9(c, '#f7f4ee', '#a8d4ec', tr, .08, .84, .05, .14, .040, hpat=both(emb('wave', .056, .0085, '#f29ab0', '#ffffff'), emb('wave', .100, .0085, '#7fb8dc', '#ffffff')), hemw=.044, cuffw=.034, neckw=.022, front=None); p = apron9(c, o, '#df7a92', '#b8506e', ('#7a2f4c', '#f4d98a', '#ffffff'), 24, y1=z.KN - .06, w=.024, nu=9, pat=emb('star', .030, .0046, '#f4d98a', '#ffffff')); sash9(c, o, '#df7a92', GOLD, .046, None, parts=(p,))
    q = c.b.Q; g, ch = cape(c.b, 'k', z.NK - .02, .62, .14, .30, q['chest'][2] - .125, -.30, 3, 4, 13, 12, (3, .016), .05); c.add(g, lined(brush('#8cc8e8', (z.NK, .62, '#3f6fa8'), [(0, .008, '#f4d98a', .9)], both(emb('wave', .012, .0085, '#ffffff', '#f29ab0'), softfold(.2, 4)), None), '#eaf6fc'), (330, 260), ch=ch, par='chest'); capelet(c, '#eaf6fc', ('#3f6fa8', '#f4d98a', '#f29ab0'), .085, 30, .026, .020, .022, arm=.16, up=.010); m, _ = loop(c, [o['t']], .062, .115, .0028, GOLD, 13); c.solid(ring(m + [0, -.020, .008], .020, .0042, 'chest', (0, .15, 1), 20, 6), GOLD, 1.); c.solid(gem(m + [0, -.020, .008], .015, 'chest', h=1.), '#ffe8a8', 0, 1.); return c, H_none(), o['hd'], '#c98a5e'
def luli():
    c = base('luli', 'female', F1(skin='#c68f68', eye=[eye('blue')]), leg=1.02); z = Zones(c.b); tr = ('#b84a70', '#fff2f4', '#59d8e8'); o = tunic9(c, '#f2a2b6', tr, '#5b89a8', ('#8a5a44', '#f0d080'), .44, z.TH - .14, .06, btop=.58, pat=flower('#fbd0da', .050, .011)); GL = ((-.10, .16, '#ffd35c'), (.09, .22, '#ff6a92'), (-.02, .30, '#8a7af8'), (.11, .10, '#59f0dc'), (-.12, .34, '#8ce070'), (.02, .13, '#ff9a4c'))
    p = apron9(c, o, '#a87450', '#7a4e34', ('#6a4028', '#f0d080', '#59d8e8'), 44, z.CH + .05, z.KN + .03, .020, lambda i, f, e: (stitch(.028, '#f0d8b0')(i, f, e), [(lambda d: (i.put(ss(.0010, -.0010, d), co, .2, .55), i.put(ss(.0010, -.0010, np.abs(d) - .0016), '#4a3020')))(np.abs((f['S'] - x) * .8 + (f['L'] - l) * .6) + np.abs((f['L'] - l) * .9 - (f['S'] - x) * .5) - .026) for x, l, co in GL]), 'chest', (.022, .088)); s = belt(c.b, Rad([o['t'], p]), z.W - .012, .040, .016, .011); c.add(s, brush('#6a4028', None, [], lambda i, f, e: i.put(ss(.14, .09, np.minimum(f['V'], 1 - f['V'])), '#f0d080', .8), None), (460, 40)); q = c.b.Q; [c.solid(tube([(sg * .085, z.CH + .045, q['chest'][2] + .125), (sg * .085, q['neck'][1] - .018, .040), (sg * .080, q['neck'][1] - .012, -.045)], .009, 'chest', 6, 10), '#6a4028') for sg in (-1, 1)]
    bracer(c, .56, 1.02, '#8a5a3c', '#f0d080', .010); pouch(c, o, 70, z.W - .08, .034, .040, '#7a4e34', '#59d8e8', parts=(p,)); hp = hd_(c); [(c.solid(ring(hp(on(a, 30, .034)), .024, .0065, 'head', on(a, 30, .1) - on(a, 30, 0), 18, 6), GOLD2, .9), c.solid(blob(c.b, hp(on(a, 30, .032)), (.022, .022, .010), 'head', 12, 6), '#8ce8ff', .2, .25)) for a in (-15, 15)]; c.solid(tube([hp(on(a, 30 - abs(a) * .22, .028)) for a in range(-150, 151, 25)], .008, 'head', 6, 28), '#5a3a2c'); return c, H_none(), o['hd'], '#e2809c'
def aida():
    c = base('aida', 'female', F1(skin='#b67a54', eye=[eye('amber')]), leg=1.18, torso=1.06, sh=1.14, arm=1.08); z = Zones(c.b); tr = ('#4a1018', '#f0c050', '#f4e6c4'); o = tunic9(c, '#9c2634', tr, '#2a2430', ('#2e2230', '#f0c050'), .95, z.KN - .04, .02, up=.035, btop=.52, bulk=.003, front=.022, hemw=.040); g = cuirass(c, '#d8a848', '#8a5a1c', '#ffe8a0', '#7a1c28'); bb(c, z.W - .016, .050, '#2a1a1c', GOLD, Rad([o['t'], g]), .004); plates(c, '#d8a848', '#8a5a1c', 3, .040); bracer(c, .56, .99, '#d8a848', '#8a5a1c', .012, .85)
    p = apron9(c, o, '#f4e6c4', '#d8c08a', ('#7a1c28', '#f0c050', '#9c2634'), 15, y1=z.KN - .02, w=.018, nu=7, pat=emb('tree', .022, .0040, '#7a1c28', '#f0c050')); q = c.b.Q; g, ch = cape(c.b, 'k', z.NK - .02, .24, .16, .32, q['chest'][2] - .135, -.36, 3, 5, 15, 13, (3, .018), .05); c.add(g, lined(brush('#8a1c2c', (z.NK, .24, '#4a0e18'), [(0, .008, '#f0c050', .9)], both(emb('dia', .014, .0056, '#f0c050', '#f4e6c4'), softfold(.3, 4)), None), '#2a1a1c'), (400, 320), ch=ch, par='chest'); [c.solid(plate(poly_star(8, .022, .6), (s * .115, q['neck'][1] - .040, q['chest'][2] + .075), 'chest', (s * .3, .3, 1), .010), GOLD, 1.) for s in (-1, 1)]; return c, H_none(), o['hd'], '#3a1c1c'
def ghareeb():
    c = base('ghareeb', 'male', F1(skin='#96603f', eye=[eye('brown')])); z = Zones(c.b); tr = ('#2a2c38', '#a8b2c4', '#d8404a'); o = tunic9(c, '#4a5064', tr, '#33303a', ('#2c262c', '#8a92a4'), .92, z.KN + .06, .02, up=.03, btop=.56, bulk=.006, front=.018, hemw=.036); g = cuirass(c, '#8e98ac', '#3a4256', '#d8404a', '#2a2c38', .13); bb(c, z.W - .016, .056, '#3a2a24', '#a8b2c4', Rad([o['t'], g]), .004); plates(c, '#8e98ac', '#3a4256', 2, .040); bracer(c, .58, .98, '#8e98ac', '#3a4256', .012, .85); q = c.b.Q
    capelet(c, '#b8323c', ('#7a1c28', '#a8b2c4', '#a8b2c4'), .060, 0, .016, .040, .012, arm=.04, up=.030); y = q['chest'][1]; c.solid(tube([(-.28, y - .62, -.20), (.24, y + .62, -.19)], .013, 'chest', 8, 6), '#6a4630'); c.solid(plate([(-.030, 0), (0, -.03), (.030, 0), (0, .16)], (.246, y + .66, -.19), 'chest', (0, 0, 1), .014, (.38, .92, 0)), '#c9d2de', 1.); c.solid(ring((.225, y + .585, -.19), .017, .007, 'chest', (.38, .92, 0), 12, 6), '#b8323c'); pouch(c, o, 64, z.W - .085, .036, .040, '#4a342c', '#a8b2c4'); headband(c, '#b8323c', '#7a1c28', 14, 11); return c, H_none(), o['hd'], '#241a18'
def naseem():
    c = base('naseem', 'male', F1(skin='#cf9c74', eye=[eye('green')]), leg=1.0, sh=1.16, waist=.98); z = Zones(c.b); tr = ('#4a3a7a', '#e8cf8a', '#ffffff'); o = robe9(c, '#d8e2ec', '#a8b8d4', tr, .05, .95, .11, .11, .040, hpat=emb('star', .050, .0050, '#6a5a9a', '#e8cf8a'), hemw=.040, front=.018); sash9(c, o, '#c9a870', '#8a6a3c', .026, (8, 18), ln=z.KN + .12); capelet(c, '#6a5a9a', ('#4a3a7a', '#e8cf8a', '#ffffff'), .140, 0, .040, .024, .026, arm=.26, up=.035, pat=lambda i, f, e: i.put(ss(.0010, -.0010, starN(sof(f) % .060 - .030, f['pos'][..., 1] % .060 - .030, .010, 4, .3)), '#c8b8f0')); m, _ = loop(c, [c.P[-1]], .050, .150, .0024, '#e8cf8a', 13); c.solid(tube([m + [0, .004, .006], m + [0, -.008, .008], m + [0, -.026, .010]], .015, 'chest', 10, 5, -.5), GOLD, 1.); c.solid(gem(m + [0, -.034, .010], .006, 'chest', h=1.), GOLD2, 1.)
    for k, a in enumerate((56, 68)): p, n = at_(o, [o['t'], o['sk']], z.W - .07, a, .020); c.solid(tube([p + [0, .050, 0], p - [0, .050, 0]], .014, 'hips', 8, 3), '#f0e4c4'); c.solid(ring(p, .0155, .003, 'hips', (0, 1, 0), 10, 5), '#6a5a9a')
    return c, H_none(), o['hd'], '#6a4128'
def nour():
    c = base('nour', 'kid', F1(skin='#f6dcc4', eye=[('#8a5a10', '#f0b030', '#ffe890', '#ffffff')], pupil='star', eglow=.8)); z = Zones(c.b); tr = ('#f6c84c', '#fff6d8', '#59e8e0'); sp = lambda i, f, e: i.put(ss(.0012, -.0012, star4(sof(f) % .090 - .045, (f['L'] if 'L' in f else f['pos'][..., 1]) % .090 - .045, .016, .16)), '#ffd978', 0, .5); o = tunic9(c, '#fbf8f0', tr, '#8fd4e0', ('#f0e2c0', '#f6c84c'), .12, z.TH - .22, .06, btop=.80, pat=sp, bulk=.018, cuffw=.016, hemw=.030, neckw=.022); sash9(c, o, '#59c8d0', '#fff6d8', .040, (8, 26)); q = c.b.Q
    g, ch = cape(c.b, 'k', z.NK - .015, .56, .13, .28, q['chest'][2] - .115, -.30, 3, 4, 13, 12, (3, .016), .05); c.add(g, lined(brush('#ffe9a8', (z.NK, .60, '#59c8d0'), [(0, .008, '#fff6d8', 0, .4)], both(stars('#ffffff', 40, 5, 1.), softfold(.16, 4)), None), '#fff6e0'), (330, 260), ch=ch, par='chest'); capelet(c, '#ffe9a8', ('#f6c84c', '#fff6d8', '#59e8e0'), .080, 0, .026, .020, .022, arm=.14, up=.020); m, _ = loop(c, [c.P[-1]], .045, .110, 0, GOLD, 13); c.solid(plate(poly_star(8, .030, .5), m + [0, .020, .004], 'chest', (0, .2, 1), .009), GOLD, 1.); c.solid(gem(m + [0, .020, .012], .012, 'chest', (0, .2, 1), 1.), '#fff2b0', 0, 1.); return c, H_none(), o['hd'], '#fff0c0'
def vm1():
    c = base('vm1', 'male', F1(skin='#a06a48', eye=[eye('brown')])); z = Zones(c.b); tr = ('#4a2c1c', '#e0b060', '#c4522e'); o = tunic9(c, '#e6d6b4', tr, '#6a5a44', ('#5a3a28', '#c9a24b'), .80, z.TH - .22, .08, btop=.64, cuffw=.018, hemw=.024, front=.014); coat9(c, o, '#8a5236', '#5a3222', ('#5a2c1c', '#e0b060', '#e6d6b4'), .46, 32, .06, 0., .024, .020); sash9(c, o, '#2f6f78', '#e6d6b4', .044, (8, 24)); turban(c, '#c4522e', '#e0b060'); return c, H_none(), o['hd'], '#2a1a14'
def vm2():
    c = base('vm2', 'male', F1(skin='#8e5c3e', eye=[eye('grey')])); z = Zones(c.b); tr = ('#3a4a5a', '#e8d090', '#c4522e'); o = robe9(c, '#8fa4ac', '#5c727e', tr, .06, .92, .08, .10, hemw=.034, cuffw=.026, front=.016); coat9(c, o, '#4a4252', '#2c2634', ('#2a2432', '#e8d090', '#8fa4ac'), .13, 28, .12, .40, .026, .026); sash9(c, o, '#d8c090', '#8a6a3c', .040, None); turban(c, '#ece4d4', '#4a4252'); return c, H_none(), o['hd'], '#d8d0c8'
def vw1():
    c = base('vw1', 'female', F1(skin='#b88058', eye=[eye('brown')], kohl='#241420')); z = Zones(c.b); tr = ('#1f4a34', '#f0c868', '#d8563c'); o = robe9(c, '#3f7f58', '#1f4a34', tr, .05, .92, .06, .12, hpat=emb('tree', .046, .0050, '#f0c868', '#d8563c'), hemw=.040, front=.022); sash9(c, o, '#d8563c', '#f0c868', .036, (10, 24)); shawl_hijab(c, '#f2dcc4', '#d8563c', flower('#d8763c', .050, .009), .07, '#ffffff', .12); return c, H_none(), o['hd'], '#2a1814'
def vw2():
    c = base('vw2', 'female', F1(skin='#cc9470', eye=[eye('blue')]), leg=1.06); z = Zones(c.b); tr = ('#243a68', '#f4e2b0', '#e8709a'); o = robe9(c, '#4a78b8', '#28407a', tr, .08, .80, .09, .13, hpat=emb('dia', .044, .0056, '#f4e2b0', '#e8709a'), hemw=.038); apron9(c, o, '#f6eee0', '#dccfb4', ('#e8709a', '#f4e2b0', '#4a78b8'), 34, y1=z.KN + .02, w=.020); sash9(c, o, '#e8709a', '#f4e2b0', .032, None, parts=(o['sk'],)); return c, H_none(), o['hd'], '#5a3626'
