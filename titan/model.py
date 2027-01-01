"""The model as a whole: halves, plates, locks, their atlas, their paint, their bones."""
from bake import *
from bake import _raster
import scipy.sparse as sp, scipy.sparse.linalg as spl
from trimesh.ray.ray_pyembree import RayMeshIntersector
import trimesh
def flatten(p):  # lay a plate flat without stretching its angles; its middle line becomes the s axis
    nu, nv = p.grid; n = nu * nv; V = p.V[:n]; F = gridF(nu, nv); a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; e = b - a; l = np.linalg.norm(e, axis=1) + 1e-12; x = e / l[:, None]; z = norm(np.cross(e, c - a)); y = np.cross(z, x); x2, y2 = ((c - a) * x).sum(1), ((c - a) * y).sum(1); ar = np.sqrt(np.abs(l * y2)) + 1e-9; m = len(F); r = np.arange(m)
    Wr = np.stack([x2 - l, -x2, l], 1) / ar[:, None]; Wi = np.stack([y2, -y2, 0 * l], 1) / ar[:, None]; R = np.repeat(r, 3); C = F.ravel(); M1 = sp.csr_matrix((Wr.ravel(), (R, C)), (m, n)); M2 = sp.csr_matrix((Wi.ravel(), (R, C)), (m, n)); M = sp.bmat([[M1, -M2], [M2, M1]]).tocsc(); mid = nv // 2; i0, i1 = mid, (nu - 1) * nv + mid; L = np.linalg.norm(np.diff(V.reshape(nu, nv, 3)[:, mid], axis=0), axis=1).sum(); pins = [i0, i1, i0 + n, i1 + n]; val = np.array([0, L, 0, 0]); free = np.setdiff1d(np.arange(2 * n), pins); Af = M[:, free]; rhs = -M[:, pins] @ val; sol = spl.spsolve((Af.T @ Af + sp.eye(len(free)) * 1e-9).tocsc(), Af.T @ rhs); X_ = np.zeros(2 * n); X_[pins] = val; X_[free] = sol; st = np.stack([X_[:n], X_[n:]], 1)
    B = lambda G: np.concatenate([G[0, :-1], G[:-1, -1], G[-1, :0:-1], G[:0:-1, 0]]); bs = B(st.reshape(nu, nv, 2)); d = np.roll(bs, -1, 0) - np.roll(bs, 1, 0); o = np.stack([d[:, 1], -d[:, 0]], 1); o /= np.linalg.norm(o, axis=1, keepdims=True) + 1e-9; o *= np.sign((o * (bs - st.mean(0))).sum()); k = (len(p.V) - n) // len(bs); rim = p.x.get('rimw', .014); p.st = np.vstack([st] + [bs + o * rim * q for q in (.7, 1.2, 1.9, 2.8)[:k]]); p.x['border'] = bs; return p
# --- filigree: spirals that fill any shape, joined by stems, the same on both sides of the middle line
def filigree(border, ppm=1100, inset=.030, rmax=.060, rmin=.0085, seed=0, axis=True, gems=1, lw=1.):
    rng = np.random.default_rng(seed); b = np.asarray(border); lo = b.min(0) - .03; hi = b.max(0) + .03; W, H = (np.ceil((hi - lo) * ppm).astype(int) + 1); S = 4; toP = lambda q: ((np.asarray(q) - lo) * ppm); mask = np.zeros((H, W), np.uint8); cv2.fillPoly(mask, [np.round(toP(b) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); D0 = cv2.distanceTransform((mask > 127).astype(np.uint8), cv2.DIST_L2, 5) / ppm; free = D0 - inset; yy, xx = np.mgrid[0:H, 0:W]; sx, ty = xx / ppm + lo[0], yy / ppm + lo[1]; line = np.zeros((H * S, W * S), np.uint8); gem = np.zeros((H * S, W * S), np.uint8); done = []
    P_ = lambda q: tuple(np.round(toP(q) * S * 16).astype(int)); dots = lambda q, r, im, v=255: cv2.circle(im, P_(q), int(max(1, r * ppm * S * 16)), int(v), -1, cv2.LINE_AA, 4)
    def stroke(pts, ws, im=line):
        for (q, w) in zip(pts, ws): dots(q, w, im)
    def leaf(q, d, side, L, w):  # a half palm leaf: leaves the stem, swells, curls to a point
        m = 18; u = np.linspace(0, 1, m); nrm = np.array([-d[1], d[0]]) * side; p = q + d * L * (u * (1 - .25 * u))[:, None] + nrm * L * (.62 * u ** 1.6)[:, None]; stroke(p, w * np.sin(np.pi * np.clip(u * .92 + .08, 0, 1)) ** .75 * (1 - .35 * u) + .0004)
    def spiral(c, r, a0, tw):
        n = int(80 + r * 2600); t = np.linspace(0, 1, n); an = a0 + tw * t * 2 * np.pi * 1.7; rr = r * .72 * (1 - t) ** .78 + r * .085; pts = np.stack([c[0] + np.cos(an) * rr, c[1] + np.sin(an) * rr], 1); stroke(pts, lw * r * (.050 * (1 - t) + .026) + .0006); dots(pts[-1], r * .105, line); f_ = norm(np.gradient(pts, axis=0))
        for i in range(6):
            k = .02 + .098 * i; j = int(k * n); leaf(pts[j], f_[j], -tw, r * (.50 - .045 * i), r * .062)
            if i % 2 and i < 5: leaf(pts[j], f_[j], tw, r * .30, r * .045)
        return pts
    for it in range(60):
        f = np.where(ty >= -1e-6, free, -1) if axis else free; j = np.argmax(f - .15 * np.abs(sx - b[:, 0].mean()) * (it == 0)); y, x = divmod(j, W); r = f[y, x]
        if r < rmin: break
        c = np.array([sx[y, x], ty[y, x]])
        if axis and c[1] < r * .62: c[1] = 0.; r = min(r, rmax * 1.0); on = True
        else: on = False; r = min(r, rmax); 
        if not on and axis and c[1] < r * 1.02: c[1] = min(r * 1.02, c[1] + r * .3)
        if on and len([1 for q in done if q[2]]) < gems and r > .022: dots(c, r * .40, gem); [dots(c + np.array([np.cos(a), np.sin(a)]) * r * .56, r * .055, line) for a in np.linspace(0, 2 * np.pi, 16, endpoint=False)]; [stroke(c + np.array([np.cos(a), np.sin(a)]) * np.linspace(.66, .98, 10)[:, None] * r, r * .10 * np.sin(np.pi * np.linspace(.15, 1, 10))) for a in np.linspace(0, 2 * np.pi, 8, endpoint=False)]
        elif on:  # a lotus on the middle line
            o = c - np.array([r * .82, 0]); stroke(o + np.array([1., 0]) * np.linspace(0, 1, 26)[:, None] * r * 1.55, r * .15 * np.sin(np.pi * np.linspace(.03, 1, 26)) ** .7); dots(o, r * .10, line)
            for q_ in (-1, 1): [leaf(o + np.array([r * (.05 + .16 * k), 0]), norm(np.array([1., q_ * (1.5 - .42 * k)])), -q_, r * (.78 - .10 * k), r * (.085 - .012 * k)) for k in range(3)]
        else:
            par = min(done, key=lambda q: np.linalg.norm(q[0] - c) - q[1]) if done else None; a0 = np.arctan2(*(par[0] - c)[::-1]) if par else rng.uniform(0, 6.28); tw = -par[3] if par else 1
            if par is not None and not par[2]:
                d = c - par[0]; e = norm(d); s0, s1 = par[0] + e * par[1] * .74, c - e * r * .74; u = np.linspace(0, 1, 16)[:, None]; pt = s0 + (s1 - s0) * u + np.array([-e[1], e[0]]) * np.sin(np.pi * u) * np.linalg.norm(s1 - s0) * .18; [stroke(pt * [1, q_], np.full(16, lw * min(r, par[1]) * .050 + .0006)) for q_ in ((1, -1) if axis else (1,))]
            for s in ((1, -1) if axis else (1,)): spiral(c * [1, s], r, a0 * s, tw * s)
        done.append((c, r, on, -1 if len(done) % 2 else 1))
        for s in ((1, -1) if axis else (1,)): free = np.minimum(free, np.hypot(sx - c[0], ty - c[1] * s) - r * 1.03)
    f = lambda im: cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; return dict(lo=lo, ppm=ppm, line=f(line), gem=f(gem), n=len(done))
def at(img, o, st, blur=0):
    g = img if not blur else cv2.GaussianBlur(img, (0, 0), blur); q = (st - o['lo']) * o['ppm']; H, W = g.shape; x = np.clip(q[:, 0], 0, W - 1.001); y = np.clip(q[:, 1], 0, H - 1.001); a, b = x.astype(int), y.astype(int); u, v = x - a, y - b; return (g[b, a] * (1 - u) + g[b, a + 1] * u) * (1 - v) + (g[b + 1, a] * (1 - u) + g[b + 1, a + 1] * u) * v
class Isl: pass
class Model:
    def __init__(s, name, bones, W=2048, H=2048, warp=None): s.name = name; s.bones = bones; s.bi = {b[0]: i for i, b in enumerate(bones)}; s.W, s.H = W, H; s.L = []; s.isl = {}; s.warp = warp; s.dens = {}
    def wv(s, p, V): return s.warp(p, V) if s.warp else V
    def add(s, p, both=0): p.x['both'] = both; s.L.append(p); return p
    def layout(s, dens, strips=4, sizes=None):
        """an island for every free half and every plate; things of one name share one; locks share a few strips"""
        rng = np.random.default_rng(3); I = s.isl
        for p in s.L:
            if p.x.get('free'): unwrap(p); k = p.name; w, h = p.size / p.tpm; p.x['uvm'] = p.uv / p.tpm; sz = (w, h)
            elif p.x.get('top'): p.x.setdefault('rimw', .014); flatten(p); k = p.x.get('key', p.name); p.x['uvm'] = p.st; sz = None
            else:
                n, m = p.grid; k = p.x.get('key', p.name); ring_ = p.V[:n * m].reshape(n, m, 3); per = np.linalg.norm(np.diff(ring_, axis=1), axis=2).sum(1); per = per.mean() * .6 + per.max() * .4; ln = np.linalg.norm(np.diff(ring_[:, 0], axis=0), axis=1).sum() + 1e-6; s0 = p.st[:, 0] / max(1e-9, p.st[:, 0].max()); t0 = p.st[:, 1].copy()
                if p.mat in ('flame', 'fur', 'hair', 'feather'): k = f"{p.x.get('key', p.mat)}{rng.integers(strips)}"
                if len(p.st) > n * m: t0[n * m:] = .5
                if 'a0' in p.x: s0 = p.x['a0'] + (1 - p.x['a0']) * s0
                if p.x.get('rep'): q = s0 * p.x['rep'] * 2; s0 = np.abs((q + 1) % 2 - 1); ln /= p.x['rep'] * 2
                p.x['ab'] = np.stack([s0, t0], 1); sz = (ln, per)
            i = I.get(k)
            if i is None: i = I[k] = Isl(); i.key = k; i.mat = p.mat; i.parts = []; i.sz = np.zeros(2); i.dens = dens.get(k, dens.get(p.name, dens.get(p.mat, 1.)))
            i.parts.append(p); p.x['isl'] = k
            if sz is None:
                lo = p.st.min(0); p.x['uvm'] = p.st - lo; p.x['lo'] = lo; sz = p.st.max(0) - lo
                p.x['sz'] = sz
                if 'key' in p.x: p.x['ab'] = p.x.pop('uvm') / sz
            i.sz = np.maximum(i.sz, sz)
        ks = list(I); base = np.array([I[k].sz for k in ks]); dn = np.array([I[k].dens for k in ks])[:, None]; lo_, hi_ = 1., 6000.
        for _ in range(24):
            d = (lo_ + hi_) / 2; px = np.ceil(base * dn * d) + 12; px = np.maximum(px, 20); ok = px[:, 0].max() <= s.W
            if ok: _, h = pack(px, s.W); ok = h <= s.H
            if ok: lo_ = d
            else: hi_ = d
        d = lo_; px = np.maximum(np.ceil(base * dn * d) + 12, 20); pos, h = pack(px, s.W); s.d = d; say(f'{s.name}: atlas density', round(d), 'texels per metre, filled to', h, 'of', s.H, 'islands', len(ks))
        for i_, k in enumerate(ks):
            i = I[k]; i.pos = pos[i_] + 6; i.px = px[i_] - 12; i.d = d * float(dn[i_, 0])
            for p in i.parts: p.uv = i.pos + (p.x['uvm'] * i.d if 'uvm' in p.x else p.x['ab'] * i.px)
    def wn(s, p, N):  # normals through the same change of place
        e = 1e-3; o = np.zeros((1, 3)); J = np.stack([(s.warp(p, o + e * np.eye(3)[k]) - s.warp(p, o))[0] / e for k in range(3)], 1); return norm(N @ np.linalg.inv(J))
    def raster(s):
        W, H = s.W, s.H; s.ID = np.full((H, W), -1, np.int32); s.BC = np.zeros((H, W, 3), np.float32); s.own = np.full((H, W), -1, np.int16); V, F, N, ST, O, n = [], [], [], [], [], 0
        for j, k in enumerate(s.isl):
            i = s.isl[k]; i.j = j; p = i.parts[0]; i.p = p; v = s.wv(p, p.V); p.Vw = v; i.shared = len(i.parts) > 1; nn = p.x['clay'].grad(p.V) if p.x.get('free') else vnorm(p.V, p.F); 
            if s.warp is not None: nn = s.wn(p, nn)
            V.append(v); F.append(p.F + n); N.append(nn); ST.append(p.st if not p.x.get('free') else np.zeros((len(p.V), 2))); O.append(np.full(len(p.F), j)); n += len(p.V)
        s.aV, s.aF, s.aN, s.aST = np.vstack(V), np.vstack(F), np.vstack(N), np.vstack(ST); O = np.concatenate(O); uv = np.vstack([i.p.uv for i in s.isl.values()]); s.aU = uv; V0 = np.vstack([i.p.V for i in s.isl.values()]); _raster(uv.astype(np.float64), s.aF.astype(np.int64), s.ID, s.BC, W, H); s.own = np.where(s.ID >= 0, O[s.ID], -1); s.T, s.sg = tangents(s.aV, s.aF, uv, s.aN); say('raster', int((s.ID >= 0).sum() / 1e3), 'k texels')
        for k, i in s.isl.items():
            i.m = s.own == i.j; ys, xs = np.nonzero(i.m); i.ys, i.xs = ys, xs; t = s.ID[ys, xs]; w = s.BC[ys, xs]; f = s.aF[t]; g = lambda A_: np.einsum('ij,ijk->ik', w, A_[f]); i.P = g(V0); i.Pw = g(s.aV); i.N = norm(g(s.aN)); i.st = g(s.aST); q = np.stack([xs + .5, ys + .5], 1) - i.pos; i.ab = q / i.px; i.m2 = q / i.d; i.free = bool(i.p.x.get('free')); i.f = f; i.w = w
            if i.p.x.get('top'): x0, y0 = i.pos - 6; x1, y1 = (i.pos + i.px + 6).astype(int); k_ = i.px / i.p.x['sz'] if 'key' in i.p.x else np.array([i.d, i.d]); dd = float(np.sqrt(k_[0] * k_[1])); poly = (i.p.x['border'] - i.p.x['lo']) * k_ + 6; im = np.zeros((int(y1 - y0), int(x1 - x0)), np.uint8); cv2.fillPoly(im, [np.round(poly * 16).astype(np.int32)], 255, cv2.LINE_8, 4); D = (cv2.distanceTransform((im > 0).astype(np.uint8), cv2.DIST_L2, 5) - cv2.distanceTransform((im == 0).astype(np.uint8), cv2.DIST_L2, 5)) / dd; i.ed = D[np.clip(ys - y0, 0, D.shape[0] - 1), np.clip(xs - x0, 0, D.shape[1] - 1)]; i.border = i.p.x['border']
    def assemble(s):  # both sides, everything: for shadows and for the finished mesh
        out = []
        for p in s.L:
            q = Part(s.wv(p, p.V), p.F, p.st, p.mat, p.bone, p.name, p.grid, p.x); q.uv = p.uv; q.of = p; q.mir = 0; out.append(q)
            if p.x.get('free') and not p.x.get('whole') or p.x['both']: r = Part(q.V * A(-1, 1, 1), q.F[:, ::-1], p.st, p.mat, p.bone, p.name, p.grid, p.x); r.uv = p.uv; r.of = p; r.mir = 1; out.append(r)
        return out
    def occlusion(s, rays=22, step=2, far=1.1, soft=('flame', 'fur', 'feather')):
        L = s.assemble(); G = [(q.V, q.F) for q in L if q.name not in ('halo', 'ray', 'ray2', 'whisker')]; V = np.vstack([g[0] for g in G]); n = np.cumsum([0] + [len(g[0]) for g in G]); F = np.vstack([g[1] + n[k] for k, g in enumerate(G)]); rc = RayMeshIntersector(trimesh.Trimesh(V, F, process=False), scale_to_box=False); s.ao = np.ones((s.H, s.W), np.float32); rng = np.random.default_rng(2); sel = np.zeros((s.H, s.W), bool); sel[::step, ::step] = 1; sel &= s.ID >= 0; ys, xs = np.nonzero(sel); f = s.aF[s.ID[ys, xs]]; w = s.BC[ys, xs]; P = np.einsum('ij,ijk->ik', w, s.aV[f]); N = norm(np.einsum('ij,ijk->ik', w, s.aN[f])); occ = np.zeros(len(P)); tot = 0.
        for r in range(rays): d = rng.normal(size=P.shape); d = norm(norm(d) + N * 1.03); up = .55 + .45 * np.clip(d[:, 1] + .3, 0, 1); h = rc.intersects_any(P + N * .010 + d * .004, d); occ += (~h) * up; tot += up
        a = np.zeros((s.H, s.W), np.float32); wt = np.zeros_like(a); a[ys, xs] = occ / tot; wt[ys, xs] = 1; k = step * 1.3; own = s.own.astype(np.float32); s.ao = np.where(s.ID >= 0, cv2.GaussianBlur(a, (0, 0), k) / np.maximum(1e-4, cv2.GaussianBlur(wt, (0, 0), k)), 1); 
        for i in s.isl.values():  # what many share cannot carry the shade of one place
            if i.shared: s.ao[i.ys, i.xs] = .55 + .45 * s.ao[i.ys, i.xs] if i.mat not in soft else 1.
        say('occlusion', len(P)); return s.ao
