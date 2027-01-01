"""One bench for every beast: give it clay, parts, bones and a palette."""
import sys, os
from rig import *
from sleeve import *
from bake import ramp as ramp_
Q = '-q' in sys.argv
def furskin(i, q, R, D, C, seed=1, ln=2.6, wd=.62, tilt=.34, tip=1.25, root=.55, light='#ffffff', lk=.0):
    """a coat of locks: each a pointed tuft with its own strands, lying on the next"""
    V, F = q.x['hi']; pts, rr, ft = scatter(V, F, R, seed); N = q.x['clay'].grad(pts); rng = np.random.default_rng(seed); d = D(pts, N); d = norm(d + .22 * rng.normal(size=d.shape)); d = norm(d - (d * N).sum(1, keepdims=True) * N); H, E, a, b, ID = tiles(i.P, pts, rr, d, N, ln, wd, tip, tilt, .12, k=20); j = np.maximum(ID, 0); tint = rng.random(len(pts))[j]; rs = rr[j]; s = noise(np.stack([b * 3.2 + tint * 60, a * .9 + tint * 9, tint * 31], 1), 1.6, 3); n1 = noise(i.P, 3.5, 4); n2 = noise(i.P, 26, 3, 4); h = (np.where(ID < 0, -.2, H) * .7 + (s - .5) * .34) * rs; t = np.clip(.20 + .44 * np.clip(a, -.4, 1) + (tint - .5) * .26 + (n1 - .5) * .50 + (s - .5) * .46, 0, 1); c = ramp(t, C); c *= (1 - root * np.clip(ss(.05, -.8, a) + (ID < 0), 0, 1))[:, None]; c = c * (1 - .25 * ss(.09, 0, E))[:, None]; return h, c, .74 + .2 * (.5 - s), np.zeros(len(h)), np.zeros(len(h))
def feather(i, C, seed=0, em=0., tipc=None, bars=0):
    """a plume: shaft, barbs that run out from it, a darker root and a clean tip"""
    a, b = i.ab[:, 0], i.ab[:, 1]; f = np.abs((b * 2) % 1 - .5) * 2; side = np.floor(b * 2) % 2; v = np.where((b * 4) % 2 < 1, 1, -1); brb = np.sin((a * 46 - f * 9.) * 2 * np.pi * .5 + noise(np.stack([a * 9, f * 3, side * 5 + seed], 1), 1, 2) * 5); n = noise(np.stack([a * 5 + seed * 3, f * 2 + side * 7, a * 0], 1), 1.2, 3); g = noise(np.stack([(a * 1. - f * .22) * 60, f * 2 + side * 9, a * 0 + seed], 1), 1, 2); t = np.clip(a * .98 + (n - .5) * .24 + (g - .5) * .30 - .10 * f * (1 - a), 0, 1); c = ramp(t, C); sh = ss(.11, .04, f); c = c * (.86 + .16 * brb * (1 - sh))[:, None]; c = c * (1 - .30 * ss(.82, 1., f) * (1 - a * .6))[:, None]
    if bars: c = c * (1 - .45 * ss(.45, .7, np.sin(a * bars * 6.283 + (n - .5) * 3)))[:, None]
    c = mixc(c, ramp(np.clip(a + .25, 0, 1), C) * 1.25, sh * .8); h = .0016 * brb * (1 - sh) + .004 * sh + .003 * (1 - f); e = em * np.clip(ss(.45, 1., t) * (.45 + .6 * g) + sh * ss(.1, .5, a) * .8, 0, 1); return h, np.clip(c, 0, 1), .46 + .2 * (g - .5), np.zeros(len(a)), e
def crystal(i, C, em=.6, seed=0):
    a, b = i.ab[:, 0], i.ab[:, 1]; Q_ = np.stack([a * 3, np.cos(b * 6.283), np.sin(b * 6.283) + seed], 1); n = noise(Q_, 1.7, 4); v = noise(Q_ * [1, 2.6, 2.6], 1.3, 2, 3); cr = ss(.05, .0, np.abs(v - .5)); t = np.clip(a * .85 + (n - .5) * .6 + .1, 0, 1); c = ramp(t, C); c = mixc(c, np.ones(3), cr * .55); return .002 * cr, c, .07 + .12 * n, np.zeros(len(a)), np.clip(em * (.18 + .8 * a * a + cr * .5), 0, 1)
def rockskin(i, C, seed=0, sc=1., moss=None, em='#ffb040', veins=.0, up=.5):
    """worn stone: broad planes of colour, cracks, a skin of moss where the light rests, light in the seams"""
    P = i.P / sc; n1 = noise(P, 2.2, 4, seed); st = noise(P * A(1, 3.5, 1) + 5, 4, 3, seed + 3); br = noise(P * A(3, .8, 3), 5, 3, seed + 5); fine = noise(P, 48, 3, seed + 6); e1, id1, t1 = vorc(P, 3.2, seed); e2, id2, t2 = vorc(P + 2.2, 8.5, seed + 1); ck = ss(.075, .0, e1) * .9 + ss(.05, .0, e2) * .45 * (n1 > .45); t = np.clip(.48 + (n1 - .5) * .7 + (st - .5) * .4 + (br - .5) * .4 + (id1 - .5) * .30 + (fine - .5) * .25, 0, 1); c = ramp(t, C); h = sc * (.020 * (id1 - .5) + .010 * (id2 - .5) + .018 * t1 * .4 - .022 * ck + .004 * (fine - .5) + .006 * (st - .5)); c = c * (1 - .55 * np.clip(ck, 0, 1))[:, None]; e = np.zeros(len(c)); r = .80 + .15 * (fine - .5)
    if moss is not None: k = ss(up, up + .35, i.N[:, 1] + (n1 - .5) * .9 + (fine - .5) * .3); mc = ramp(np.clip(.4 + (fine - .5) * 1.2 + (n1 - .5) * .6, 0, 1), [(0, moss[0]), (.5, moss[1]), (1, moss[2])]); c = mixc(c, mc, k * .95); h = h * (1 - k * .7) + k * sc * .010 * fine; r = r + .1 * k
    if veins: v = ss(.045, .0, e1) * ss(1 - veins - .1, 1 - veins + .1, noise(P, 1.1, 2, seed + 9)); c = mixc(c, hexc(em), v * .9); e = v * .95
    return h, c, r, np.zeros(len(c)), e
def vorc(P, f, seed): 
    rng = np.random.default_rng(seed); Q_ = P * f; lo = np.floor(Q_.min(0)) - 1; hi = np.ceil(Q_.max(0)) + 1; n = (hi - lo).astype(int); C = np.stack(np.meshgrid(*[np.arange(k) for k in n], indexing='ij'), -1).reshape(-1, 3) + lo; C = C + rng.random(C.shape); d, j = cKDTree(C).query(Q_, k=2, workers=-1); t = rng.normal(size=C.shape); return d[:, 1] - d[:, 0], rng.random(len(C))[j[:, 0]], ((Q_ - C[j[:, 0]]) * t[j[:, 0]]).sum(1)
def membrane(i, C, seed=0, em=.0):
    """wing skin: veins that branch, light caught between them"""
    st = i.st if i.p.x.get('top') else i.m2; Q_ = np.stack([st[:, 0], st[:, 1], st[:, 0] * 0 + seed], 1); n = noise(Q_, 6, 4); e, idc, _ = vorc(Q_ + (noise(Q_, 9, 2)[:, None] - .5) * .05, 11, seed); v = ss(.10, .0, e); t = np.clip(.45 + (n - .5) * .8 + (idc - .5) * .25, 0, 1); c = ramp(t, C); c = c * (1 - .4 * v)[:, None]; ed = i.ed if i.p.x.get('top') else np.full(len(t), .1); c = mixc(c, ramp(np.ones(len(t)), C), ss(.02, .004, ed) * .6); return .004 * v, c, .5 + .1 * (n - .5), np.zeros(len(t)), em * v
class Pal:
    def __init__(s, **k):
        s.CR = [(0, '#101018'), (.3, '#2a2a40'), (.6, '#5a5a80'), (1, '#b0b0d8')]; s.HD = s.CR; s.HN = [(0, '#1a1210'), (.4, '#5a4030'), (.75, '#b89a6a'), (1, '#f4e6c0')]; s.FL = [(0, '#1a1a2a'), (.5, '#6a6a9a'), (1, '#e8e8ff')]; s.FE = s.FL; s.BN = ('#4a4048', '#a89a9a', '#e4dcd0', '#fffaf0'); s.XT = [(0, '#1a4a6a'), (.5, '#4ac0e8'), (1, '#f0ffff')]; s.EY = [(0, '#ffffff'), (.4, '#ffe08a'), (.72, '#ff9a20'), (1, '#b03004')]; s.EM = '#ff8a2c'; s.gem = '#ffb040'; s.HF = ('#0a080c', '#241c20', '#54443c'); s.gold = None; s.glow = .5; s.hair = .3; s.fe = 0.; s.__dict__.update(k)
def paintall(P, hide, extra=None):
    """the usual brush for each material; `hide` paints the skins, `extra` may take over any island"""
    def f(k, i):
        p = i.p; mt = i.mat; sd = sum(map(ord, k)) % 97
        if extra: o = extra(k, i, sd)
        else: o = None
        if o is not None: return o
        if i.free: return hide(k, i, sd)
        if mt == 'plate' and p.x.get('top'):
            if p.x.get('leaf'): return leafplate(i, P.CR, sd)
            return lacquer(i, P.CR, sd, trim=p.x.get('trim', .014), rmax=p.x.get('rmax', .036), gems=p.x.get('gems', 0), glow=P.glow, gem=P.gem, fil=p.x.get('fil', 1), wear=.4)
        if mt == 'plate': return bladework(i, P.CR, sd, P.EM)
        if mt == 'bone': return ivory(i, P.BN, seed=sd) if p.x.get('top') else tooth(i, (P.BN[0], P.BN[1], P.BN[3]))
        if mt == 'horn': return horn(i, P.HN, seed=sd % 13, tip=.62, em=P.EM, glow=P.glow)
        if mt in ('flame', 'fur', 'hair'): return strands(i, P.FL, int(k[-1]), glow=P.hair, g0=.5, freq=15)
        if mt == 'feather': return feather(i, P.FE, int(k[-1]), em=P.fe)
        if mt == 'gold': return goldwork(i, 9, sd % 11, .1)
        if mt in ('hoof', 'claw'): return hoof(i, P.HF, P.EM, len(k))
        if mt == 'tooth': return tooth(i)
        if mt == 'eye': q = np.linalg.norm((i.P - i.P.mean(0)), axis=1); q = q / (q.max() + 1e-6); return OUT(i, 0, ramp(np.clip(q * 1.1, 0, 1), P.EY), .06, 0, 1)
        if mt == 'core': a = i.ab[:, 0]; n = noise(i.P, 14, 3); return OUT(i, .001 * n, ramp(np.clip(.25 + .5 * np.sin(np.pi * a) + (n - .5) * .7, 0, 1), [(0, P.EM), (.6, P.gem), (1, '#ffffff')]), .10, 0, .95)
        if mt == 'crystal': return crystal(i, P.XT, P.__dict__.get('xe', .55), sd % 7)
        if mt == 'membrane': return membrane(i, P.MB, sd, P.fe)
        if mt == 'stone': return rockskin(i, P.ST, sd % 13, p.x.get('sc', .35), P.__dict__.get('moss'), P.EM, P.__dict__.get('veins', 0.))
        if mt == 'hide': n = noise(i.P, 40, 3); a = i.ab[:, 0]; return OUT(i, .002 * n, ramp(np.clip(n * .5 + .15 + .4 * a, 0, 1), P.HD), .5, 0, 0)
        raise SystemExit('no brush for ' + k + ' ' + mt)
    return f
def build(name, bones, skins, parts, start, brush, dens={}, size=2048, tris=None, eyes=None, strips=5, lod='.6,.26,.08', tint=(.30, .20, .30), meta=None, warp=None, lift=.10):
    """skins: [(clay, name, triangles, bone or None)]"""
    S_ = size // 2 if Q else size; M = Model(name, bones, S_, S_, warp=warp)
    for c, n, t, b, *w in skins: q = half(c, t, n); q.bone = b; w and q.x.update(w[0]); M.add(q)
    for p in parts: M.add(p, p.x.get('both', 0))
    say(name, 'pieces', len(M.L)); M.layout(dict(dict(eye=2.2, tooth=1.4, claw=1.3, core=1.2, plate=1.2), **dens), strips=strips); M.raster(); M.occlusion(12 if Q else 24, 2, soft=('flame', 'fur', 'feather', 'hair')); compose(M, brush, ao_tint=tint, lift=lift); finish(M, start, '/home/claude/titan/out', dict(dict(eyes=eyes or []), **(meta or {})), lod); d = M.maps['rgb']; cv2.imwrite(f'/tmp/atlas_{name}.jpg', cv2.resize((d[..., ::-1] * 255).astype(np.uint8), (900, 900), interpolation=cv2.INTER_AREA), [1, 88]); return M
def LR(l): return [(n + s, p + s if p and p.startswith('*') is False and (p in [x[0] for x in l]) else p, (x * q, y, z)) for s, q in (('L', 1), ('R', -1)) for n, p, (x, y, z) in l]
def tri(c, v): return [np.interp(v, c, np.eye(len(c))[i]) for i in range(len(c))]
def seg(V, pts, names, w=.10):  # weights by nearness to a chain of points
    pts = np.asarray(pts, float); mid = pts if len(pts) == len(names) else (pts[1:] + pts[:-1]) / 2; D = np.linalg.norm(V[:, None] - mid[None], axis=2); k = np.exp(-(D / w) ** 2) + 1e-12; k /= k.sum(1, keepdims=True); return {n: k[:, i] for i, n in enumerate(names)}
def put(L):
    def add(p, both=0, bone=None, **x):
        for q in (p if isinstance(p, list) else [p]): q.x['both'] = both; q.bone = bone or q.bone; q.x.update(x); L.append(q)
        return p
    return add
def look_(S, L, tag, views, at, dist, W=620, H=560):  # grey clay with its parts, before painting
    import view; W_ = []
    for c, n, t, b, *w in S: V, F, _ = c.mesh(); q = Part(V, F, None, 'hide'); W_.append(q)
    for p in L: q = Part(p.V, p.F, None, p.mat); W_.append(q); p.x.get('both') and W_.append(q.mirror())
    view.PAINT.update(hide=(.20, .18, .22), plate=(.34, .30, .42), feather=(.40, .22, .70), membrane=(.5, .3, .5), crystal=(.4, .8, 1.), claw=(.05, .05, .06), bone=(.7, .64, .55)); view.parts(W_, views, f'/tmp/{tag}.png', at=at, dist=dist, W=W, H=H)
