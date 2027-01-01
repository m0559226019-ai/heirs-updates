"""From sculpture to game model: halves are unwrapped and packed, painted texel by texel, then boned and written out."""
import numpy as np, math, cv2, json, time
from numba import njit, prange
from scipy.spatial import cKDTree
import xatlas, pyfqmr
from sculpt import *
T0 = time.time()
def say(*a): print(f'[{time.time() - T0:6.1f}]', *a, flush=True)
def hexc(h): h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])
def mixc(a, b, k): k = np.asarray(k)[..., None]; return a * (1 - k) + b * k
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def ramp(t, stops): t = np.asarray(t); xs = [s[0] for s in stops]; cs = np.array([hexc(s[1]) if isinstance(s[1], str) else s[1] for s in stops]); return np.stack([np.interp(t, xs, cs[:, i]) for i in range(3)], -1)
# --- noise in space, seamless everywhere
_rng = np.random.default_rng(7); _G = _rng.random((64, 64, 64)).astype(np.float32)
@njit(parallel=True, fastmath=True, cache=True)
def _noise(P, G, out):
    n = 64
    for i in prange(len(P)):
        x, y, z = P[i, 0], P[i, 1], P[i, 2]; xi, yi, zi = math.floor(x), math.floor(y), math.floor(z); fx, fy, fz = x - xi, y - yi, z - zi; fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy); fz = fz * fz * (3 - 2 * fz); a, b, c = int(xi) % n, int(yi) % n, int(zi) % n; a1, b1, c1 = (a + 1) % n, (b + 1) % n, (c + 1) % n
        v00 = G[a, b, c] * (1 - fx) + G[a1, b, c] * fx; v10 = G[a, b1, c] * (1 - fx) + G[a1, b1, c] * fx; v01 = G[a, b, c1] * (1 - fx) + G[a1, b, c1] * fx; v11 = G[a, b1, c1] * (1 - fx) + G[a1, b1, c1] * fx; out[i] = (v00 * (1 - fy) + v10 * fy) * (1 - fz) + (v01 * (1 - fy) + v11 * fy) * fz
def noise(P, f=1., oct=1, seed=0.):
    P = np.asarray(P, np.float64).reshape(-1, 3); s = np.zeros(len(P)); a, t = 1., 0.; o = np.empty(len(P))
    for k in range(oct): _noise(P * f * 2 ** k + 17.3 * (k + 1) + seed * 31.7, _G, o); s += o * a; t += a; a *= .5
    return s / t
# --- halves of clay -> low mesh with the true normals of the clay
def half(clay, tris, name, mat='hide', dens=1., snapx=True):
    V, F, I = clay.mesh(); keep = (V[F][:, :, 0] >= -1e-6).all(1); F = F[keep]; u, inv = np.unique(F, return_inverse=True); V, I, F = V[u], I[u], inv.reshape(-1, 3); hi = (V.copy(), F.copy())
    m = pyfqmr.Simplify(); m.setMesh(V, F); m.simplify_mesh(target_count=tris, aggressiveness=4, preserve_border=False, border_weight=60., verbose=False) if False else m.simplify_mesh(target_count=tris, aggressiveness=4, preserve_border=True, verbose=False); v, f, _ = m.getMesh(); v = np.asarray(v, float); f = np.asarray(f, int); v[np.abs(v[:, 0]) < clay.h * .30, 0] = 0
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; ok = np.linalg.norm(np.cross(b - a, c - a), axis=1) > 1e-9; f = f[ok]; q = Part(v, f, None, mat, None, name); q.x.update(clay=clay, dens=dens, hi=hi, free=1); a, b, c = v[f[0]]; n = clay.grad(((a + b + c) / 3)[None])[0]
    if np.dot(np.cross(b - a, c - a), n) < 0: q.F = f[:, ::-1]
    return q
def unwrap(q, pad=4):
    N = q.x['clay'].grad(q.V).astype(np.float32); at = xatlas.Atlas(); at.add_mesh(q.V.astype(np.float32), q.F.astype(np.uint32), N); co = xatlas.ChartOptions(); co.max_iterations = 3; co.normal_deviation_weight = 1.2; co.max_cost = 4.; po = xatlas.PackOptions(); po.padding = pad; po.bilinear = True; po.resolution = 1024; at.generate(co, po); vm, f, uv = at[0]; q.V = q.V[vm]; q.F = f.astype(int); q.uv = uv.astype(float) * [at.width, at.height]; q.size = np.array([at.width, at.height], float); q.tpm = at.texels_per_unit; q.charts = at.chart_count; return q
# --- packing rectangles, tall ones first, into the lowest place they fit
def pack(sz, W):
    sky = np.zeros(W, int); order = np.argsort(-sz[:, 1] * 1e4 - sz[:, 0]); pos = np.zeros((len(sz), 2), int); step = 4
    for i in order:
        w, h = int(math.ceil(sz[i, 0] / step) * step), int(math.ceil(sz[i, 1] / step) * step); w = min(w, W); k = W // step; s = sky[::step]; ww = w // step; from_ = np.lib.stride_tricks.sliding_window_view(s, ww).max(1); x = int(np.argmin(from_)); y = from_[x]; pos[i] = x * step, y; sky[x * step:x * step + w] = y + h
    return pos, sky.max()
@njit(parallel=False, fastmath=True, cache=True)
def _raster(uv, F, ID, B, W, H):
    for t in range(len(F)):
        a, b, c = F[t]; x0, y0 = uv[a]; x1, y1 = uv[b]; x2, y2 = uv[c]; d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(d) < 1e-9: continue
        for y in range(max(0, int(min(y0, y1, y2)) - 1), min(H, int(max(y0, y1, y2)) + 2)):
            for x in range(max(0, int(min(x0, x1, x2)) - 1), min(W, int(max(x0, x1, x2)) + 2)):
                px, py = x + .5, y + .5; w1 = ((px - x0) * (y2 - y0) - (x2 - x0) * (py - y0)) / d; w2 = ((x1 - x0) * (py - y0) - (px - x0) * (y1 - y0)) / d; w0 = 1 - w1 - w2
                if w0 > -1e-4 and w1 > -1e-4 and w2 > -1e-4: ID[y, x] = t; B[y, x, 0] = w0; B[y, x, 1] = w1; B[y, x, 2] = w2
                elif ID[y, x] < 0 and w0 > -.6 and w1 > -.6 and w2 > -.6 and min(w0, w1, w2) * math.sqrt(abs(d)) > -1.6: ID[y, x] = t; B[y, x, 0] = w0; B[y, x, 1] = w1; B[y, x, 2] = w2
def tangents(V, F, uv, N):
    a, b, c = F.T; e1, e2 = V[b] - V[a], V[c] - V[a]; d1, d2 = uv[b] - uv[a], uv[c] - uv[a]; r = d1[:, 0] * d2[:, 1] - d2[:, 0] * d1[:, 1]; r = np.where(np.abs(r) < 1e-12, 1e-12, r); t = (e1 * d2[:, 1:] - e2 * d1[:, 1:]) / r[:, None]; bt = (e2 * d1[:, :1] - e1 * d2[:, :1]) / r[:, None]; ar = np.linalg.norm(np.cross(e1, e2), axis=1)[:, None]; t = norm(t) * ar; bt = norm(bt) * ar; T_ = np.zeros_like(V); B_ = np.zeros_like(V)
    for i in (a, b, c): np.add.at(T_, i, t); np.add.at(B_, i, bt)
    T_ = T_ - (T_ * N).sum(1, keepdims=True) * N; bad = np.linalg.norm(T_, axis=1) < 1e-9; T_[bad] = np.cross(N[bad], A(.31, .8, .5)); T_ = norm(T_); s = np.where((np.cross(N, T_) * B_).sum(1) < 0, -1., 1.); return T_, s
# --- scales, tufts, feathers: tiles that follow a flow over the skin and lie on one another
def scatter(V, F, rfun, seed=0, over=26):
    rng = np.random.default_rng(seed); a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; ar = np.linalg.norm(np.cross(b - a, c - a), axis=1) / 2; rr = rfun((a + b + c) / 3); w = ar / rr ** 2; n = int(w.sum() * over / 3); t = rng.choice(len(F), n, p=w / w.sum()); u = rng.random((n, 2)); fl = u.sum(1) > 1; u[fl] = 1 - u[fl]; P = a[t] + (b[t] - a[t]) * u[:, :1] + (c[t] - a[t]) * u[:, 1:]; R = rfun(P); keep = _darts(P, R, R.max()); return P[keep], R[keep], t[keep]
@njit(cache=True)
def _darts(P, R, rm):
    lo = np.array([P[:, k].min() for k in range(3)]); d = np.array([int((P[:, k].max() - lo[k]) / rm) + 3 for k in range(3)]); head = np.full(d[0] * d[1] * d[2], -1); nx = np.full(len(P), -1); keep = np.zeros(len(P), np.bool_)
    for i in range(len(P)):
        g = [int((P[i, k] - lo[k]) / rm) + 1 for k in range(3)]; ok = True
        for x in range(g[0] - 1, g[0] + 2):
            for y in range(g[1] - 1, g[1] + 2):
                for z in range(g[2] - 1, g[2] + 2):
                    if x < 0 or y < 0 or z < 0 or x >= d[0] or y >= d[1] or z >= d[2]: continue
                    j = head[(x * d[1] + y) * d[2] + z]
                    while j >= 0:
                        if (P[i, 0] - P[j, 0]) ** 2 + (P[i, 1] - P[j, 1]) ** 2 + (P[i, 2] - P[j, 2]) ** 2 < (.5 * (R[i] + R[j])) ** 2: ok = False; break
                        j = nx[j]
                    if not ok: break
                if not ok: break
            if not ok: break
        if ok: keep[i] = True; h = (g[0] * d[1] + g[1]) * d[2] + g[2]; nx[i] = head[h]; head[h] = i
    return keep
@njit(parallel=True, fastmath=True, cache=True)
def _tiles(P, NB, C, R, D, S, Nn, ln, wd, tip, tilt, dome, O, ID):
    for i in prange(len(P)):
        bh = -1e9; bi = -1; be = 0.; ba = 0.; bb = 0.
        for k in range(NB.shape[1]):
            j = NB[i, k]
            if j < 0 or j >= len(C): continue
            x, y, z = P[i, 0] - C[j, 0], P[i, 1] - C[j, 1], P[i, 2] - C[j, 2]; r = R[j]; a = (x * D[j, 0] + y * D[j, 1] + z * D[j, 2]) / r; b = (x * S[j, 0] + y * S[j, 1] + z * S[j, 2]) / r; c = abs(x * Nn[j, 0] + y * Nn[j, 1] + z * Nn[j, 2]) / r
            if c > 1.2: continue
            t = a / ln; w = abs(b) / wd
            if t > 0: q = (t ** tip + w ** tip) ** (1. / tip)
            else: q = max(w, -t / 1.15)
            if q >= 1: continue
            h = tilt * t + dome * (1 - w * w) * (1 - .3 * t)
            if h > bh: bh = h; bi = j; be = 1 - q; ba = t; bb = b / wd
        if bi < 0: O[i, 0] = -tilt; O[i, 1] = 0; O[i, 2] = -1; O[i, 3] = 0; ID[i] = -1
        else: O[i, 0] = bh; O[i, 1] = be; O[i, 2] = ba; O[i, 3] = bb; ID[i] = bi
def tiles(P, C, R, D, Nn, ln=1.05, wd=.72, tip=2., tilt=.30, dome=.10, k=14):
    """for each point of skin: height (in tile sizes), distance to the edge, place along and across the tile, which tile"""
    S = np.cross(Nn, D); _, nb = cKDTree(C).query(P, k=k, workers=-1); O = np.empty((len(P), 4)); ID = np.empty(len(P), int); _tiles(P, nb.astype(np.int64), C, R, D, S, Nn, ln, wd, tip, tilt, dome, O, ID); return O[:, 0], O[:, 1], O[:, 2], O[:, 3], ID
