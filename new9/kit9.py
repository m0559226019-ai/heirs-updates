"""People, second generation. The bodies, faces and hair strands start from the VRoid Project's open samples (free to change, share and sell);
proportions, hair styles, eyes, skin, every garment, ornament and colour are this game's own."""
import sys, os
sys.path[:0] = ['/home/claude/new9', '/home/claude/base']; os.chdir('/home/claude/base')
import numpy as np, cv2, json
import vb, hair2, wear, face, fin, src
from vb import F, Part, BN, BI, ss, nrm, clamp
from face import hexc, mixc, raster
from wear import Ink, band, star4, starN, star8, nz
WD, SZ = 4096, 2048
ROLES = ('skin', 'mouth', 'white', 'iris', 'hi', 'lash', 'line', 'brow')
MORPH = {'blink': 'EYE_Close', 'open': 'MTH_A', 'ang': 'MTH_Angry', 'joy': 'MTH_Joy', 'bang': 'BRW_Angry', 'bsad': 'BRW_Sorrow', 'shout': 'MTH_O'}
def join(ps):  # several parts as one
    o = np.r_[0, np.cumsum([len(p.v) for p in ps])]; ks = set(ps[0].f).intersection(*[p.f for p in ps[1:]]) if len(ps) > 1 else set(ps[0].f)
    return Part(np.concatenate([p.v for p in ps]), np.concatenate([p.t + a for p, a in zip(ps, o)]), np.concatenate([p.uv for p in ps]), np.concatenate([p.w for p in ps]), np.concatenate([p.n for p in ps]), {k: np.concatenate([p.f[k] for p in ps]) for k in ks})
class Base:  # one sample person, opened up
    def __init__(s, k):
        s.k = k; s.m, s.o, s.jt = src.people(k); s.tx = {r: s.m.tex(l[0][0]) for r, l in s.o.items()}; s.p = {r: join([q for _, q in l]) for r, l in s.o.items() if r != 'hair'}
        s.J = {a: s.jt['J_Bip_C_' + n] for a, n in (('hips', 'Hips'), ('spine', 'Spine'), ('chest', 'Chest'), ('neck', 'Neck'), ('head', 'Head'))}
        for d in 'LR': s.J.update({a + d: s.jt[f'J_Bip_{d}_{n}'] for a, n in (('cl', 'Shoulder'), ('ar', 'UpperArm'), ('fo', 'LowerArm'), ('ha', 'Hand'), ('fi', 'Middle1'), ('fj', 'Middle2'), ('tb', 'Thumb1'), ('th', 'UpperLeg'), ('sh', 'LowerLeg'), ('ft', 'Foot'))})
        b = s.p['body']; P = np.concatenate([b.v[b.w[:, BI['head']] > .9], s.p['skin'].v]); iy = s.p['iris'].v[:, 1].mean(); P = P[P[:, 1] > iy + .012]; q = np.array([[np.abs(P[np.abs(P[:, 1] - y) < .012][:, 0]).max(), y] for y in np.linspace(iy + .02, P[:, 1].max() - .02, 14)]); cy = q[q[:, 0].argmax(), 1]; z = P[np.abs(P[:, 1] - cy) < .03][:, 2]; s.C = np.array([0, cy, (z.max() + z.min()) / 2]); s.R = np.array([q[:, 0].max(), P[:, 1].max() - cy, np.ptp(z) / 2])
        iv = s.p['iris'].v; s.EX, s.EY = np.abs(iv[:, 0]).mean(), iv[:, 1].mean(); s.hair = [q for _, q in s.o['hair']]
    def use(s):  # hand it to the older tools
        body = s.p['body'].copy(); body.f['raw'] = body.v.copy(); vb.RAW = {'body': shoulders(body, s)}; vb.BODY = 'body'; vb.J0 = s.J; hair2.C0, hair2.R0 = s.C, s.R; vb.JT = s.jt; return s
def shoulders(p, s):  # the samples leave out what their clothes hide: close the gap between trunk and arm with a rounded shoulder
    g = np.round(p.v / 2e-4).astype(np.int64); _, inv = np.unique(g, axis=0, return_inverse=True); inv = inv.ravel(); T = inv[p.t]; E = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); key = np.sort(E, 1); u, m = np.unique(key, axis=0, return_counts=True); bd = u[m == 1]; pos = np.zeros((inv.max() + 1, 3)); pos[inv] = p.v; out = [p]; W0 = np.zeros((inv.max() + 1, p.w.shape[1])); W0[inv] = p.w
    for sg, d in ((1, 'L'), (-1, 'R')):
        A = s.J['ar' + d]; pts = np.unique(bd.ravel()); q = pos[pts]; near = (q[:, 0] * sg > .07) & (np.abs(q[:, 1] - A[1]) < .14) & (q[:, 0] * sg < .33); pts, q = pts[near], q[near]
        if len(pts) < 8: continue
        x = q[:, 0] * sg; cut = np.sort(x); gap = np.argmax(np.diff(cut)); mid = (cut[gap] + cut[gap + 1]) / 2; n = 20; th = np.linspace(0, 2 * np.pi, n, endpoint=False); rings = []
        for side in (x < mid, x >= mid):
            P = q[side]; c = P.mean(0); a = np.arctan2(P[:, 1] - A[1], P[:, 2] - A[2]) % (2 * np.pi); o = np.argsort(a); a, P = a[o], P[o]; aa = np.r_[a - 2 * np.pi, a, a + 2 * np.pi]; rings.append(np.stack([np.interp(th, aa, np.tile(P[:, i], 3)) for i in range(3)], 1))
        a0, a1 = rings; t = np.linspace(0, 1, 7)[:, None, None]; r = lambda P: P - [0, A[1], A[2]]; mx = (np.abs(a0[:, 0]) * (1 - t[..., 0]) + np.abs(a1[:, 0]) * t[..., 0]); v = a0 * (1 - t) + a1 * t; ax = np.array([0, A[1], A[2]]); rad = v - ax; rad[..., 0] = 0; L = np.linalg.norm(rad, axis=2, keepdims=True); bulge = 1 + .13 * np.sin(np.pi * t)**.8 * (1 + .4 * np.sin(th))[None, :, None]; v = v + rad * (bulge - 1); v = v.reshape(-1, 3)
        i = (np.arange(6)[:, None] * n + np.arange(n)[None]).ravel(); j = (np.arange(6)[:, None] * n + (np.arange(n)[None] + 1) % n).ravel(); Tn = np.concatenate([np.stack([i, j, i + n], 1), np.stack([j, j + n, i + n], 1)]); nn = vb.vnormals(v.astype(F), Tn)
        if (nn[:, 1:] * (v - ax)[:, 1:]).sum() < 0: Tn = Tn[:, ::-1]
        w = np.zeros((len(v), p.w.shape[1])); k = np.repeat(np.linspace(0, 1, 7), n); w[:, BI['ar' + d]] = ss(-.2, .7, k); w[:, BI['cl' + d]] = 1 - w[:, BI['ar' + d]]; skin = p.v[:, 0] * sg > .34; ref = np.argmin(np.abs(p.v[:, 0] * sg - .30) + 9 * ~skin * 0); uv = np.repeat(p.uv[ref][None], len(v), 0); q2 = Part(v, Tn, uv, w, None, {'raw': v.astype(F), 'bust': np.zeros(len(v), F), 'fill': np.ones(len(v), F)}); p.f.setdefault('fill', np.zeros(len(p.v), F)); out.append(q2)
    p.f.setdefault('fill', np.zeros(len(p.v), F)); return join(out)
def shape(v, s, o):  # small changes to the sample's face (untouched sample space)
    if not o: return v.astype(np.float64)
    v = v.astype(np.float64).copy(); x, y, z = v.T; sg = np.sign(x + 1e-9); ax = np.abs(x); fr = ss(.0, .05, z); dx, dy = ax - s.EX, y - s.EY; e = np.exp(-((dx / .036)**2 + (dy / .030)**2)**2) * fr; ch = s.EY - .105; low = ss(s.EY - .03, ch, y)
    ny = y + e * dy * (o.get('eh', 1) - 1) + e * dx * o.get('tilt', 0) + e * o.get('ey', 0) - low * o.get('jaw', 0); nx = ax + e * dx * (o.get('ew', 1) - 1) + e * o.get('ex', 0); nx = nx * (1 + low * ss(.012, .06, ax) * o.get('jw', 0)); ck = np.exp(-((y - s.EY + .045) / .028)**2) * ss(.03, .075, ax); nx += ck * o.get('cheek', 0); bk = np.exp(-(((ax - s.EX) / .05)**2 + ((y - s.EY - .034) / .016)**2)) * fr; ny += bk * o.get('by', 0) + bk * dx * o.get('btilt', 0); return np.stack([nx * sg, ny, z], 1)
def faces(b, s, o):  # the face's parts with the expressions the game uses, fitted to a body
    out = {}
    for r in ROLES:
        p = s.p[r]; v0 = shape(p.v, s, o); w = np.zeros_like(p.w); w[:] = p.w; q = Part(b.warp(v0, w), p.t, p.uv.copy(), w, None, {'raw': p.v.copy(), 'src': v0.astype(F)})
        for n, m in MORPH.items(): q.f['m_' + n] = (b.warp(shape(p.v + p.f['m:' + m], s, o), w) - q.v).astype(F)
        q.n = p.n.copy(); out[r] = q
    return out
# ---------- eyes ---------------------------------------------------------------------------------
def eyes(o, S=512):  # both irises, S x S each: a deep upper half, a lit crescent below, rings, and the star of the core
    im = np.zeros((S, 2 * S, 4), F); gl = np.zeros((S, 2 * S), F); y, x = np.mgrid[0:S, 0:S].astype(F); x = (x + .5) / S * 2 - 1; y = 1 - (y + .5) / S * 2; W = np.array([255, 255, 255], F)
    for e in (0, 1):
        dk, md, lt, gw = (hexc(h) for h in o['eye'][e % len(o['eye'])]); sx = 1 if e else -1; r = np.hypot(x / .96, y); a = np.arctan2(y, x); t = clamp(y * .5 + .5)
        col = np.broadcast_to(md, (S, S, 3)).copy(); col = mixc(col, lt, ss(.56, .16, t)); col = mixc(col, gw, ss(.30, .02, t) * .55); fib = (.5 + .5 * np.sin(a * 34 + 2 * np.sin(a * 9))) * (.6 + .4 * np.sin(a * 13 + 1)) * ss(.36, .60, r) * ss(.95, .72, r); col = mixc(col, gw, fib * .34 * ss(.70, .2, t)); col = mixc(col, dk, fib[::-1] * .22 * ss(.35, .8, t))
        cr = ss(.90, .78, np.hypot(x / .92, (y + .10) / .84)) * ss(.60, .74, np.hypot(x / .92, (y - .10) / .92)) * ss(.05, -.40, y); col = mixc(col, gw, cr * .75); col = mixc(col, dk * .75, ss(.02, .62, y + .06 * np.cos(x * 3)) * .86)
        rf = ss(.10, -.04, np.hypot(x / .62, (y - .60) / .20) - 1) * ss(.30, .52, y); col = mixc(col, hexc(o.get('eref', '#6f86c8')), rf * .42); rg = ss(.045, .012, np.abs(np.hypot(x / .95, y - .02) - .40)); col = mixc(col, dk * .8, rg * .75); col = mixc(col, dk * .42, ss(.84, .95, r)); col = mixc(col, dk * .6, ss(.76, .90, r) * .35)
        pr = np.hypot(x / .86, y - .02); col = mixc(col, dk * .30, ss(.31, .27, pr)); k = o.get('pupil', 'star')
        if k == 'star': st = star4(x, y - .02, .30, .14); col = mixc(col, gw, ss(.03, -.02, st)); col = mixc(col, W, ss(.0, -.08, st) * .85); gl[:, e * S:(e + 1) * S] += ss(.03, -.02, st)
        elif k == 'slit': col = mixc(col, dk * .2, ss(.02, -.02, np.hypot(x / .20, (y - .02) / .92) - .5)); col = mixc(col, gw, ss(.02, -.02, np.hypot(x / .12, (y + .30) / .20) - .5) * .8)
        else: col = mixc(col, gw, ss(.02, -.02, np.hypot(x / .17, (y + .24) / .26) - .5) * .9)
        im[:, e * S:(e + 1) * S, :3] = col; im[:, e * S:(e + 1) * S, 3] = 255; gl[:, e * S:(e + 1) * S] += cr * .25
    return clamp(im, 0, 255), clamp(gl)
def glints(o, W=512, H=256):  # catchlights on their own small sheet in front of the eye
    im = np.zeros((H, W, 4), F); im[..., :3] = 255; y, x = np.mgrid[0:H, 0:W].astype(F); x = x / W * 2; e = (x >= 1); x = (x % 1) * 2 - 1; y = 1 - y / H * 2
    a = ss(.12, -.10, np.hypot((x + .13) / .085, (y - .22) / .115) - 1); b = ss(.2, -.2, np.hypot((x - .13) / .040, (y + .17) / .048) - 1) * .85; c = ss(.2, -.2, np.hypot((x + .02) / .024, (y - .36) / .026) - 1) * .7; im[..., 3] = clamp(np.maximum.reduce([a, b, c])) * 255; return im
# ---------- the atlas -----------------------------------------------------------------------------
PAGES = dict(face=(0, 0, 1024, 1024), S=(0, 1024, 1024, 1024), iris=(1024, 0, 512, 256), hi=(1024, 256, 512, 256), white=(1536, 0, 256, 128), lash=(1536, 128, 512, 128), line=(1536, 256, 512, 128), brow=(1536, 384, 512, 128), mouth=(1792, 0, 128, 128), hair=(1024, 1024, 512, 1024))
class Char9(wear.Char):
    def __init__(s, name, body, fo):
        s.name = name; s.b = body; s.fo = fo; s.P = []; s.names = list(BN); s.bones = {}; s.chains = {}; s.ends = {}; s.col = np.zeros((SZ, WD, 4), F); s.lm = np.zeros((SZ, WD, 3), F); s.lm[..., 1] = 1; s.core = np.zeros((SZ, WD), bool); s.res = {}; s.free = [(1024, 512, 1024, 512), (1536, 1024, 512, 1024), (2048, 0, 2048, 2048)]
    def add(s, p, paint, where, kind='cloth', ch=None, par='hips', ink=1., ao=1., grow=8):  # where: a page of the body's own uv, or (w, h) for a tile of its own
        if ch: s.rewt(p, ch, par)
        elif not hasattr(p, 'wd'): p.wd = {i: p.w[:, i] for i in range(p.w.shape[1])}
        if isinstance(where, str): x, y, w, h = PAGES[where]; t = (np.zeros(2), np.ones(2))
        else: x, y, w, h = where if len(where) == 4 else s.res.pop(where) if where in s.res else s.tile(*(int(q) for q in where)); lo, hi = p.uv.min(0), p.uv.max(0); pad = np.array([3 / w, 3 / h]); sp = np.maximum(hi - lo, 1e-6) / (1 - 2 * pad); t = (lo - sp * pad, sp)
        ks = sorted(k for k in p.f if not k.startswith('m')); fs = [p.f[k].reshape(len(p.v), -1) for k in ks]; M, m, full = raster(p, w, h, np.concatenate(fs + [p.n], 1), t, grow); o = 0; f = {}
        for k, q in zip(ks, fs): f[k] = M[..., o] if q.shape[1] == 1 else M[..., o:o + q.shape[1]]; o += q.shape[1]
        f['n'] = nrm(M[..., o:o + 3]); r = paint(f, (h, w)); c, me, sh, gl = r.out() if isinstance(r, Ink) else r; S = s.col[y:y + h, x:x + w]; G = s.lm[y:y + h, x:x + w]; CR = s.core[y:y + h, x:x + w]; full = full & (m | ~CR); CR |= m; S[full] = np.dstack([c, np.full((h, w), 255, F)])[full]; G[full] = np.dstack([me, sh, gl])[full]
        p.uv = ((p.uv - t[0]) / t[1] * [w, h] + [x, y]) / [WD, SZ]; p.kind = wear.KIND[kind]; p.ink = ink; p.aok = ao; s.P.append(p); return p
    def solid(s, p, c, metal=0., glow=0., grad=None, ink=1.):
        p.uv = np.stack([clamp((p.v[:, k] - p.v[:, k].min()) / (np.ptp(p.v[:, k]) + 1e-6)) for k in (0, 1)], 1).astype(F); q = s.__dict__.setdefault('sw', {}); key = (c, metal, glow, grad)
        if key not in q: x, y, _, _ = s.tile(16, 16); g = np.linspace(0, 1, 16)[:, None, None]; s.col[y:y + 16, x:x + 16, :3] = hexc(c) if not grad else hexc(c) * (1 - g) + hexc(grad) * g; s.col[y:y + 16, x:x + 16, 3] = 255; s.lm[y:y + 16, x:x + 16] = (metal, 1, glow); q[key] = (x, y)
        x, y = q[key]; p.wd = {i: p.w[:, i] for i in range(p.w.shape[1])}; p.uv = (p.uv * 6 + [x + 5, y + 5]) / [WD, SZ]; p.kind = 0; p.ink = ink; p.aok = 1.; s.P.append(p); return p
def reserve(c, sizes):  # the large tiles take their places first, tallest first, so the small ones fill the gaps
    for i, (w, h) in sorted(enumerate(sizes), key=lambda q: -(q[1][1] * 3 + q[1][0])): c.res[(w, h, i)] = c.tile(w, h)
def crisp(im, W, H): return cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA if im.shape[0] >= H else cv2.INTER_CUBIC).astype(F)
def put_face(c, s, o):  # the face: the sample's soft painting, tinted; our own eyes, brows and marks on it
    b = c.b; f = faces(b, s, o); one = (np.zeros(2), np.ones(2))
    def put(r, im, kind, lm=None, ink=0.):
        x, y, w, h = PAGES[{'skin': 'face'}.get(r, r)]; c.col[y:y + h, x:x + w] = clamp(im, 0, 255); c.lm[y:y + h, x:x + w] = (0, 1, 0) if lm is None else lm; p = f[r]; p.uv = (p.uv * [w, h] + [x, y]) / [WD, SZ]; p.wd = {i: p.w[:, i] for i in range(p.w.shape[1])}; p.kind = wear.KIND[kind]; p.ink = ink; p.aok = 0.; c.P.append(p); return p
    sk = hexc(o['skin']); T = s.tx['skin'].astype(F); T = T[..., :3]; ref = np.median(T[600:660, 480:545].reshape(-1, 3), 0) if s.k == 'A' else np.median(T[380:440, 460:560].reshape(-1, 3), 0); lum = T.mean(2); hairy = ss(120, 70, lum) * (np.mgrid[0:1024, 0:1024][0] < 560) * (np.abs(np.mgrid[0:1024, 0:1024][1] - 512) > ss(90, 330, np.mgrid[0:1024, 0:1024][0].astype(F)) * 0 + np.where(np.mgrid[0:1024, 0:1024][0] < 190, 0, 300)); sat = o.get('warm', 1.)
    k = T / ref; g = k.mean(2, keepdims=True); k = np.clip(g + (k - g) * sat, 0, 1.25); im = sk * k; q = f['skin']; at = np.concatenate([q.f['src'], q.f['raw'], q.n], 1); M, m0, full = raster(q, 1024, 1024, at, grow=24); X, Y, Z = M[..., 0], M[..., 1], M[..., 2]; ax = np.abs(X); fr = ss(.0, .04, Z); wm = hexc(o.get('blush', '#e8806a'))
    im = mixc(im, wm, np.exp(-(((ax - s.EX * 1.42) / .020)**2 + ((Y - s.EY + .038) / .011)**2)) * fr * o.get('bl', .0)); im = mixc(im, wm, np.exp(-((ax / .009)**2 + ((Y - s.EY + .040) / .008)**2)) * fr * o.get('nb', .10)); im = mixc(im, hexc(o['hair']) * .55, hairy)
    gl = np.zeros((1024, 1024), F); cx = dict(X=X, Y=Y, Z=Z, ax=ax, fr=fr, EX=s.EX, EY=s.EY, sk=sk)
    if o.get('mark'): im, gl = o['mark'](im, gl, cx)
    lm = np.dstack([np.zeros_like(gl), sdf(q, s, M), gl]); put('skin', np.dstack([im, np.full(gl.shape, 255, F)]), 'face', lm, .55)
    e, g2 = eyes(o); a = s.tx['iris'][..., 3] > 128; p = f['iris']; U = p.uv.copy()
    for i in (0, 1):
        h = a[:, 512 * i:512 * i + 512]; yy, xx = np.where(h); cx_, cy_ = (xx.min() + xx.max() + 1) / 2 / 1024 + .5 * i, (yy.min() + yy.max() + 1) / 2 / 512; rx, ry = np.ptp(xx) / 2048, np.ptp(yy) / 1024; k = o.get('ir', 1.); m = (p.uv[:, 0] > .5) == bool(i)
        for r in ('iris', 'hi'): P = f[r]; m = (P.f['u0'][:, 0] > .5) == bool(i) if 'u0' in P.f else (P.uv[:, 0] > .5) == bool(i); P.f.setdefault('u0', P.uv.copy()); u = (P.f['u0'][m] - [cx_, cy_]) / [rx * k, ry * k]; P.uv[m] = np.clip(u / 2.12 + .5, .002, .998) * [.5, 1] + [.5 * i, 0]; P.f.setdefault('rr', np.zeros(len(P.v), F))[m] = np.hypot(u[:, 0], u[:, 1])
    S = 512; y, x = np.mgrid[0:S, 0:S].astype(F); r = np.hypot((x + .5) / S * 2 - 1, (y + .5) / S * 2 - 1) * 1.06; e[..., 3] = np.tile(ss(1.0, .985, r), (1, 2)) * 255
    G = np.dstack([np.zeros_like(g2), np.ones_like(g2), g2 * o.get('eglow', .3)]); put('iris', crisp(e, 512, 256), 'eye', crisp(G, 512, 256)); put('hi', crisp(glints(o), 512, 256), 'cut'); w = s.tx['white'].astype(F); w = np.dstack([w[..., :3] * hexc(o.get('white', '#ffffff')) / 255, np.full(w.shape[:2], 255, F)]); put('white', crisp(w, 256, 128), 'eye')
    lc = hexc(o.get('lashc', '#1a1218'))
    for r, W in (('lash', o.get('lw', 1.)), ('line', o.get('lw', 1.)), ('brow', o.get('bw', 1.))):
        t = s.tx[r].astype(F); al = t[..., 3]; al = cv2.resize(al, (2048, 512), interpolation=cv2.INTER_CUBIC); n = int(round((W - 1) * 9)); al = cv2.dilate(al, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * n + 1, 2 * n + 1))) if n > 0 else al; al = cv2.resize(al, (512, 128), interpolation=cv2.INTER_AREA); C = hexc(o.get('browc', o['hair'])) if r == 'brow' else lc; im = np.zeros((128, 512, 4), F); im[..., :3] = C; im[..., 3] = clamp((al - 60) * 1.9, 0, 255)
        if r == 'line': tl = crisp(t, 512, 128)[..., :3].mean(2); warm = ss(60, 130, tl); im[..., :3] = mixc(im[..., :3], sk * [.36, .42, .62], warm * .85)
        put(r, im, 'cut')
    mo = s.tx['mouth'].astype(F); put('mouth', crisp(mo if mo.shape[2] == 4 else np.dstack([mo, np.full(mo.shape[:2], 255, F)]), 128, 128), 'eye'); c.nf = len(ROLES); return f
def sdf(q, s, M):  # for every spot of the face: how far round the light may swing (0 front .. 1 behind) before it falls into shade; the light comes from +x
    X, Y, Z = M[..., 0], M[..., 1], M[..., 2]; N = nrm(M[..., 6:9]); ex, ey = s.EX, s.EY; c = np.array([0, ey - .02, .004]); d = np.stack([X * 1.0, (Y - c[1]) * .35, Z - c[2] + .035], -1); n = nrm(nrm(d) * .80 + N * .20); an = np.linspace(0, np.pi, 37); th = np.zeros(X.shape, F); live = np.ones(X.shape, bool)
    for a in an: l = np.array([np.sin(a), .10, np.cos(a)]); on = (n @ l) > .02; live &= on; th[live] = a / np.pi
    ax = np.abs(X); fr = ss(.03, .06, Z)
    # the side of the nose away from the light darkens first; the cheek under the eye stays lit the longest
    nose = np.exp(-(((X + .010) / .0085)**2 + ((Y - ey + .036) / .016)**2)) * fr * (X < .002); th = th - nose * .16; ck = np.exp(-(((X + .040) / .016)**2 + ((Y - ey + .030) / .015)**2)) * fr; th = th + ck * .10; return cv2.GaussianBlur(clamp(th).astype(F), (0, 0), 7)
# ---------- hair ----------------------------------------------------------------------------------
def hairtex(seed=5, W=512, H=1024, band_=.30, soft=1.):  # four brushed strands side by side. Channels: tone, painted highlight, how near the tip
    r = np.random.default_rng(seed); y, x = np.mgrid[0:H, 0:W].astype(F); v = y / H; k = (x // (W / 4)).astype(int); u = (x / (W / 4)) % 1; tone = np.zeros((H, W), F) + .60; hi = np.zeros((H, W), F); tip = np.zeros((H, W), F)
    def comb(n, lo, hi_, sharp=1.):  # a jagged edge: teeth of uneven width and length across the strand
        c = np.sort(r.uniform(0, 1, n)); c = np.r_[0, c, 1]; a = r.uniform(lo, hi_, len(c)); xs, ys = [], []
        for i in range(len(c) - 1): m = c[i] + (c[i + 1] - c[i]) * r.uniform(.3, .7); xs += [c[i], m]; ys += [a[i] * .25, a[i]]
        return lambda q: np.interp(q, xs + [1], ys + [0])
    for i in range(4):
        m = k == i; q = u[m]; w = v[m]; t = .60 + .12 * ss(.05, .55, w) - .20 * ss(.16, .0, w); e = np.minimum(q, 1 - q); t -= .24 * ss(.085, .0, e)
        for _ in range(8): c = r.uniform(.08, .92); a, b = r.uniform(0, .5), r.uniform(.5, 1); wd = r.uniform(.006, .016); bend = r.uniform(-.05, .05); d = np.exp(-((q - c - bend * w) / wd)**2) * ss(a, a + .1, w) * ss(b, b - .15, w); t -= d * r.uniform(.08, .20)
        for _ in range(7): c = r.uniform(.08, .92); a = r.uniform(0, .6); b = a + r.uniform(.2, .5); wd = r.uniform(.012, .04); d = np.exp(-((q - c) / wd)**2) * ss(a, a + .12, w) * ss(b, b - .15, w); t += d * r.uniform(.05, .13)
        f1, f2, f3, f4 = comb(13, .010, .042), comb(15, .012, .075), comb(12, .02, .09), comb(12, .03, .12); c0 = band_ + r.uniform(-.012, .012); gap = 1 - .9 * np.maximum.reduce([np.exp(-((q - g) / .020)**2) for g in r.uniform(.15, .85, 2)])
        top, bot = c0 - .020 - f1(q), c0 + .022 + f2(q); h = ss(top - .004, top + .004, w) * ss(bot + .004, bot - .004, w) * ss(.07, .13, e) * gap; h = h * (.62 + .38 * ss(c0 + .05, c0 - .02, w)); hi[m] = h if i < 2 else h * 0
        c1 = c0 + .25; h2 = ss(c1 - .03 - f3(q), c1 - f3(q), w) * ss(c1 + .07 + f4(q), c1 + .04 + f4(q), w) * ss(.06, .14, e); hi[m] = np.maximum(hi[m], h2 * .30); t += h2 * .07; tone[m] = t; f5 = comb(9, .05, .30); tip[m] = ss(.46, .92, w + f5(q) * .55 - .10)
    return np.dstack([clamp(tip), clamp(hi), clamp(tone)]) * 255  # stored blue, green, red
class Lock:  # one strand in sample space
    __slots__ = ('v', 'n', 't', 'u', 'T', 'chain', 'tone', 'az', 'root', 'tip', 'col')
class Hair9:
    def __init__(s, base, seed=1): s.b = base; s.r = np.random.default_rng(seed); s.L = []; s.chains = {}
    def on(s, az, el, r=0.): a, e = np.radians(az), np.radians(el); d = np.array([np.sin(a) * np.cos(e), np.sin(e), np.cos(a) * np.cos(e)]); return s.b.C + d * s.b.R + nrm((d / s.b.R)[None])[0] * r
    def strands(s, src, f=None, pick=None, chain=None, tone=1.):  # take the sample's own strands, reshaped by f(v, t, lock) -> v
        off = s.b.C - src.C; sc = s.b.R / src.R
        for q in src.hair:
            l = Lock(); t = q.uv[:, 1]; l.t = (t - t.min()) / np.ptp(t); u = q.uv[:, 0]; l.u = (u - u.min()) / np.ptp(u); l.v = (q.v - src.C) * sc + src.C + off; l.n = q.n.copy(); l.T = q.t; l.chain = chain; l.tone = tone; l.root = l.v[l.t < .06].mean(0); l.tip = l.v[l.t > .94].mean(0); d = l.tip - s.b.C; l.az = np.degrees(np.arctan2(d[0], d[2])); l.col = int(s.r.integers(0, 4))
            if pick and not pick(l): continue
            if f: l.v = f(l.v, l.t, l); l.n = vb.vnormals(l.v.astype(F), l.T)
            s.L.append(l)
        return s
    def lock(s, P, w=.018, th=.34, n=14, peak=.38, root=.5, pw=1.25, chain=None, ref=None, twist=0., tone=1., tip=0., col=None):  # a strand of our own: a flat lens swept along a curve
        c = hair2.spline(P, n); t = np.linspace(0, 1, n); tg = nrm(np.gradient(c, axis=0)); ce = s.b.C if ref is None else np.asarray(ref, float); out = c - ce; out = nrm(out - (out * tg).sum(1)[:, None] * tg)
        if twist: a = np.radians(twist) * t; b0 = np.cross(tg, out); out = out * np.cos(a)[:, None] + b0 * np.sin(a)[:, None]
        bi = np.cross(tg, out); pr = np.where(t < peak, root + (1 - root) * ss(0, peak, t), tip + (1 - tip) * (1 - np.clip((t - peak) / (1 - peak), 0, 1)**pw)); hw = w * pr; S = np.array([[-1, -.15], [-.55, .62], [0, 1], [.55, .62], [1, -.15], [0, -.35]]); m = len(S); l = Lock()
        l.v = (c[:, None] + bi[:, None] * (S[None, :, :1] * hw[:, None, None]) + out[:, None] * (S[None, :, 1:] * (hw * th)[:, None, None])).reshape(-1, 3); l.t = np.repeat(t, m); l.u = np.tile([.02, .26, .5, .74, .98, .5], n); i = np.arange(n - 1)[:, None] * m; j = np.arange(m)[None]; a = (i + j).ravel(); b = (i + (j + 1) % m).ravel(); l.T = np.concatenate([np.stack([a, b, a + m], 1), np.stack([b, b + m, a + m], 1)]); l.n = vb.vnormals(l.v.astype(F), l.T)
        if (l.n * (l.v - np.repeat(c, m, 0))).sum() < 0: l.T = l.T[:, ::-1]; l.n = -l.n
        l.chain = chain; l.tone = tone; l.root, l.tip = c[0], c[-1]; l.az = 0; l.col = int(s.r.integers(0, 4)) if col is None else col; s.L.append(l); return l
    def part(s, body, round_=.45):
        names = list(BN); cb = {}
        for k, pts in s.chains.items(): cb[k] = [len(names) + i for i in range(len(pts) - 1)]; names += [f'{k}{i}' for i in range(len(pts) - 1)]
        V = np.concatenate([l.v for l in s.L]); N = nrm(np.concatenate([l.n for l in s.L])); W = np.zeros((len(V), len(names))); o = 0; U = []; T = []; tone = []; H = body.warp
        for l in s.L:
            n = len(l.v); T.append(l.T + o); U.append(np.stack([(l.u * .94 + .03 + l.col) / 4, l.t * .985 + .005], 1)); tone.append(np.full(n, l.tone))
            if l.chain is None: W[o:o + n, BI['head']] = 1
            else:
                pts = np.asarray(s.chains[l.chain], float); m = len(pts) - 1; ax = nrm((pts[-1] - pts[0])[None])[0]; q = np.clip((l.v - pts[0]) @ ax, 0, None) / ((pts[-1] - pts[0]) @ ax) * m; x = np.clip(q - .5, -1, m - 1.001)
                for a in range(m): W[o:o + n, cb[l.chain][a]] = np.clip(1 - np.abs(x - a), 0, 1)
                W[o:o + n, BI['head']] = np.clip(1 - W[o:o + n].sum(1), 0, 1)
            o += n
        rad = nrm((V - s.b.C) / s.b.R); N = nrm(N * (1 - round_) + rad * round_); w = np.zeros((len(V), len(BN))); w[:, BI['head']] = 1; f = lambda x: body.warp(np.atleast_2d(np.asarray(x, float)), np.eye(len(BN))[[BI['head']] * len(np.atleast_2d(x))])
        p = Part(f(V), np.concatenate(T), np.concatenate(U), W, N, {'tone': np.concatenate(tone).astype(F)}); return p, {k: [f(x)[0] for x in v] for k, v in s.chains.items()}
# ---------- cloth folds lent by the samples' painted garments --------------------------------------
class Folds:  # light and shade of a painted garment, looked up by nearness on the untouched body
    def __init__(s, base, role, size=1024, close=9, sig=46):
        from scipy.spatial import cKDTree
        p = base.p[role]; t = base.tx[role]; al = t[..., 3] > 128 if t.shape[2] == 4 else np.ones(t.shape[:2], bool); g = t[..., :3].astype(F).mean(2); k = t.shape[0] / 2048; ker = np.ones((max(3, int(close * k) | 1),) * 2, np.uint8); g = cv2.morphologyEx(g, cv2.MORPH_CLOSE, ker); g = cv2.morphologyEx(g, cv2.MORPH_OPEN, ker); a = al.astype(F); bl = cv2.GaussianBlur(g * a, (0, 0), sig * k) / np.maximum(cv2.GaussianBlur(a, (0, 0), sig * k), 1e-3); d = np.clip((g - bl) / np.maximum(bl, 14), -.9, .9); sd = d[al].std() + 1e-6; d = np.tanh(d / (sd * 2.2)); h = int(size * t.shape[0] / t.shape[1]); d = cv2.resize(d, (size, h), interpolation=cv2.INTER_AREA)
        M, m, full = raster(p, size, h, np.concatenate([p.v, p.n], 1), grow=0); a = cv2.resize(a, (size, h), interpolation=cv2.INTER_AREA) > .5; m = m & a; s.P = M[..., :3][m]; s.d = d[m]; s.t = cKDTree(s.P)
    def __call__(s, raw, k=5):
        sh = raw.shape[:-1]; q = raw.reshape(-1, 3); d, i = s.t.query(q, k=k, workers=-1); w = 1 / (d + .0015); return ((s.d[i] * w).sum(1) / w.sum(1)).reshape(sh).astype(F)
def shade(i, f, k=.34, hi=.16):  # f in -1..1: hollows take a cool shade, ridges the light
    f = np.asarray(f); lo = np.clip(-f, 0, 1)[..., None]; up = np.clip(f, 0, 1)[..., None]; i.s *= 1 - lo[..., 0] * k * .45; i.col = i.col * (1 - lo * k * np.array([.62, .92, .84], F)) * (1 + up * hi); return i
    f = np.asarray(f); i.s *= 1 - np.clip(-f, 0, 1) * k; i.col = i.col * (1 + np.clip(f, 0, 1)[..., None] * hi - np.clip(-f, 0, 1)[..., None] * k * .55); return i
# ---------- putting it together -------------------------------------------------------------------
def finish(c, s, hair=None, hidden=(), out='/home/claude/new9/out', body_paint=None, hseed=5, hband=.30):
    b, o = c.b, c.fo; d = np.ones(len(b.body.v)) * 9
    for h in hidden: d = np.minimum(d, -(h(b.body.f, b.body) if callable(h) else h))
    body = b.body.copy(); body = body.sub((d[body.t] > 0).any(1)) if len(hidden) else body; T = s.tx['body']
    def pb(f, sh):
        x, y, w, h = PAGES['S']; t = crisp(T[..., :3], w, h); i = Ink(o['skin'], sh); ref = hexc('#fdeedb' if s.k == 'A' else '#ffe0cc'); sk = hexc(o['skin']); g = t.mean(2); isk = ss(118, 150, g); yy, xx = np.mgrid[0:h, 0:w]; nail = (yy > h * .775) & (np.abs(np.abs(xx / w - .5) - .163) < .037) if s.k == 'A' else np.zeros((h, w), bool); t = np.where(nail[..., None], ref, t); isk = np.where(nail, 1, isk); isk = np.where(f['fill'] > .5, 1, isk); r = t / ref; m = r.mean(2, keepdims=True); r = np.where((f['fill'] > .5)[..., None], 1, m + (r - m) * o.get('warm', 1.)); i.col = sk * np.clip(r, 0, 1.2); hd = (f['pos'][..., 1] > b.Q['neck'][1] + .02) & (g < 100); i.col = np.where(hd[..., None], hexc(o['hair']) * .5, i.col); cl = (isk < .5) & ~hd & (f['fill'] < .5); i.col = np.where(cl[..., None], hexc(o.get('under', '#23222e')) * np.clip(g / 60, .6, 1.5)[..., None], i.col); body_paint and body_paint(i, f, cl); return i
    c.P.insert(0, body); c.add(body, pb, 'S', 'skin'); q = c.P.pop(); c.P[0] = q
    if hair is not None:
        hp, hc = hair.part(b); x, y, w, h = PAGES['hair']; c.col[y:y + h, x:x + w] = np.dstack([hairtex(hseed, w, h, hband), np.full((h, w), 255, F)]); c.lm[y:y + h, x:x + w] = (0, 1, 0); hp.uv = (hp.uv * [w, h] + [x, y]) / [WD, SZ]; hp.f['pos'] = hp.v.copy()
        if hc: c.rewt(hp, hc, 'head')
        else: hp.wd = {i: hp.w[:, i] for i in range(hp.w.shape[1])}
        hp.kind = 2; hp.ink = 1.; hp.aok = 1.; c.P.append(hp)
    fp = [p for p in c.P if 'm_blink' in p.f]; parts = fp + [p for p in c.P if 'm_blink' not in p.f]; nf = sum(len(p.v) for p in fp); V = np.concatenate([p.v for p in parts]).astype(F); N = nrm(np.concatenate([p.n for p in parts])).astype(F); U = np.concatenate([p.uv for p in parts]).astype(F); off = np.r_[0, np.cumsum([len(p.v) for p in parts])]; Tr = np.concatenate([p.t + a for p, a in zip(parts, off)]); W = np.zeros((len(V), len(c.names)), F)
    for p, a in zip(parts, off): [W.__setitem__((slice(a, a + len(p.v)), i), w) for i, w in p.wd.items()]
    cat = lambda fn: np.concatenate([np.broadcast_to(np.asarray(fn(p), F), (len(p.v),)) for p in parts]); K = cat(lambda p: p.kind); ink = cat(lambda p: p.ink); ak = cat(lambda p: p.aok); tone = cat(lambda p: p.f.get('tone', 1.)); A = fin.bake(V, N, Tr); A = 1 - (1 - A) * ak
    m = {n: np.concatenate([p.f['m_' + n] if 'm_' + n in p.f else np.zeros_like(p.v) for p in parts]) for n in face.KEEP}; c.pack(); names = c.names; bl = [[n, names.index(c.bones[n][1]) if c.bones[n][1] else -1, *[round(float(q), 4) for q in c.bones[n][0]]] for n in names]
    os.makedirs(out, exist_ok=True); w = fin.write(f'{out}/{c.name}', V, N, U, Tr, W, A, K, ink, tone, bl, c.chains, {k: [round(float(q), 4) for q in v] for k, v in c.ends.items()}, m, nf); c.V, c.T, c.parts = V, Tr, parts
    im = np.clip(c.col, 0, 255).astype(np.uint8); l = np.clip(c.lm * 255, 0, 255).astype(np.uint8); os.makedirs(out + '/full', exist_ok=True); np.savez(f'{out}/full/{c.name}', c=im, l=l); cv2.imwrite(f'{out}/{c.name}.webp', im, [cv2.IMWRITE_WEBP_QUALITY, 92]); cv2.imwrite(f'{out}/{c.name}_l.webp', cv2.resize(l[..., ::-1], (WD // 2, SZ // 2), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 90])
    print(c.name, 'verts', len(V), 'tris', len(Tr), 'KB', w // 1024, 'bones', len(names), 'free', sorted(c.free, key=lambda q: -q[2] * q[3])[:2]); return parts
