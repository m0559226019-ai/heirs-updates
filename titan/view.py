"""A quick look at a model by casting rays: grey clay with soft light, or painted."""
import numpy as np, cv2, trimesh
from trimesh.ray.ray_pyembree import RayMeshIntersector
def scene(V, F): m = trimesh.Trimesh(V, F, process=False); return RayMeshIntersector(m, scale_to_box=False)
def look(V, F, eye, at, W=700, H=700, fov=30, col=None, N=None, sun=(.5, .8, .45), ao=1, bg=(236, 232, 228), rc=None, gloss=None, emi=None, flip=True):
    rc = rc or scene(V, F); eye, at = np.asarray(eye, float), np.asarray(at, float); f = at - eye; f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); t = np.tan(np.radians(fov) / 2); y, x = np.mgrid[0:H, 0:W]; d = f + ((x + .5) / W * 2 - 1)[..., None] * t * W / H * r + (1 - (y + .5) / H * 2)[..., None] * t * u; d = d.reshape(-1, 3); d /= np.linalg.norm(d, axis=1, keepdims=True); o = np.tile(eye, (len(d), 1))
    tri = rc.intersects_first(o, d); hit = tri >= 0; T = F[tri[hit]]; a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; n = np.cross(b - a, c - a); D = d[hit]; dist = ((a - o[hit]) * n).sum(1) / np.where(np.abs((D * n).sum(1)) < 1e-12, 1e-12, (D * n).sum(1)); P = o[hit] + D * dist[:, None]
    A2 = (n ** 2).sum(1) + 1e-20; w0 = (np.cross(b - P, c - P) * n).sum(1) / A2; w1 = (np.cross(c - P, a - P) * n).sum(1) / A2; w = np.stack([w0, w1, 1 - w0 - w1], 1); ng = n / np.sqrt(A2)[:, None]; nn = ng if N is None else np.einsum('ij,ijk->ik', w, N[T]); nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9; nn = np.where((nn * D).sum(1, keepdims=True) > 0, -nn, nn) if flip else nn; ng = np.where((ng * D).sum(1, keepdims=True) > 0, -ng, ng)
    S = np.asarray(sun, float); S /= np.linalg.norm(S); l = np.clip((nn * S).sum(1), 0, 1); sh = np.ones(len(P)); sel = l > 0; sh[sel] = ~rc.intersects_any(P[sel] + ng[sel] * .004, np.tile(S, (sel.sum(), 1))); occ = np.ones(len(P))
    if ao:
        rng = np.random.default_rng(1); occ[:] = 0; K = 10 if ao == 1 else ao
        for _ in range(K): v = rng.normal(size=(len(P), 3)); v /= np.linalg.norm(v, axis=1, keepdims=True); v = v + ng * 1.02; v /= np.linalg.norm(v, axis=1, keepdims=True); occ += ~rc.intersects_any(P + ng * .004, v)
        occ /= K
    base = np.full((len(P), 3), .62) if col is None else (np.einsum('ij,ijk->ik', w, col[T]) if len(col) == len(V) else col[tri[hit]]); sky = .5 + .5 * nn[:, 1]; c0 = base * (occ[:, None] * (np.outer(sky, [.42, .50, .66]) + np.outer(1 - sky, [.30, .25, .22])) + np.outer(l * sh, [1.02, .94, .82])); hv = S - D; hv /= np.linalg.norm(hv, axis=1, keepdims=True); sp = np.clip((nn * hv).sum(1), 0, 1); g = .25 if gloss is None else np.einsum('ij,ij->i', w, gloss[T]); c0 += (np.outer(sp ** 40 * sh * g, [1, .95, .85])); fr = (1 - np.clip(-(nn * D).sum(1), 0, 1)) ** 4; c0 += np.outer(fr * occ * .25, [.7, .8, 1])
    if emi is not None: c0 += np.einsum('ij,ijk->ik', w, emi[T])
    im = np.tile(np.array(bg[::-1], float) / 255, (H * W, 1)) ** 2.2; im[hit] = c0; im = im / (1 + np.maximum(0, im - .75)); im = np.clip(im, 0, 1) ** (1 / 2.2); return (im.reshape(H, W, 3)[..., ::-1] * 255).astype(np.uint8)
PAINT = dict(hide=(.30, .07, .06), belly=(.42, .16, .10), plate=(.09, .05, .06), gold=(.62, .42, .13), horn=(.72, .60, .42), flame=(.95, .33, .07), hoof=(.10, .08, .09), eye=(1.6, .9, .25), core=(1.8, .8, .2), tooth=(.85, .80, .68), ribbon=(.55, .07, .08), dark=(.05, .03, .04), stone=(.42, .40, .38), fur=(.35, .30, .27), ice=(.55, .75, .95), feather=(.35, .2, .6))
def parts(L, views, out, **k):
    V, F, C, n = [], [], [], 0
    for p in L: V.append(p.V); F.append(p.F + n); C.append(np.tile(PAINT.get(p.mat, (.5, .5, .5)), (len(p.F), 1))); n += len(p.V)
    from sculpt import vnorm
    V, F = np.vstack(V), np.vstack(F); turn(V, F, views, out, col=np.vstack(C), N=vnorm(V, F), **k); print('faces', len(F))
def turn(V, F, views, out, at=(0, 1.4, 0), dist=7, W=700, H=700, fov=30, cols=2, **k):
    rc = scene(V, F); a = [look(V, F, np.asarray(at) + dist * np.array([np.sin(y) * np.cos(p), np.sin(p), np.cos(y) * np.cos(p)]), at, W, H, fov, rc=rc, **k) for y, p in views]
    while len(a) % cols: a.append(a[0] * 0)
    cv2.imwrite(out, cv2.vconcat([cv2.hconcat(a[i:i + cols]) for i in range(0, len(a), cols)]))
