# piping sewn over the open edges of cloth: hides the cut, gives a clean drawn line
import numpy as np
from wear import *
def loops(p):
    g = np.round(p.v / 2e-5).astype(np.int64); _, first, inv = np.unique(g, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); T = inv[p.t]; T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 2] != T[:, 0])]
    E = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); key = np.sort(E, 1); _, i2, m = np.unique(key, axis=0, return_inverse=True, return_counts=True); b = E[m[i2.ravel()] == 1]; nx = {}
    for a, c in b: nx.setdefault(a, []).append(c)
    out = []
    while nx:
        a0 = next(iter(nx)); L = [a0]; a = a0
        while a in nx:
            l = nx[a]; c = l.pop(); 
            if not l: del nx[a]
            if c == a0: break
            L.append(c); a = c
        if len(L) > 12: out.append(first[np.array(L)])
    return out
def cords(p, r=.0045, keep=None, sm=30, step=.005, flat=.75, lift=.0, m=8, inset=.0):
    N0 = vb.vnormals(p.v, p.t); C0 = None; res = []
    for L in loops(p):
        V = p.v[L].astype(float); W = p.w[L].astype(float); N = N0[L].astype(float); ln = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.concatenate([V, V[:1]]), axis=0), axis=1))]; n = max(24, int(ln[-1] / step)); q = np.linspace(0, ln[-1], n, endpoint=False)
        R = lambda A: np.stack([np.interp(q, ln, np.r_[A[:, k], A[:1, k]]) for k in range(A.shape[1])], 1); V, W, N = R(V), R(W), R(N)
        for _ in range(sm): V = V * .5 + (np.roll(V, 1, 0) + np.roll(V, -1, 0)) * .25; W = W * .5 + (np.roll(W, 1, 0) + np.roll(W, -1, 0)) * .25
        for _ in range(sm * 2): N = N * .5 + (np.roll(N, 1, 0) + np.roll(N, -1, 0)) * .25
        N = nrm(N); D = nrm(np.roll(V, -1, 0) - np.roll(V, 1, 0)); N = nrm(N - D * (N * D).sum(1)[:, None]); B = np.cross(D, N); k = np.ones(n, bool) if keep is None else keep(V)
        if not k.any(): continue
        segs = [np.arange(n + 1) % n] if k.all() else []
        if not segs:
            s0 = int(np.argmin(k)); o = (np.arange(n) + s0) % n; kk = k[o]; e = np.flatnonzero(np.diff(np.r_[0, kk.astype(int), 0])); segs = [o[a:c] for a, c in zip(e[::2], e[1::2]) if c - a > 6]
        for s in segs:
            a = np.linspace(0, 2 * np.pi, m, endpoint=False); t = np.ones(len(s)) if k.all() else np.minimum(1, np.minimum(np.arange(len(s)), np.arange(len(s))[::-1]) / 4 + .25); v = V[s][:, None] + B[s][:, None] * (np.cos(a) * r)[None, :, None] * t[:, None, None] + N[s][:, None] * ((np.sin(a) * r * flat)[None, :, None] * t[:, None, None] + lift); i = (np.arange(len(s) - 1)[:, None] * m + np.arange(m)[None]).ravel(); j = (np.arange(len(s) - 1)[:, None] * m + (np.arange(m)[None] + 1) % m).ravel()
            T = np.concatenate([np.stack([i, i + m, j], 1), np.stack([j, i + m, j + m], 1)]).astype(np.int32); v = v.reshape(-1, 3).astype(F); nn = vb.vnormals(v, T); cn = np.repeat(V[s], m, 0)
            if (nn * (v - cn)).sum() < 0: T = T[:, ::-1]; nn = -nn
            res.append(Part(v, T, np.full((len(v), 2), .5), np.repeat(W[s], m, 0), nn, {'pos': v.copy()}))
    return res
