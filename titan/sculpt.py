"""A small sculptor's bench: bodies from muscles (distance fields), armour and horns from swept shapes, all with their own local coordinates for painting."""
import numpy as np, numba as nb, math
from numba import njit, prange
from skimage import measure
A = lambda *v: np.array(v, np.float64)
def norm(v): v = np.asarray(v, float); n = np.linalg.norm(v, axis=-1, keepdims=True); return v / np.maximum(n, 1e-12)
def crom(P, n):  # a smooth line through points (any number of columns)
    P = np.asarray(P, float); m = len(P)
    if m == 1: return np.repeat(P, n, 0)
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); d = np.linalg.norm(np.diff(P[:, :3], axis=0), axis=1) + 1e-9; s = np.concatenate([[0], np.cumsum(d)]); t = np.linspace(0, s[-1], n); i = np.clip(np.searchsorted(s, t, 'right') - 1, 0, m - 2); u = ((t - s[i]) / d[i])[:, None]
    a, b, c, e = Q[i], Q[i + 1], Q[i + 2], Q[i + 3]; return .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - e) * u * u + (3 * b - 3 * c + e - a) * u ** 3)
@njit(parallel=True, fastmath=True, cache=True)
def _chain(F, I, lo, h, P, R, FL, U, k, op, pid):
    nx, ny, nz = F.shape; n = len(P)
    for x in prange(nx):
        for y in range(ny):
            for z in range(nz):
                px = lo[0] + x * h; py = lo[1] + y * h; pz = lo[2] + z * h; best = 1e9
                for i in range(n - 1 if n > 1 else 1):
                    j = i + 1 if n > 1 else i
                    ax, ay, az = P[i]; bx, by, bz = P[j]; dx = bx - ax; dy = by - ay; dz = bz - az; L2 = dx * dx + dy * dy + dz * dz
                    qx = px - ax; qy = py - ay; qz = pz - az
                    t = 0. if L2 < 1e-12 else min(1., max(0., (qx * dx + qy * dy + qz * dz) / L2))
                    rx = qx - dx * t; ry = qy - dy * t; rz = qz - dz * t; r = R[i] + (R[j] - R[i]) * t
                    fx = FL[i, 0] + (FL[j, 0] - FL[i, 0]) * t; fy = FL[i, 1] + (FL[j, 1] - FL[i, 1]) * t
                    # squeeze across the side direction and across the third direction
                    ux, uy, uz = U[i]; su = rx * ux + ry * uy + rz * uz; L = math.sqrt(L2) + 1e-12; wx = dx / L; wy = dy / L; wz = dz / L
                    if L2 < 1e-12: wx, wy, wz = 0., 0., 1.
                    vx = wy * uz - wz * uy; vy = wz * ux - wx * uz; vz = wx * uy - wy * ux; sv = rx * vx + ry * vy + rz * vz
                    ex = rx + ux * su * (1. / fx - 1.) + vx * sv * (1. / fy - 1.); ey = ry + uy * su * (1. / fx - 1.) + vy * sv * (1. / fy - 1.); ez = rz + uz * su * (1. / fx - 1.) + vz * sv * (1. / fy - 1.)
                    d0 = math.sqrt(ex * ex + ey * ey + ez * ez); d1 = math.sqrt(rx * rx + ry * ry + rz * rz); sc = d1 / d0 if d0 > 1e-9 else min(fx, fy)
                    d = (d0 - r) * min(max(sc, min(fx, fy)), 1.)
                    if d < best: best = d
                f = F[x, y, z]
                if op == 0:
                    if best < f: I[x, y, z] = pid
                    if k > 0:
                        q = max(k - abs(f - best), 0.) / k; F[x, y, z] = min(f, best) - q * q * q * k * (1. / 6.)
                    else: F[x, y, z] = min(f, best)
                else:
                    if k > 0:
                        q = max(k - abs(f + best), 0.) / k; F[x, y, z] = max(f, -best) + q * q * q * k * (1. / 6.)
                    else: F[x, y, z] = max(f, -best)
class Clay:
    """add(points, radii) lays on a muscle; cut=1 carves. mirror=True does both sides."""
    def __init__(s, lo, hi, h): s.lo = A(*lo); s.h = h; s.n = np.ceil((A(*hi) - s.lo) / h).astype(int) + 1; s.F = np.full(s.n, .5, np.float32); s.I = np.zeros(s.n, np.int16); s.names = ['']
    def add(s, P, R, k=.05, flat=(1, 1), side=(1, 0, 0), n=0, cut=0, mirror=True, name='body'):
        P = np.atleast_2d(np.asarray(P, float)); R = np.atleast_1d(np.asarray(R, float)); m = len(P); R = np.full(m, R[0]) if len(R) == 1 else R; fl = np.asarray(flat, float); fl = np.tile(fl, (m, 1)) if fl.ndim == 1 else fl; sd = np.asarray(side, float); sd = np.tile(sd, (m, 1)) if sd.ndim == 1 else sd
        if n and m > 1: Q = crom(np.hstack([P, R[:, None], fl, sd]), n); P, R, fl, sd = Q[:, :3], Q[:, 3], Q[:, 4:6], Q[:, 6:9]
        if name not in s.names: s.names.append(name)
        pid = s.names.index(name)
        for sg in ((1, -1) if mirror and np.abs(P[:, 0]).max() > 1e-6 else (1,)):
            p = P * A(sg, 1, 1); u = sd * A(sg, 1, 1)
            if len(p) > 1: w = norm(np.gradient(p, axis=0)); u = u - (u * w).sum(1, keepdims=True) * w; bad = np.linalg.norm(u, axis=1) < 1e-3; u[bad] = np.cross(w[bad], A(0, 1, .01))
            u = norm(u); m9 = (R * np.maximum(1, fl.max(1))).max() + k + 3 * s.h; a = np.clip(np.floor((p.min(0) - m9 - s.lo) / s.h).astype(int), 0, s.n - 1); b = np.clip(np.ceil((p.max(0) + m9 - s.lo) / s.h).astype(int) + 1, 1, s.n)
            if (b <= a).any(): continue
            sl = tuple(slice(i, j) for i, j in zip(a, b)); _chain(s.F[sl], s.I[sl], s.lo + a * s.h, s.h, p, R, fl, u, float(k), int(cut), pid)
        return s
    def smooth(s, it=1):
        from scipy.ndimage import uniform_filter
        for _ in range(it): s.F = uniform_filter(s.F, 3)
        return s
    def mesh(s):
        V, F, N, _ = measure.marching_cubes(s.F, 0., spacing=(s.h,) * 3); F = F[:, ::-1]; ix = np.clip(np.round(V / s.h).astype(int), 0, s.n - 1); V = V + s.lo; return V, F, s.I[ix[:, 0], ix[:, 1], ix[:, 2]]
    def at(s, P):  # distance at any points
        from scipy.ndimage import map_coordinates
        return map_coordinates(s.F, ((np.asarray(P) - s.lo) / s.h).T, order=1, mode='nearest')
    def grad(s, P, e=None):
        e = e or s.h * 1.5; P = np.asarray(P, float); g = np.stack([s.at(P + e * A(*v)) - s.at(P - e * A(*v)) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))], 1); return norm(g)
    def snap(s, P, off=0., it=8, D=None):  # draw points onto the skin (or a little above it)
        P = np.array(P, float)
        for _ in range(it): d = s.at(P) - off; P -= (s.grad(P) if D is None else D) * d[:, None] * .9
        return P
def vnorm(V, F): a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; n = np.cross(b - a, c - a); N = np.zeros_like(V); [np.add.at(N, F[:, i], n) for i in range(3)]; return norm(N)
class Part:
    """one piece: V, F, st (its own two coordinates, metres where it matters), mat, bone weights later"""
    def __init__(s, V, F, st=None, mat='', bone=None, name='', grid=None, extra=None): s.V = np.asarray(V, float); s.F = np.asarray(F, int); s.st = np.zeros((len(s.V), 2)) if st is None else np.asarray(st, float); s.mat = mat; s.bone = bone; s.name = name; s.grid = grid; s.x = extra or {}
    def mirror(s, bone=None): p = Part(s.V * A(-1, 1, 1), s.F[:, ::-1], s.st, s.mat, bone or s.bone, s.name + "'", s.grid, dict(s.x)); return p
def gridF(nu, nv, wrap=False, flip=False):  # faces of a nu x nv net, rows along u
    F = []; m = nv if wrap else nv - 1
    for i in range(nu - 1):
        for j in range(m): a = i * nv + j; b = i * nv + (j + 1) % nv; c = a + nv; d = b + nv; F += [[a, c, b], [b, c, d]]
    F = np.array(F); return F[:, ::-1] if flip else F
def frames(P, up=(0, 1, 0)):  # a steady set of axes along a line
    T = norm(np.gradient(P, axis=0)); U = np.zeros_like(T); u = np.asarray(up, float); u = u - u @ T[0] * T[0]
    if np.linalg.norm(u) < 1e-3: u = np.cross(T[0], A(1, 0, .1))
    u = norm(u); U[0] = u
    for i in range(1, len(P)): u = u - u @ T[i] * T[i]; u = norm(u); U[i] = u
    return T, U, np.cross(T, U)
def sweep(P, R, prof=None, n=14, sides=10, up=(0, 1, 0), twist=0., cap=True, mat='', bone=None, name=''):
    """a horn, a tooth, a lock of hair: section `prof` (angles -> radius xy) carried along a line"""
    P = np.asarray(P, float); R = np.atleast_1d(np.asarray(R, float)); R = np.full(len(P), R[0]) if len(R) == 1 else R; Q = crom(np.hstack([P, R[:, None]]), n); P, R = Q[:, :3], np.maximum(Q[:, 3], 1e-4); T, U, W = frames(P, up)
    an = np.linspace(0, 2 * np.pi, sides, endpoint=False) if prof is None else None; sec = np.stack([np.cos(an), np.sin(an)], 1) if prof is None else np.asarray(prof, float); m = len(sec); tw = np.linspace(0, twist, n)
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); V = []; st = []; per = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.vstack([sec, sec[:1]]), axis=0), axis=1))])
    for i in range(n):
        c, q = np.cos(tw[i]), np.sin(tw[i]); a = sec[:, :1] * c - sec[:, 1:] * q; b = sec[:, :1] * q + sec[:, 1:] * c; ring = P[i] + (a * U[i] + b * W[i]) * R[i]; V.append(np.vstack([ring, ring[:1]])); st.append(np.stack([np.full(m + 1, s[i]), per / per[-1]], 1))
    V = np.vstack(V); st = np.vstack(st); F = gridF(n, m + 1)
    if cap: V = np.vstack([V, P[:1], P[-1:]]); st = np.vstack([st, [[0, .5]], [[s[-1], .5]]]); k = n * (m + 1); F = np.vstack([F, [[k, j, j + 1] for j in range(m)], [[k + 1, (n - 1) * (m + 1) + j + 1, (n - 1) * (m + 1) + j] for j in range(m)]])
    p = Part(V, F, st, mat, bone, name); p.x['len'] = s[-1]; p.grid = (n, m + 1); return orient(p)
def orient(p):  # faces outward
    a, b, c = p.V[p.F[:, 0]], p.V[p.F[:, 1]], p.V[p.F[:, 2]]; vol = np.einsum('ij,ij->', a, np.cross(b, c))
    if vol < 0: p.F = p.F[:, ::-1]
    return p
def loft(curves, nu, nv, ease=None):  # a net between several lines, each given by a few points
    C = np.stack([crom(c, nv) for c in curves]); return np.stack([crom(C[:, j], nu) for j in range(nv)], 1)
def lens(m=6, th=.42, keel=.0):  # section of a lock of hair or a blade: wide and thin with sharp sides
    a = np.linspace(0, 2 * np.pi, m, endpoint=False); x = np.sin(a) * th * (1 + keel * (np.abs(np.sin(a)) > .9)); y = np.cos(a); return np.stack([x, y], 1)
def lock(root, d, L, w, curl=(0, .25, 0), wave=.12, side=None, seg=9, th=.42, sides=6, mat='flame', bone=None, name='lock', prof=(.45, .95, 1, .82, .5, 0.), lift=0., rng=None, sharp=1.):
    """one tongue of flame or lock of mane: leaves along d, bends toward `curl`, waves sideways"""
    root, d, curl = A(*root), norm(A(*d)), A(*curl); s = norm(np.cross(d, curl if np.linalg.norm(np.cross(d, curl)) > 1e-3 else A(0, 1, .01))) if side is None else norm(A(*side)); n = len(prof); t = np.linspace(0, 1, 7); ph = 0 if rng is None else rng.uniform(-.6, .6); P = np.array([root + d * L * u * (1 - .18 * u) + curl * L * u * u + s * np.sin((u * 1.55 + ph) * np.pi) * wave * L * u for u in t]); R = np.interp(t, np.linspace(0, 1, n), prof) * w
    up = np.cross(s, d); return sweep(P, R, lens(sides, th), n=seg, up=norm(up), mat=mat, bone=bone, name=name)
def greave(P, R, front, arc, nu=10, nv=9, lift=.0, point=(0, 0), thick=.018, mat='plate', bone=None, name='greave', clay=None, off=.016, flare=0.):
    """a guard round the front of a limb: arc = half angle along its length, point = how far the middle runs past each end"""
    P = np.asarray(P, float); n = 12; Q = crom(np.hstack([P, np.asarray(R, float)[:, None], np.asarray(arc, float)[:, None]]), nu); p, r, ar = Q[:, :3], Q[:, 3], Q[:, 4]; T = norm(np.gradient(p, axis=0)); f = np.asarray(front, float); f = norm(f - (T @ f)[:, None] * T); s = np.cross(T, f); v = np.linspace(-1, 1, nv); u = np.linspace(0, 1, nu); net = np.zeros((nu, nv, 3)); L = np.linalg.norm(P[-1] - P[0])
    for i in range(nu):
        for j in range(nv): a = v[j] * ar[i]; k = 1 - abs(v[j]) ** 1.3; net[i, j] = p[i] + (np.cos(a) * f[i] + np.sin(a) * s[i]) * (r[i] * (1 + flare * u[i] ** 3)) + T[i] * (-point[0] * k * (1 - u[i]) ** 2 + point[1] * k * u[i] ** 2) * L
    if clay is not None: net = clay.snap(net.reshape(-1, 3), off).reshape(net.shape) + (net - clay.snap(net.reshape(-1, 3), off).reshape(net.shape)) * .35
    class C:
        def grad(q, X): c = np.repeat(p[:, None], nv, 1).reshape(-1, 3); return norm(X - c)
    return plate(C(), net, thick, 0, thick * .7, mat=mat, bone=bone, name=name, snapit=False)
def join(L):
    V, F, n = [], [], 0
    for p in L: V.append(p.V); F.append(p.F + n); n += len(p.V)
    return np.vstack(V), np.vstack(F)
def plate(clay, net, thick=.03, lift=.012, rim=.014, puff=.0, mat='plate', bone=None, name='', snapit=True, D=None, inset=.75):
    """armour cut to the body: `net` (nu, nv, 3) is laid on the skin, lifted, thickened, its edge turned in and rounded"""
    nu, nv = net.shape[:2]; P = net.reshape(-1, 3); 
    if snapit: P = clay.snap(P, 0., D=D); P = P + clay.grad(P) * np.broadcast_to(np.asarray(lift, float), (nu, nv)).reshape(-1, 1)
    P = P.reshape(nu, nv, 3); du = np.gradient(P, axis=0); dv = np.gradient(P, axis=1); N = norm(np.cross(dv, du)); g = clay.grad(P.reshape(-1, 3)).reshape(nu, nv, 3); N *= np.sign((N * g).sum(-1).mean()) or 1
    su = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P[:, nv // 2], axis=0), axis=1))]); sv = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P[nu // 2], axis=0), axis=1))]); S, TT = np.meshgrid(su, sv, indexing='ij'); u = np.linspace(-1, 1, nu)[:, None]; v = np.linspace(-1, 1, nv)[None]
    top = P + N * (thick + puff * (1 - u ** 2) * (1 - v ** 2))[..., None]; V = [top]; st = [np.stack([S, TT], -1)]
    # the edge: out along the plate, then under
    B = lambda G: np.concatenate([G[0, :-1], G[:-1, -1], G[-1, :0:-1], G[:0:-1, 0]]); bt, bn = B(top), B(N); cen = top.reshape(-1, 3).mean(0); out = bt - cen; out = norm(out - (out * bn).sum(1, keepdims=True) * bn); bs = B(np.stack([S, TT], -1)); m = len(bt); V = top.reshape(-1, 3); stt = st[0].reshape(-1, 2); F = gridF(nu, nv); idx = B(np.arange(nu * nv).reshape(nu, nv)); prev = idx; rings = [(rim * .7, -rim * .35), (rim, -rim), (rim * .55, -thick * inset), (-rim * .5, -thick * 1.02)]
    tri = [F]; base = len(V); VV = [V]; SS = [stt]
    for k, (o, d) in enumerate(rings): VV.append(bt + out * o + bn * d); SS.append(bs + 0 * bs); cur = base + k * m + np.arange(m); q = np.arange(m); r = (q + 1) % m; tri.append(np.stack([prev[q], cur[q], prev[r]], 1)); tri.append(np.stack([prev[r], cur[q], cur[r]], 1)); prev = cur
    p = Part(np.vstack(VV), np.vstack(tri), np.vstack(SS), mat, bone, name, (nu, nv)); a, b, c = p.V[p.F[0]]; 
    if np.dot(np.cross(b - a, c - a), N[0, 0]) < 0: p.F = p.F[:, ::-1]
    p.x.update(su=su[-1], sv=sv[-1], top=nu * nv, rim=np.concatenate([np.zeros(nu * nv), np.repeat([.6, 1, 1, 1], m)])); return p
def shell(net, thick=.02, rim=.01, **k):  # a plate that does not lie on the body
    class C:  # stands in for the clay
        def grad(s, P): return np.tile(k.pop('face', A(0, 0, 1)), (len(P), 1))
    return plate(C(), np.asarray(net, float), thick, 0, rim, snapit=False, **k)
def ball(c, r, n=16, m=10, mat='', bone=None, name='', sc=(1, 1, 1)):
    V = []; st = []
    for i in range(m + 1):
        t = np.pi * i / m
        for j in range(n + 1): a = 2 * np.pi * j / n; V.append(A(np.sin(t) * np.cos(a) * sc[0], np.cos(t) * sc[1], np.sin(t) * np.sin(a) * sc[2]) * r + A(*c)); st.append([t * r, j / n])
    return orient(Part(V, gridF(m + 1, n + 1), st, mat, bone, name, (m + 1, n + 1)))
def ring(R, r, n=64, m=8, flat=1., mat='', bone=None, name='', a0=0, a1=2 * np.pi):  # in the plane z = 0
    an = np.linspace(a0, a1, n + 1); V = []; st = []
    for a in an:
        for j in range(m + 1): b = 2 * np.pi * j / m; q = R + np.cos(b) * r; V.append([np.cos(a) * q, np.sin(a) * q, np.sin(b) * r * flat]); st.append([a * R, j / m])
    return orient(Part(V, gridF(n + 1, m + 1), st, mat, bone, name, (n + 1, m + 1)))
def place(p, M=None, t=(0, 0, 0)): p.V = (p.V @ np.asarray(M, float).T if M is not None else p.V) + A(*t); return orient(p) if M is not None and np.linalg.det(M) < 0 else p
def rotm(ax, a): ax = norm(np.asarray(ax, float)); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K
