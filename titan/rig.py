"""Bones to skin, and the finished model to a file."""
from paint import *
from sleeve import split
import subprocess, os
def flip(n): return n[:-1] + 'R' if n.endswith('L') else n[:-2] + 'R' + n[-1] if len(n) > 2 and n[-2] == 'L' and n[-1].isdigit() else n
def skinhalf(M, q, start, it=46, side=.13):
    """weights begin with whole muscles (`start` gives them) and melt into each other along the skin"""
    V, F = q.x['hi']; c = q.x['clay']; ix = np.clip(np.round((V - c.lo) / c.h).astype(int), 0, c.n - 1); I = c.I[ix[:, 0], ix[:, 1], ix[:, 2]]; W = np.zeros((len(V), len(M.bones)), np.float32)
    for k, n in enumerate(c.names):
        s = I == k
        if s.any():
            for b, w in start(n or c.names[1], V[s]).items(): W[np.nonzero(s)[0], M.bi[b]] += w
    W /= np.maximum(1e-6, W.sum(1, keepdims=True)); e = np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); G = sp.coo_matrix((np.ones(len(e), np.float32), (e[:, 0], e[:, 1])), (len(V),) * 2).tocsr(); G = ((G + G.T) > 0).astype(np.float32) + sp.eye(len(V), dtype=np.float32) * .5; G = sp.diags(1 / np.asarray(G.sum(1)).ravel().astype(np.float32)) @ G
    use = np.nonzero(W.sum(0) > 0)[0]; w = W[:, use]
    for _ in range(it): w = G @ w
    W[:, use] = w; _, nb = cKDTree(V).query(q.V, k=3); o = W[nb].mean(1); k = .5 + .5 * ss(0, side, q.V[:, 0]); 
    for b, i in M.bi.items():
        f = flip(b)
        if f != b and f in M.bi: x = o[:, i].copy(); o[:, i] = x * k; o[:, M.bi[f]] += x * (1 - k)
    return o / o.sum(1, keepdims=True)
def top4(W): j = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, j, 1); w[w < .012] = 0; w /= w.sum(1, keepdims=True); q = np.floor(w * 255 + .5).astype(int); q[:, 0] += 255 - q.sum(1); return j.astype(np.uint8), q.astype(np.uint8)
def welded(V, F, tol=1e-5): k = np.round(V / tol).astype(np.int64); u, inv = np.unique(k, axis=0, return_inverse=True); inv = inv.ravel(); a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; n = np.cross(b - a, c - a); S = np.zeros((len(u), 3)); [np.add.at(S, inv[F[:, i]], n) for i in range(3)]; return norm(S)[inv]
def finish(M, start, out, meta=None, lod='.55,.24,.075'):
    L = M.assemble(); P, N, Tn, U, Fx, J, Wt, F, n = [], [], [], [], [], [], [], [], 0; rng = np.random.default_rng(4); nb = len(M.bones); half_ = {}
    for q in L:
        p = q.of
        if p.x.get('free'):
            if id(p) not in half_: half_[id(p)] = skinhalf(M, p, start) if p.bone is None else np.eye(nb)[np.full(len(p.V), M.bi[p.bone])]
            W = half_[id(p)]; g = norm(p.x['clay'].grad(p.V)); g = M.wn(p, g) if M.warp else g; nn = welded(q.V, q.F); nn = norm(nn * .35 + g * (A(-1, 1, 1) if q.mir else 1) * .65)
        elif p.x.get('chain'):  # a long thing that bends along its own bones
            ch = p.x['chain']; a_ = np.clip((p.x['cf'](np.abs(p.V) * A(1, 1, 0) + p.V * A(0, 0, 1)) if 'cf' in p.x else p.x['ab'][:, 0]) * (p.x.get('cl', 1.)) + p.x.get('co', 0.), 0, 1) * (len(ch) - 1); W = np.zeros((len(p.V), nb)); i0 = np.minimum(a_.astype(int), len(ch) - 2) if len(ch) > 1 else np.zeros(len(a_), int); f0 = ss(.15, .85, a_ - i0)
            for k_, b_ in enumerate(ch): W[:, M.bi[b_]] += (i0 == k_) * (1 - f0) + (i0 + 1 == k_) * f0
            nn = welded(q.V, q.F)
        elif p.bone == 'skin':  # lies on the hide and bends with it
            b0 = half_[id(M.L[0])]; w0 = M.L[0]; sgx = np.abs(p.V[:, 0]).max() < .02; W = np.zeros((len(p.V), nb)); left = p.V[:, 0] >= -1e-9; _, nb_ = cKDTree(w0.V).query(np.abs(p.V) * A(1, 0, 0) + p.V * A(0, 1, 1), k=6); W0 = b0[nb_].mean(1); W[left] = W0[left]; Wr = np.zeros_like(W0)
            for b, i in M.bi.items(): f_ = flip(b); Wr[:, M.bi.get(f_, i) if f_ != b else (M.bi[b[:-1] + 'L'] if b.endswith('R') and b[:-1] + 'L' in M.bi else i)] = W0[:, i]
            W[~left] = Wr[~left]
            if p.mat == 'flame' or p.x.get('stiff'): W[:] = W[:max(4, p.grid[1])].mean(0)
            nn = welded(q.V, q.F)
        else:
            W = np.zeros((len(p.V), nb))
            for s in (p.bone or 'hips').split(','): b, _, w = s.partition(':'); W[:, M.bi[b]] = float(w or 1)
            nn = welded(q.V, q.F)
        if q.mir:
            W2 = np.zeros_like(W)
            for b, i in M.bi.items(): W2[:, M.bi.get(flip(b), i) if flip(b) != b else (M.bi[b[:-1] + 'L'] if b.endswith('R') and b[:-1] + 'L' in M.bi else i)] = W[:, i]
            W = W2
        ab = np.stack([p.x['cf'](np.abs(p.V) * A(1, 1, 0) + p.V * A(0, 0, 1)), np.zeros(len(p.V))], 1) if 'cf' in p.x else p.x.get('ab')
        if not p.x.get('free'): o_, q.F, nn = split(q.V, q.F, 38. if p.x.get('hard') else 62.); q.V = q.V[o_]; q.uv = q.uv[o_]; W = W[o_]; ab = None if ab is None else ab[o_]
        t, s = tangents(q.V, q.F, q.uv / [M.W, M.H], nn); f = np.zeros((len(q.V), 4)); f[:, 2] = 1
        if p.mat in ('flame', 'fur', 'hair', 'feather') or p.x.get('flex'): a = ab[:, 0]; f[:, 0] = np.clip(a, 0, 1) ** 1.4 * p.x.get('flex', 1.); f[:, 1] = (abs(hash((round(float(p.V[0, 0]), 2), round(float(p.V[0, 1]), 1), round(float(p.V[0, 2]), 1)))) % 97) / 97
        f[:, 3] = {'eye': 1, 'core': .8}.get(p.mat, .5 if p.mat == 'flame' else 0)
        P.append(q.V); N.append(nn); Tn.append(np.column_stack([t, s])); U.append(q.uv / [M.W, M.H]); Fx.append(f); J.append(W); F.append(q.F + n); n += len(q.V)
    P, N, Tn, U, Fx, W, F = map(np.vstack, (P, N, Tn, U, Fx, J, F)); a, b, c = P[F[:, 0]], P[F[:, 1]], P[F[:, 2]]; F = F[np.linalg.norm(np.cross(b - a, c - a), axis=1) > 1e-10]
    # how open every corner is to the sky, for the shine
    rc = RayMeshIntersector(trimesh.Trimesh(P, F, process=False), scale_to_box=False); occ = np.zeros(len(P))
    for _ in range(20): d = rng.normal(size=P.shape); d = norm(norm(d) + N * 1.03); occ += ~rc.intersects_any(P + N * .016, d)
    Fx[:, 2] = np.clip(occ / 20 * 1.15, 0, 1); j, w = top4(W); say('mesh', len(P), 'corners', len(F), 'triangles'); tmp = f'/tmp/tl_{M.name}'; os.makedirs(tmp, exist_ok=True); P.astype(np.float32).tofile(tmp + '/p'); np.hstack([N, U * 3]).astype(np.float32).tofile(tmp + '/a'); F.astype(np.uint32).tofile(tmp + '/i'); r = subprocess.run(['node', '/home/claude/titan/lod.mjs', tmp, lod], capture_output=True, text=True, cwd='/tmp/lod'); print(r.stdout.strip()[-300:], r.stderr.strip()[-600:]); I = [np.fromfile(f'{tmp}/i{k}', np.uint32) for k in range(3)]; rm = np.fromfile(tmp + '/r', np.uint32); keep = rm != 0xffffffff; cnt = int(keep.sum()); inv = np.zeros(cnt, int); inv[rm[keep]] = np.nonzero(keep)[0]
    P, N, Tn, U, Fx, j, w = (x[inv] for x in (P, N, Tn, U, Fx, j, w)); lo, hi = P.min(0), P.max(0); B = [[b[0], M.bi[b[1]] if b[1] else -1, *[round(float(v), 5) for v in b[2]]] for b in M.bones]; at = {}; blob = b''
    def put(k, x):
        nonlocal blob; blob += b'\0' * (-len(blob) % 4); at[k] = [len(blob), x.size]; blob += x.tobytes()
    put('p', np.round((P - lo) / (hi - lo) * 65535).astype(np.uint16)); put('n', np.column_stack([np.round(N * 127), np.zeros(len(N))]).astype(np.int8)); put('t', np.round(Tn * 127).astype(np.int8)); put('u', np.round(np.clip(U, 0, 1) * 65535).astype(np.uint16)); put('f', np.round(np.clip(Fx, 0, 1) * 255).astype(np.uint8)); put('j', j); put('w', w); [put('i' + (str(k) if k else ''), x) for k, x in enumerate(I)]
    head_ = json.dumps(dict(v=len(P), lo=lo.tolist(), hi=hi.tolist(), bones=B, at=at, **(meta or {}))).encode(); head_ += b' ' * (-(len(head_) + 4) % 4); os.makedirs(out, exist_ok=True); import gzip; open(f'{out}/{M.name}.bin', 'wb').write(gzip.compress(len(head_).to_bytes(4, 'little') + head_ + blob, 9))
    m = M.maps; a_ = np.dstack([m['rgb'][..., ::-1], m['e']]); b_ = np.dstack([m['r'], m['n'][..., 1] * .5 + .5, m['n'][..., 0] * .5 + .5, m['m']]); sv = lambda k, x: cv2.imwrite(f'{out}/{M.name}_{k}.png', np.round(np.clip(x, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 1]); sv('c', a_); sv('n', b_); say('wrote', M.name, round(len(blob) / 1e6, 2), 'MB of mesh; levels', [len(x) // 3 for x in I])
