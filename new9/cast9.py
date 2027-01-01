"""The whole cast on the new bodies: our own costumes, new faces and hair. python3 cast9.py NAME... writes out/NAME.bin/.webp and a preview."""
import sys; sys.path[:0] = ['/home/claude/new9', '/home/claude/base']
from view9 import *
from wrap import *
import kit2, wear, hair2, fin, face as oldface, heroes, heroes2, heroes3, npc, npc9
from hero_hair import path
OY = 1.572  # the height the older costumes were cut for
RAWJ = {}
class Fit(Base):  # a sample person, scaled to the height our costumes expect
    def __init__(s, k):
        super().__init__(k); s.k0 = OY / s.C[1]; q = s.k0; RAWJ[k] = {a: v.copy() for a, v in s.J.items()}
        for p in list(s.p.values()) + s.hair:
            p.v = (p.v * q).astype(p.v.dtype)
            for n in p.f:
                if n[:2] == 'm:': p.f[n] = p.f[n] * q
        s.J = {a: v * q for a, v in s.J.items()}; s.jt = {a: v * q for a, v in s.jt.items()}; s.C = s.C * q; s.R = s.R * q; s.EX *= q; s.EY *= q
FT = {}
def folds(role):
    if role not in FT: FT[role] = Folds(Base('C'), role)
    return FT[role]
def toC(raw, k, k0):  # a spot of any body, found on the sample that lends its folds
    JA, JC = RAWJ[k], Base_C_J(); p = raw / k0; y = np.interp(p[..., 1], [0, JA['ftL'][1], JA['shL'][1], JA['thL'][1], JA['hips'][1], JA['chest'][1], JA['neck'][1], JA['head'][1], 2], [0, JC['ftL'][1], JC['shL'][1], JC['thL'][1], JC['hips'][1], JC['chest'][1], JC['neck'][1], JC['head'][1], 2.2]); x = p[..., 0]; ax = np.abs(x); xx = np.interp(ax, [0, JA['arL'][0], JA['foL'][0], JA['haL'][0], .9], [0, JC['arL'][0], JC['foL'][0], JC['haL'][0], 1.0]); arm = ax > JA['arL'][0] * 1.1; y = np.where(arm & (p[..., 1] > JA['chest'][1]), p[..., 1] - JA['arL'][1] + JC['arL'][1], y); return np.stack([np.sign(x) * xx, y, p[..., 2] * 1.05], -1).astype(F)
_jc = {}
def Base_C_J():
    if not _jc: _jc.update(RAWJ.get('C') or Base('C').J)
    return _jc
CUR = {}
def tight(p):  # close the empty gap between two islands of cloth
    u = p.uv[:, 0]; o = np.sort(u); g = np.diff(o); i = int(np.argmax(g))
    if g[i] > .16: p.uv = p.uv.copy(); p.uv[u > o[i] + 1e-6, 0] -= g[i] - .02
    return p
class C9(Char9):
    def __init__(s, name, body, fo):
        P = CUR['P']; sk = fo['skin'] if 'skin' not in P.get('face', {}) else P['face']['skin']; f = dict(FM if P['base'] == 'C' else FW); f.update(skin=sk, eye=fo['eye'], hair=P['hc'][0], pupil=fo.get('pupil', 'round'), browc=fo.get('browc', P['hc'][0]), lashc=fo.get('lashc', '#1a1218'), eglow=fo.get('eglow', .3)); f.update({k: v for k, v in P.get('face', {}).items()}); f.setdefault('under', P.get('under', sk if name.startswith('n_') and P['base'] == 'C' else '#23222e')); super().__init__(name, body, f); s.old = fo; put_face(s, CUR['s'], f); s.free = [(1024, 512, 1024, 512), (1536, 1024, 512, 1024), (2048, 0, 2048, 2048)]
    def add(s, p, paint, where, kind='cloth', ch=None, par='hips', ink=1., ao=1., **k):
        cloth = kind == 'cloth' and 'raw' in p.f
        if cloth:
            a = p.f['raw']; q = toC(a, CUR['P']['base'], CUR['s'].k0); lg = p.f['isleg'] > .4 if 'isleg' in p.f else np.zeros(len(p.v), bool); d = np.zeros(len(p.v), F); d = np.where(lg, folds('bottoms')(q) * .42, folds('tops')(q) * .85); p.f['fold'] = d.astype(F); p0 = paint
            def paint(f, sh):
                r = p0(f, sh)
                if isinstance(r, Ink): c = 1 - ss(.2, .6, r.m); v = np.tanh(f['fold'] * 1.1) * c * CUR['P'].get('fold', 1.) * (1 - .62 * ss(.58, .86, r.col.mean(-1) / 255.)); r.s *= 1 - np.clip(-v, 0, 1) * .22; r.col = r.col * (1 - np.clip(-v, 0, 1)[..., None] * .30 * np.array([.70, .95, .88], F)) * (1 + np.clip(v, 0, 1)[..., None] * .10)
                return r
        if isinstance(where, str):
            if where == 'S': return super().add(p, paint, where, kind, ch, par, ink, ao)
            p = tight(p); e = np.ptp(p.uv, axis=0); w, h = e * 1240
        else: w, h = where[0] * 1.55, where[1] * 1.45
        for g in (1., .88, .76, .66, .56, .46, .38, .3, .2):
            try: t = s.tile(max(24, int(w * g)), max(24, int(h * g))); break
            except AssertionError: t = None
        return super().add(p, paint, t, kind, ch, par, ink, ao)
_brush = kit2.brush
def brush9(base, grad=None, trim=(), pat=None, fold=(28, .2, 3), extra=None, metal=0.):
    if fold: fold = (fold[0] * .6, fold[1] * .42, fold[2])
    return _brush(base, grad, trim, pat, fold, extra, metal)
def head_shell9(b, d, off, sm=3, sub=0):  # scarves and caps: a sheet laid round the head by direction
    from scipy.spatial import cKDTree
    s = CUR['s']; P = np.concatenate([s.p['skin'].v, s.p['body'].v[s.p['body'].w[:, BI['head']] + s.p['body'].w[:, BI['neck']] > .5]]).astype(float); q = (P - s.C); L = np.linalg.norm(q, axis=1); t = cKDTree(q / L[:, None]); nu, nv = 121, 62; a = np.linspace(-180, 180, nu); e = np.linspace(-86, 90, nv); A, E = np.meshgrid(np.radians(a), np.radians(e)); D = np.stack([np.sin(A) * np.cos(E), np.sin(E), np.cos(A) * np.cos(E)], -1); dd, ix = t.query(D.reshape(-1, 3), k=10); w = np.exp(-(dd / .09)**2) + 1e-9; r = ((L[ix] * w).sum(1) / w.sum(1)).reshape(nv, nu); el_ = 1 / np.sqrt((D[..., 0] / s.R[0])**2 + (D[..., 1] / s.R[1])**2 + (D[..., 2] / s.R[2])**2); r = np.where(np.degrees(E) > 0, np.maximum(r, el_), r)
    for _ in range(max(2, sm)): z = np.pad(r, ((1, 1), (0, 0)), mode='edge'); z = np.concatenate([z[:, -2:-1], z, z[:, 1:2]], 1); r = np.maximum(r * .5 + (z[1:-1, 1:-1] * 2 + z[:-2, 1:-1] + z[2:, 1:-1] + z[1:-1, :-2] + z[1:-1, 2:]) / 12, r * .985)
    V = s.C + D * r[..., None]; az_, el2 = np.degrees(np.arctan2(D[..., 0] / 1., D[..., 2])), np.degrees(np.arctan2(D[..., 1] * r / s.R[1], np.hypot(D[..., 0] * r / s.R[0], D[..., 2] * r / s.R[2]))); f = d(np.abs(az_), el2, V.reshape(-1, 3)) if False else d(np.abs(az_).ravel(), el2.ravel(), V.reshape(-1, 3)); o = off(np.abs(az_).ravel(), el2.ravel(), V.reshape(-1, 3)) if callable(off) else off; V = V + D * np.broadcast_to(np.asarray(o, F), (nu * nv,)).reshape(nv, nu)[..., None]; W = np.zeros((nu * nv, len(BN))); k = ss(-62, -40, el2.ravel()); W[:, BI['head']] = .35 + .65 * k; W[:, BI['neck']] = .65 * (1 - k)
    i = (np.arange(nv - 1)[:, None] * nu + np.arange(nu - 1)[None]).ravel(); T = np.concatenate([np.stack([i, i + 1, i + nu], 1), np.stack([i + 1, i + nu + 1, i + nu], 1)]); v = b.warp(V.reshape(-1, 3), W).astype(F); n = vb.vnormals(v, T)
    if (n * D.reshape(-1, 3)).sum() < 0: T = T[:, ::-1]
    p = Part(v, T, np.stack([(az_.ravel() + 180) / 360, (el2.ravel() + 90) / 180], 1).astype(F), W, None, {'e': (np.asarray(f) * .0018).astype(F), 'el': el2.ravel().astype(F), 'az': az_.ravel().astype(F), 'pos': v.copy()}); g = p.clip(p.f['e']); g.n = vb.vnormals(g.v, g.t); g.f['pos'] = g.v.copy(); return g.hem(.006)
K9 = dict(leg=.5, torso=.4, arm=.3, sh=.45, hip=.6, waist=.6, depth=.6, neck=.4, hand=.7, foot=.7)
_Body = vb.Body
def Body9(**k):
    P = CUR['P']; q = {a: 1 + (v - 1) * K9[a] for a, v in k.items() if a in K9}; q['thick'] = tuple(1 + (t - 1) * .5 for t in k.get('thick', (1, 1, 1, 1))); q['musc'] = k.get('musc', 0) * .6 if P['base'] == 'C' else 0.; q['head'] = P.get('head', .93 if P['base'] == 'C' else .86); q.update(P.get('body', {})); return _Body(**q)
FM = dict(lw=1.6, bw=2.4, ir=1.10, eh=.90, ew=1.03, tilt=.07, by=-.0045, btilt=.08, jaw=.005, jw=.04, nb=.06, bl=.0)
FW = dict(lw=1.45, bw=1.5, ir=1.08, eh=1.0, ew=1.02, tilt=.05, by=.0, btilt=.04, jaw=.002, jw=-.02, nb=.05, bl=.10, blush='#f08a80')
# ---- hair ------------------------------------------------------------------------------------------
SRC = {}
def src_(k):
    if k not in SRC: SRC[k] = Base(k)
    return SRC[k]
def pick(k, ids=None, drop=()):  # some of a sample's strands
    b = src_(k); q = Base.__new__(Base); q.C, q.R = b.C, b.R; q.hair = [l for i, l in enumerate(b.hair) if (ids is None or i in ids) and i not in drop]; return q
B_BACK = [19, 20, 21, 22, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56]; B_CAP = list(range(11, 17)) + list(range(29, 47)); B_FRONT = list(range(0, 11)) + [72, 76]; B_TAILS = [17, 18, 23, 24, 25, 26, 27, 28]
def tint_cols(h, r):
    for l in h.L: l.col = int(r.integers(0, 2)) if l.root[1] > h.b.C[1] + .02 else int(r.integers(2, 4)) if l.col is None else l.col
def chain_by_x(h, s, L, names=('hb', 'hl', 'hr'), xs=.09, n=6, y0=None):  # long strands swing in three bundles
    G = {k: [] for k in names}
    for l in L: x = l.v[l.t > .5][:, 0].mean(); k = names[0] if abs(x) < xs else names[1] if x > 0 else names[2]; l.chain = k; G[k].append(l)
    for k, g in G.items():
        if not g: continue
        V = np.concatenate([l.v for l in g]); T = np.concatenate([l.t for l in g]); pts = [V[(T > a - .08) & (T < a + .08)].mean(0) for a in np.linspace(.22, 1, n)]; h.chains[k] = pts
def H_long(s, seed=1, length=1., spread=1., bangs='B', tails=False, flow=0., sides=True, puff=0.):
    h = Hair9(s, seed); C = s.C; k0 = len(h.L); src = src_('B')
    def f(v, t, l): d = v - C; k = ss(.18, 1., t); y = np.where(d[:, 1] < 0, d[:, 1] * (1 + (length - 1) * k), d[:, 1]); x = d[:, 0] * (1 + (spread - 1) * k) + flow * k**2 * .10; return C + np.stack([x, y, d[:, 2] * (1 + puff * k)], 1)
    h.strands(pick('B', B_BACK + (B_TAILS if tails else [])), f); long = h.L[k0:]; chain_by_x(h, s, long); h.strands(pick('B', B_CAP))
    if bangs == 'B': h.strands(pick('B', B_FRONT if sides else B_FRONT[4:]))
    elif bangs == 'A': h.strands(src_('A'), pick=lambda l: abs(l.az) < 78)
    elif bangs == 'C': h.strands(src_('C'), pick=lambda l: abs(l.az) < 62)
    tint_cols(h, h.r); return h
def H_bob(s, seed=1, length=1., flick=.0):
    h = Hair9(s, seed); C = s.C
    def f(v, t, l): d = v - C; k = ss(.35, 1., t); return C + np.stack([d[:, 0] * (1 + flick * k), np.where(d[:, 1] < 0, d[:, 1] * (1 + (length - 1) * k), d[:, 1]), d[:, 2] * (1 + flick * k)], 1)
    h.strands(src_('A'), f); tint_cols(h, h.r); return h
def H_men(s, seed=1, spikes=0., swept=0., length=1., crown=(), nape=1., puff=.0, front=True):  # the short cut, thrown up or back
    h = Hair9(s, seed); r = h.r; C, R = s.C, s.R
    def f(v, t, l): d = (v - C) / R; q = nrm(d); lift = .003 + (.012 + puff) * np.sin(np.pi * np.clip(t * .9, 0, 1)) + .010 * ss(.35, 0, t); k = ss(.62, 1., t)[:, None] * (.006 + .012 * spikes * ((l.col * 37 % 5) / 4)); w = v + q * lift[:, None] + nrm(q * [1, .35, 1]) * k; low = np.where(w[:, 1] < C[1], (w[:, 1] - C[1]) * (length - 1) * ss(.4, 1, t), 0); return w + np.stack([np.zeros(len(w)), low, np.zeros(len(w))], 1)
    h.strands(src_('C'), f, pick=None if front else (lambda l: abs(l.az) > 40)); L = lambda P, w, **k: h.lock(P, w, **{**dict(th=.40, n=14, peak=.34, root=.50, pw=1.02), **k}); j = lambda a: r.uniform(-a, a)
    if spikes:
        for a0, a1, e1, l, fl, w in ((-172, -176, 16, .036, .078, .040), (158, 160, 22, .037, .070, .038), (-146, -146, 24, .037, .074, .038), (132, 137, 14, .035, .078, .037), (-118, -124, 12, .034, .074, .036), (108, 117, 22, .034, .066, .034), (-92, -104, 20, .031, .060, .032), (84, 99, 10, .030, .062, .032)): L(path(h, a0, 88, a1 + j(6), e1 + j(5), (.020, .030 + l * .15, l * 1.06, l * 1.12, fl * (.6 + .6 * spikes))), w * r.uniform(.94, 1.08))
        for a0, a1, e1, l, fl, w in ((178, 176, -22, .031, .070, .038), (-154, -156, -14, .031, .074, .036), (150, 154, -20, .031, .076, .036), (-128, -134, -20, .029, .076, .034), (124, 131, -10, .029, .070, .034), (-104, -113, -8, .027, .066, .030), (101, 112, -18, .027, .068, .030)): L(path(h, a0, 48, a1 + j(6), e1 * nape + j(4), (.008, l * .85, l, l * .95, fl * (.6 + .5 * spikes))), w * r.uniform(.94, 1.08))
    for a0, e0, am, em, a1, e1, l, w in crown: L([h.on(a0 * 1.6, 86, .021), h.on(a0, e0, .032), h.on(am, em, l), h.on(am * .4 + a1 * .6, em * .35 + e1 * .65, l * .85), h.on(a1, e1, l * .60)], w, root=.52, peak=.46, n=16, th=.34, pw=1.0)
    tint_cols(h, r); return h
def H_knot(s, K, seed=1, front='A', n=26, w=.022, az0=52, tail=None, buns=0., side=()):  # drawn back to a knot; tail: rows of points relative to the knot
    h = Hair9(s, seed); r = h.r; C = s.C; Ks = [np.array(k, float) + C for k in K]; two = len(Ks) == 2
    h.strands(src_(front), pick=lambda l: abs(l.az) < az0 + 10)
    for i in range(n):
        a = az0 - 6 + i * (360 - 2 * az0 + 12) / (n - 1); a2 = (a + 180) % 360 - 180; k = Ks[(0 if a2 > 0 else 1) if two else 0]; e = float(np.interp(abs(a2), [40, 60, 90, 120, 140, 180], [26, 12, -10, -26, -34, -38])); q = k - C; ka = np.degrees(np.arctan2(q[0], q[2])); ke = np.degrees(np.arctan2(q[1] / s.R[1], np.hypot(q[0] / s.R[0], q[2] / s.R[2]))); da = (ka - a2 + 180) % 360 - 180; m = lambda t, rr: h.on(a2 + da * t, e + (ke - e) * t, rr)
        h.lock([m(-.02, .004), m(.22, .014), m(.52, .020), m(.80, .022), k], w * r.uniform(.92, 1.1), .36, 12, peak=.45, root=.72, tip=.50, pw=1., col=int(r.integers(0, 2)))
        if i % 2 == 0: h.lock([m(-.01, .002), m(.3, .010), m(.62, .014), k], w * 1.1, .30, 9, peak=.45, root=.8, tip=.5, col=int(r.integers(2, 4)))
    if two:
        for x in np.linspace(-46, 46, 13): sg = 1 if x > 0 else -1; h.lock([h.on(180 + x * .5, 80, .010), h.on(180 + x * .8, 46, .019), h.on(180 + x, 10, .018), h.on(180 + x * 1.1, -30, .012)], w * 1.25, .30, 12, peak=.45, root=.8, tip=.4, pw=1., col=int(r.integers(0, 2)))
    for a, y, ww in side: h.lock([h.on(a * .86, 56, .020), h.on(a * .95, 32, .028), h.on(a, 6, .022), h.on(a * 1.02, -22, .016), h.on(a * 1.0, -22, .014) + [0, -.05 - y, .006]], ww, .30, 15, peak=.42, root=.4, col=int(r.integers(0, 2)))
    for q, k in enumerate(Ks):
        o = nrm((k - C)[None])[0]; sg = 1 if k[0] >= 0 else -1
        if buns:
            u = nrm(np.cross(o, [0, 1, .2])[None])[0]; v = np.cross(u, o)
            for t in np.arange(0, 6.28, .52): d = lambda z: u * np.cos(t + z) + v * np.sin(t + z); h.lock([k + d(0) * buns * .2, k + d(.3) * buns + o * buns * .25, k + d(1.5) * buns * 1.05 + o * buns * .75, k + d(2.6) * buns * .5 + o * buns * 1.2, k + d(3.2) * buns * .1 + o * buns * 1.15], buns * .62, .5, 12, peak=.5, root=.6, tip=.4, pw=1., ref=k, col=int(r.integers(0, 2)))
        if tail:
            nm, pts, cnt, sp, ww = tail; P = np.array([k + np.array(p) * [sg if two else 1, 1, 1] for p in pts]); cn = f'{nm}{q}' if two else nm; h.chains[cn] = list(P); m = len(P)
            for i in range(cnt):
                x, z = r.uniform(-1, 1), r.uniform(-1, 1); cut = r.uniform(.72, 1.); Q = [P[0]]
                for a in range(1, m): t = a / (m - 1); g = np.sin(np.pi * min(1, t * .8 + .12)); Q.append(P[a] + np.array([x * sp * g, r.uniform(-.006, .006), z * sp * .7 * g]))
                Q[-1] = Q[-2] + (Q[-1] - Q[-2]) * cut; h.lock(Q, ww * r.uniform(.8, 1.1), .42, 18, peak=.38, root=.40, chain=cn, ref=P.mean(0) - [0, 0, -.05], pw=1.05, col=int(r.integers(0, 4)))
    return h
def H_edge(s, seed=5, src='A', el=20):  # a little hair under a scarf
    h = Hair9(s, seed); h.strands(src_(src), pick=lambda l: abs(l.az) < 46); return h
def beard(h, s, full=1., L=.075, w=.017, n=15, mous=True):  # hangs from the jaw
    C = s.C; ey = s.EY; r = h.r; S = s.R[0] / .0985
    for i in range(n): x = -1 + 2 * i / (n - 1); ax = abs(x); P = [np.array([x * .070 * S, ey - .062 * S + .045 * S * ax**1.6, .088 * S - .052 * S * ax**2 + C[2] + .008]), np.array([x * .066 * S, ey - .092 * S + .034 * S * ax * ax, .100 * S - .050 * S * ax**2 + C[2] + .008]), np.array([x * .044 * S, ey - .118 * S + .028 * S * ax * ax - L * .3, .094 * S - .036 * S * ax**2 + C[2] + .010]), np.array([x * .020 * S + r.uniform(-.005, .005), ey - .122 * S - L + .06 * ax * ax, .080 * S - .02 * ax * ax + C[2] + .012])]; h.lock(P, w * S, .5, 10, peak=.35, root=.6, ref=(0, ey - .05, C[2]), col=int(r.integers(0, 4)))
    if mous: [h.lock([np.array([sg * .003, ey - .0545 * S, .1035 * S + C[2] + .006]), np.array([sg * .016 * S, ey - .0560 * S, .1005 * S + C[2] + .006]), np.array([sg * .031 * S, ey - .066 * S, .090 * S + C[2] + .006]), np.array([sg * .040 * S, ey - .088 * S, .078 * S + C[2] + .006])], .0085 * S, .6, 9, peak=.3, root=.6, ref=(0, ey - .05, C[2]), col=int(r.integers(0, 2))) for sg in (-1, 1)]
    return h
def stubble(c, k):  # a shaven shadow or a short beard painted on the jaw
    def m(im, gl, q):
        X, Y, Z, ax = q['X'], q['Y'], q['Z'], q['ax']; y = Y - q['EY']; S = q['EX'] / .0385; low = ss(-.060 * S, -.072 * S, y - .22 * np.maximum(0, ax - .02 * S)); side = ss(.062 * S, .074 * S, ax) * ss(.0, -.03 * S, y) * ss(-.01, .03, Z); mu = np.exp(-((y + .0520 * S) / .0042 / S)**2) * ss(.030 * S, .020 * S, ax); gap = ss(1.0, .55, np.hypot(ax / (.017 * S), (y + .0635 * S) / (.0050 * S))); b = np.clip(np.maximum.reduce([low, side * .9, mu]) - gap, 0, 1) * ss(-.03, .01, Z); im = mixc(im, hexc(c), b * k); return im, gl
    return m
# ---- who is who ---------------------------------------------------------------------------------------
def oldmark(fn): return lambda im, gl, q: fn(im, gl, {**q, 'Y': q['Y'] - q['EY'] + 1.5235, 'mixc': mixc, 'hexc': hexc, 'ss': ss, 'rx': q['ax'], 'ry': q['Y'] - q['EY'] + 1.5235})
def scar(im, gl, q): X, Y = q['X'], q['Y'] - q['EY']; d = np.abs((X + .036) * .92 + (Y + .002) * .38); im = mixc(im, hexc('#8a4636'), ss(.0016, .0004, d) * ss(.034, .030, np.abs(Y + .004)) * q['fr'] * .8); im = mixc(im, hexc('#c8402a'), sum(ss(.0018, .0008, np.abs(Y + .036 + .0070 * j)) for j in range(3)) * ss(.013, .011, np.abs(np.abs(X) - .052)) * q['fr'] * .9); return im, gl
def both_(*fs):
    def m(im, gl, q):
        for f in fs: im, gl = f(im, gl, q)
        return im, gl
    return m
def scalp(c, y=.060): return lambda im, gl, q: (mixc(im, hexc(c), ss(y - .004, y + .010, q['Y'] - q['EY'] + .10 * np.maximum(0, q['ax'] - .03)) * .95), gl)  # short hair where the locks are drawn back
def aged(k=1.):  # a kind old face: smile lines, soft bags, crow's feet
    def m(im, gl, q):
        X, Y, ax = q['X'], q['Y'] - q['EY'], q['ax']; S = q['EX'] / .0385; c = hexc('#9a5a40'); L = lambda x0, y0, x1, y1, w=.0011, b=0.: (lambda t: ss(w * S, w * .25 * S, np.abs(ax - (x0 + (x1 - x0) * t + b * np.sin(np.pi * t)) * S)) * ss(-.04, .12, t) * ss(1.04, .8, t))((Y / S - y0) / (y1 - y0)); g = L(.0135, -.031, .0285, -.058, .0013, .003) * .85 + L(.0110, -.066, .0190, -.074, .0009) * .4
        e = np.hypot((ax - q['EX']) / (.0215 * S), (Y + .0040 * S) / (.0205 * S)); g = g + ss(.085, .02, np.abs(e - 1)) * (Y < -.012 * S) * .55
        for d in (-.010, -.002, .006): t = (ax / S - .060) / .012; g = g + ss(.0010 * S, .0003 * S, np.abs(Y - (d * (1 + 1.2 * t) - .004) * S)) * ss(0, .2, t) * ss(1, .5, t) * .7
        for y0 in (.048, .057): g = g + ss(.0010 * S, .0003 * S, np.abs(Y - (y0 + .0022 * np.cos(ax / S * 70)) * S)) * ss(.040 * S, .022 * S, ax) * .35
        return mixc(im, c, np.clip(g * k * .62, 0, 1) * (q['Z'] > 0)), gl
    return m
TAIL = [(0, 0, 0), (0, .030, -.050), (0, -.055, -.112), (0, -.180, -.128), (0, -.320, -.112), (0, -.45, -.080)]
PEOPLE = {
 'nowara': dict(base='A', fn=lambda: heroes.nowara(), hc=('#c84a68', '#ff9a4a', '#ffd6e4'), face=dict(skin='#e8b48e', tilt=.09, eh=1.03, bw=1.7), hair=lambda s: H_knot(s, [(0, .080, -.098)], 6, tail=('pn', TAIL, 22, .050, .026), side=((-66, .05, .017), (66, .05, .017)))),
 'saqr': dict(base='C', fn=lambda: heroes.saqr(), hc=('#1b3a32', '#3fa07c', '#b8f0d8'), face=dict(skin='#f6cdae', eh=.92, tilt=.10), hair=lambda s: H_men(s, 9, spikes=.55, length=1.30, crown=((-10, 66, -20, 34, -34, 4, .034, .026), (8, 66, 16, 36, 26, 8, .034, .024), (-22, 62, -38, 30, -52, -4, .030, .024)))),
 'sakhr': dict(base='C', fn=lambda: heroes.sakhr(), hc=('#2e2624', '#7a6250', '#d8c0a8'), face=dict(skin='#a8744f', eh=.80, bw=3.2, jaw=.010, jw=.12, mark=both_(scalp('#231d1b'), stubble('#2a1f1b', .75))), body=dict(head=.98), hair=lambda s: beard(H_knot(s, [(0, .118, -.050)], 4, front='A', n=34, az0=14, buns=.030, w=.021), s, L=.050, n=17)),
 'kusuf': dict(base='C', fn=lambda: heroes.kusuf(), hc=('#1a122c', '#9a3cf0', '#c8a0ff'), face=dict(skin='#dccbe8', eh=.92, tilt=.14, lw=1.9, eglow=.6), hair=lambda s: H_long(s, 5, length=1.02, spread=.92, bangs='C')),
 'dab3': dict(base='C', fn=lambda: heroes.dab3(), hc=('#54301c', '#e08a3c', '#ffd8a8'), face=dict(skin='#c98d60', eh=.86, tilt=.13, bw=2.9, jaw=.008, jw=.08, mark=both_(scar, stubble('#4a2f1e', .30))), hair=lambda s: H_men(s, 12, spikes=1.6, puff=.016, length=1.25, crown=((-8, 60, -14, 48, -16, 30, .060, .030), (8, 60, 14, 48, 18, 30, .062, .030), (0, 62, 0, 52, 2, 34, .070, .028)))),
 'rasool': dict(base='C', fn=lambda: heroes.rasool(), hc=('#2a1c3c', '#ff6aa8', '#d8b8f8'), face=dict(skin='#e4d6ee', eh=.98, lw=1.8, bw=1.8), head=.90, hair=lambda s: _hood(s)),
 'ramad': dict(base='A', fn=lambda: heroes.ramad(), hc=('#dfe8f4', '#7fc0f4', '#ffffff'), face=dict(skin='#ffe6dc', browc='#a8b6cc', tilt=.07, lashc='#2a2848'), hair=lambda s: H_long(s, 7, length=.96, bangs='A')),
 'sohail': dict(base='C', fn=lambda: heroes2.sohail(), hc=('#ccd6de', '#5fd8d8', '#ffffff'), face=dict(skin='#b07a56', browc='#aab4bc', eh=.94), hair=lambda s: H_men(s, 21, spikes=.35, length=1.75, crown=((-6, 66, -20, 38, -32, 2, .036, .026), (6, 66, 20, 38, 32, 2, .036, .026), (-18, 62, -40, 30, -54, -12, .032, .024), (18, 62, 40, 30, 54, -12, .032, .024)))),
 'abur': dict(base='A', fn=lambda: heroes2.abur(), hc=('#33201a', '#ff9a4a', '#ffd0a0'), face=dict(skin='#c98c62', tilt=.08), hair=lambda s: H_long(s, 22, length=.56, bangs='A')),
 'ghumaisa': dict(base='A', fn=lambda: heroes2.ghumaisa(), hc=('#c8bee6', '#8f9cff', '#ffffff'), face=dict(skin='#fbe8e4', browc='#a89cc8', lashc='#3a3060'), hair=lambda s: H_long(s, 23, length=1.10, bangs='B', tails=True)),
 'king': dict(base='C', fn=lambda: heroes3.king(), hc=('#12141f', '#2f95ff', '#a8d0ff'), face=dict(skin='#e2d3cc', eh=.86, tilt=.13, lw=1.9, bw=2.8), hair=lambda s: H_long(s, 31, length=.95, spread=1.05, bangs='C')),
 'n_zahra': dict(base='A', fn=lambda: npc9.zahra(), hc=('#cfc6c0', '#f2ece6', '#ffffff'), face=dict(skin='#c99068', eh=.84, browc='#b8aca4', mark=aged(1.)), hair=lambda s: H_edge(s, 3)),
 'n_rayhana': dict(base='A', fn=lambda: npc9.rayhana(), hc=('#2a1814', '#7a4a34', '#e8c8a8'), face=dict(skin='#c08258', tilt=.09, lw=1.8), hair=lambda s: None),
 'n_sokoon': dict(base='A', fn=lambda: npc9.sokoon(), hc=('#d0ccd0', '#ffffff', '#ffffff'), face=dict(skin='#e6bd9c', eh=.84, browc='#c9c4c4', mark=aged(.8)), hair=lambda s: None),
 'n_omran': dict(base='C', fn=lambda: npc9.omran(), hc=('#241812', '#4a3224', '#c8a888'), face=dict(skin='#b27a54', mark=stubble('#2a1c16', .80)), hair=lambda s: H_edge(s, 4, 'C') and None),
 'n_misbah': dict(base='C', fn=lambda: npc9.misbah(), hc=('#2a1a14', '#5a3a2a', '#c8a888'), face=dict(skin='#a26a46', eh=.88, mark=stubble('#3a2820', .50)), hair=lambda s: None),
 'n_yam': dict(base='C', fn=lambda: npc9.yam(), hc=('#eae4da', '#ffffff', '#ffffff'), face=dict(skin='#aa704c', eh=.80, browc='#efe9df', bw=3.2, mark=both_(aged(.9), stubble('#e8e2d8', .8))), hair=lambda s: beard(Hair9(s, 2), s, L=.085, n=17, w=.018)),
 'n_borai': dict(base='C', fn=lambda: npc9.borai(), hc=('#54453c', '#8a7464', '#d8c8b8'), face=dict(skin='#a06c4c', eh=.78, bw=3.4, jaw=.010, jw=.12, mark=both_(aged(.6), stubble('#5a4a42', .8))), hb=-3., under='#5a2a20', hair=lambda s: beard(Hair9(s, 3), s, L=.070, n=17, w=.018)),
 'n_hind': dict(base='A', fn=lambda: npc9.hind(), hc=('#4a2a1e', '#c8763c', '#ffd8b0'), face=dict(skin='#dca27a', eh=1.10, ew=1.05, bl=.22), head=1.12, hair=lambda s: H_knot(s, [(.082, .070, -.050), (-.082, .070, -.050)], 3, tail=('p', [(0, 0, 0), (.040, .004, -.006), (.066, -.050, -.010), (.066, -.120, -.008), (.050, -.185, 0)], 12, .026, .020), side=((-68, .0, .015), (68, .0, .015)))),
 'n_sabr': dict(base='A', fn=lambda: npc9.sabr(), hc=('#46241c', '#a8502c', '#ffc8a0'), face=dict(skin='#d89a72'), hair=lambda s: H_knot(s, [(0, .015, -.140)], 4, buns=.046, side=((-64, .04, .017), (64, .04, .017)))),
 'n_manar': dict(base='A', fn=lambda: npc9.manar(), hc=('#c0764a', '#f0b070', '#fff0d8'), face=dict(skin='#ecbf9e', browc='#8a5a4a'), hair=lambda s: H_long(s, 6, length=.84, bangs='A')),
 'n_luli': dict(base='A', fn=lambda: npc9.luli(), hc=('#dc6e90', '#ffc0d0', '#ffffff'), face=dict(skin='#dca580', browc='#c86a86', bl=.18), hair=lambda s: H_knot(s, [(.078, .078, -.058), (-.078, .078, -.058)], 5, buns=.040, side=((-66, .02, .016), (66, .02, .016)))),
 'n_aida': dict(base='A', fn=lambda: npc9.aida(), hc=('#3a1c1c', '#b0402c', '#ffb8a0'), face=dict(skin='#d0946c', eh=.94, tilt=.10, bw=2.0), hair=lambda s: H_bob(s, 7, length=.78, flick=.10)),
 'n_ghareeb': dict(base='C', fn=lambda: npc9.ghareeb(), hc=('#241a18', '#5a4a48', '#c8b8b8'), face=dict(skin='#b07a56', mark=stubble('#1c1412', .42)), hair=lambda s: H_men(s, 11, spikes=.45, length=1.15)),
 'n_naseem': dict(base='C', fn=lambda: npc9.naseem(), hc=('#5a3622', '#c88a4c', '#ffe0b8'), face=dict(skin='#e2b48e', eh=1.0, bw=2.0, jaw=.0), head=.96, hair=lambda s: H_men(s, 13, spikes=.25, length=1.05)),
}
PEOPLE.update({
 'n_salem': dict(base='C', fn=lambda: npc9.salem(), hc=('#4a2a1e', '#b8703c', '#ffd0a0'), face=dict(skin='#c08a62', eh=.92, bw=2.6, mark=stubble('#3a2018', .60)), hair=lambda s: H_men(s, 17, spikes=.30, length=1.25)),
 'n_nour': dict(base='C', fn=lambda: npc9.nour(), hc=('#f4dc9c', '#ffb85a', '#ffffff'), face=dict(skin='#fde6d2', eh=1.12, ew=1.06, bw=1.6, jaw=.0, browc='#e0c078', lashc='#6a4a20', eglow=.9), head=1.10, hair=lambda s: H_men(s, 19, spikes=.7, length=1.30, crown=((-10, 66, -18, 36, -30, 6, .034, .024), (8, 66, 16, 38, 26, 10, .034, .022), (0, 70, 0, 52, 4, 34, .040, .020)))),
 'n_vm1': dict(base='C', fn=lambda: npc9.vm1(), hc=('#2a1a14', '#5a3a2a', '#c8a888'), face=dict(skin='#b88058', mark=stubble('#2a1a14', .6)), hair=lambda s: None),
 'n_vm2': dict(base='C', fn=lambda: npc9.vm2(), hc=('#d8d0c8', '#ffffff', '#ffffff'), face=dict(skin='#a87450', eh=.84, browc='#d0c8c0', bw=2.8, mark=both_(aged(.9), stubble('#d8d0c8', .8))), hb=-3., hair=lambda s: beard(Hair9(s, 6), s, L=.045, n=15, w=.017)),
 'n_vw1': dict(base='A', fn=lambda: npc9.vw1(), hc=('#2a1814', '#7a4a34', '#e8c8a8'), face=dict(skin='#d09a72', tilt=.06), hair=lambda s: None),
 'n_vw2': dict(base='A', fn=lambda: npc9.vw2(), hc=('#5a3626', '#b87848', '#ffe0b8'), face=dict(skin='#e4b28c'), hair=lambda s: H_long(s, 9, length=.62, bangs='A')),
})
def _hood(s): h = Hair9(s, 8); h.strands(pick('B', [0, 1, 2, 3])); h.strands(src_('C'), pick=lambda l: abs(l.az) < 60); tint_cols(h, h.r); return h
def make(n):
    P = PEOPLE[n]; CUR['P'] = P; s = Fit(P['base']).use(); CUR['s'] = s; vb.RAW['skin'] = s.p['skin'].copy(); vb.FACE = {'skin': 'skin'}; oldface.shape = lambda v, o: v
    for m in (kit2, heroes, heroes2, heroes3, npc, npc9): m.Char = C9; m.brush = brush9; m.head_shell = head_shell9
    if 'head' in P: P.setdefault('body', {})['head'] = P['head']
    vb.Body = Body9
    heroes.H9 = (s.EX, s.EY)
    try: r = P['fn']()
    finally: vb.Body = _Body
    c, hd = r[0], (r[2] if n.startswith('n_') else r[3]); c.name = n; mk = c.old.get('skinmark'); h = P['hair'](s); return c, finish(c, s, h, hd, body_paint=(lambda i, f, cl: mk(i, f, c.b)) if mk else None, hband=P.get('hb', .30))
if __name__ == '__main__':
    import traceback, time
    for n in sys.argv[1:]:
        try:
            t0 = time.time(); c, P9 = make(n); a, m, l = (PEOPLE[n]['hc'][0], PEOPLE[n]['hc'][1], PEOPLE[n]['hc'][2]); d = '#%02x%02x%02x' % tuple(int(v * .5) for v in hexc(a)[::-1]); hc = (d, a, l, m); sheet9(c, P9, f'/tmp/c9_{n}_a.png', ((0, None, None), (-.7, None, None), (3.14, None, None)), W=430, H=900, hc=hc); head9(c, P9, f'/tmp/c9_{n}_b.png', (0, -.75), sp=.62, dy=-.06, hc=hc); A, B = cv2.imread(f'/tmp/c9_{n}_a.png'), cv2.imread(f'/tmp/c9_{n}_b.png'); B = cv2.resize(cv2.vconcat([B[:, :520], B[:, 520:]]), (int(520 * 900 / 1240), 900), interpolation=cv2.INTER_AREA); cv2.imwrite(f'/tmp/c9_{n}.png', cv2.hconcat([A, B])); print(n, 'ok', round(time.time() - t0), 's', flush=True)
        except Exception: print('FAIL', n); traceback.print_exc()
