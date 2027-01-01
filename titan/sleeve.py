"""Armour laid along a body: places are given as (how far along the line, angle round it). 0 is the back, a quarter turn the left side, a half turn the belly."""
from sculpt import *
class Sleeve:
    def __init__(s, clay, P, up=(0, 1, 0), n=90, m=64, reach=.8, soft=1.5, keep=None):
        from scipy.ndimage import gaussian_filter
        s.c = clay; s.P = crom(P, n); s.T, s.U, _ = frames(s.P, up if np.ndim(up) == 1 else (0, 1, 0)); s.U = s.U if np.ndim(up) == 1 else (lambda q: norm(q - (q * s.T).sum(1, keepdims=True) * s.T))(np.stack([np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(up)), np.asarray(up, float)[:, k_]) for k_ in range(3)], 1)); s.W = np.cross(s.U, s.T); s.W *= np.sign(s.W[:, 0].sum() or 1); s.n, s.m = n, m; an = np.linspace(-np.pi, np.pi, m, endpoint=False); s.an = an; d = np.cos(an)[None, :, None] * s.U[:, None] + np.sin(an)[None, :, None] * s.W[:, None]; r = np.linspace(.01, reach, 110); X = s.P[:, None, None] + d[:, :, None] * r[:, None]; f = clay.at(X.reshape(-1, 3)).reshape(n, m, len(r)); out = f > 0; k = np.where(out.any(2), out.argmax(2), len(r) - 1); R = r[k]
        s.R = gaussian_filter(R, soft, mode=('nearest', 'wrap')); s.len = np.linalg.norm(np.diff(s.P, axis=0), axis=1).sum()
    def at(s, u, a, off=0.):
        u = np.clip(np.asarray(u, float), 0, 1) * (s.n - 1); a = np.asarray(a, float); i = np.clip(u.astype(int), 0, s.n - 2); f = (u - i)[..., None]; L = lambda q: q[i] * (1 - f) + q[i + 1] * f; p, U, W = L(s.P), norm(L(s.U)), norm(L(s.W)); k = ((a + np.pi) / (2 * np.pi) * s.m) % s.m; j = k.astype(int) % s.m; g = k - np.floor(k); j2 = (j + 1) % s.m; f = f[..., 0]; r = (s.R[i, j] * (1 - g) + s.R[i, j2] * g) * (1 - f) + (s.R[i + 1, j] * (1 - g) + s.R[i + 1, j2] * g) * f; return p + (np.cos(a)[..., None] * U + np.sin(a)[..., None] * W) * (r + off)[..., None]
    def dir(s, u, a): i = int(np.clip(u, 0, 1) * (s.n - 1)); return norm(np.cos(a) * s.U[i] + np.sin(a) * s.W[i]), s.T[i]
class Dome:
    """half a shell: u runs from the back rim (0) to the front rim (1), the angle runs to the sides"""
    def __init__(s, c, r, n=90, pw=1.): s.c0 = np.asarray(c, float); s.r = r; s.n = n; s.pw = pw; s.P = np.stack([np.zeros(n), np.full(n, c[1] - r[1] * .4), c[2] + np.linspace(-r[2], r[2], n) * .5], 1)
    def at(s, u, a, off=0.): u, a, off = np.broadcast_arrays(np.asarray(u, float), np.asarray(a, float), np.asarray(off, float)); t = u * np.pi; q = np.sin(np.clip(t, 0, np.pi)) ** s.pw; d = np.stack([np.sin(a) * q, np.cos(a) * q, -np.cos(t)], -1); return s.c0 + d * (np.array(s.r) + off[..., None])
def lay(sl, U_, A_, lift, thick=.022, rim=.012, **k):
    """a plate from nets of (along, angle)"""
    net = sl.at(U_, A_, lift); c = net.reshape(-1, 3).mean(0); i = int(np.clip(U_.mean(), 0, 1) * (sl.n - 1)); o = sl.P[i]
    class C:
        def grad(q, X): return norm(X - o)
    p = plate(C(), net, thick, 0, rim, snapit=False, **k); return p
def tile(sl, u0, u1, a, w, lift=(.012, .05), nu=6, nv=5, tip=2.2, shift=0., keel=.012, belly=1., **k):
    """a pointed leaf: root at u0, point at u1, half width w (radians)"""
    t = np.linspace(0, 1, nu)[:, None]; v = np.linspace(-1, 1, nv)[None]; wd = w * np.clip((1 - t ** tip), .0, 1) ** (1 / 1.25) * (.86 + .28 * np.sin(np.pi * np.clip(t * 1.3, 0, 1)) * belly) + .012; return lay(sl, u0 + (u1 - u0) * (t + 0 * v), a + shift * t + wd * v, lift[0] + (lift[1] - lift[0]) * t ** 1.5 + keel * (1 - np.abs(v)) * np.ones_like(t), **k)
def blade(P, w, th=.20, n=12, up=(0, 1, 0), mat='plate', bone=None, name='blade', sides=4):
    """a sword of armour: a sharp ridge down each face, two cutting edges"""
    p = sweep(P, np.asarray(w, float), np.array([[th, 0], [0, 1], [-th, 0], [0, -1]]) if sides == 4 else np.array([[th, 0], [th * .62, .55], [0, 1], [-th * .62, .55], [-th, 0], [-th * .62, -.55], [0, -1], [th * .62, -.55]]), n=n, up=up, mat=mat, bone=bone, name=name); p.x['hard'] = 1; return p
def tongue(root, d, L, w, bend=(0, .3, 0), side=None, s=.16, seg=11, th=.26, barbs=2, mat='flame', bone=None, name='mane', rng=None, turn=1, prof=(.42, .86, 1, .92, .70, .40, 0)):
    """a tongue of fire: one long S with little tongues leaving its edges. Gives a list of pieces"""
    rng = rng or np.random.default_rng(0); root, d, bend = A(*root), norm(A(*d)), A(*bend); sd = norm(np.cross(d, A(0, 1, .02)) if side is None else A(*side) - (A(*side) @ d) * d); u = np.linspace(0, 1, 9); ph = rng.uniform(-.12, .12); wav = np.sin((u * 1.25 + ph) * 2 * np.pi * .8) * s * u ** .7 * turn; P = root + d * (L * u * (1 - .12 * u))[:, None] + bend * (L * u ** 2)[:, None] + sd * (wav * L)[:, None]; R = np.interp(u, np.linspace(0, 1, len(prof)), prof) * w; nrm = norm(np.cross(sd, d)); sec = np.array([[th, 0], [th * .55, .62], [0, 1], [-th * .55, .62], [-th, 0], [-th * .55, -.62], [0, -1], [th * .55, -.62]]); out = [sweep(P, R, sec, n=seg, up=nrm, mat=mat, bone=bone, name=name)]
    for b in range(barbs):
        k = (.20 + .21 * b if barbs > 2 else .22 + .26 * b) + rng.uniform(-.04, .04); i = k * 8; j = int(i); q = P[j] * (1 - i + j) + P[j + 1] * (i - j); t = norm(P[j + 1] - P[j]); g = (1 if b % 2 else -1) * turn; r = np.interp(k, u, R); o = norm(np.cross(nrm, t)) * g; e = norm(t * .80 + o * .62); l = L * (.40 - .08 * b) * rng.uniform(.85, 1.15); v = np.linspace(0, 1, 6); Pb = q + o * r * .30 + e * (l * v)[:, None] + (t * .30 - o * .22) * (l * v ** 2)[:, None]; pb = sweep(Pb, np.interp(v, [0, .2, .5, 1], [.62, .66, .48, 0]) * min(w, r * 1.05), sec * [.8, 1], n=6, up=nrm, mat=mat, bone=bone, name=name); pb.x['a0'] = k * .8; pb.x['flex'] = 1.; out.append(pb)
    for q in out: q.x['flex'] = float(np.clip(L / .95, .10, 1.3))
    return out
def split(V, F, crease=42.):
    """corners shared by faces that meet at a sharp angle are cut apart, so edges stay crisp. Gives (old corner of each new one, faces, normals)"""
    k = np.round(V / 1e-5).astype(np.int64); _, inv = np.unique(k, axis=0, return_inverse=True); inv = inv.ravel(); a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; fn = np.cross(b - a, c - a); u = norm(fn); cs = np.cos(np.radians(crease)); at_ = {}
    for f in range(len(F)):
        for j in range(3): at_.setdefault(inv[F[f, j]], []).append(f)
    new = {}; old = []; N = []; G = np.zeros_like(F)
    for f in range(len(F)):
        for j in range(3):
            fs = at_[inv[F[f, j]]]; s_ = [g for g in fs if u[g] @ u[f] > cs]; n = norm(fn[s_].sum(0)); key = (F[f, j], tuple(np.round(n, 2)))
            if key not in new: new[key] = len(old); old.append(F[f, j]); N.append(n)
            G[f, j] = new[key]
    return np.array(old), G, np.array(N)
