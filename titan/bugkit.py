"""armoured things on many legs"""
from kit import *
HX = lambda t=1.: np.array([[t, 0], [t * .55, .62], [0, 1], [-t * .45, .62], [-t * .7, 0], [-t * .45, -.62], [0, -1], [t * .55, -.62]])
def seg_(P, w, bone, name, mat='plate', n=10, th=.6, up=(0, 1, 0), hard=1, **x): p = sweep([tuple(q) for q in P], w, HX(th), n=n, up=up, mat=mat, bone=bone, name=name); p.x.update(hard=hard, **x); return p
def leg(add, i, hip, knee, foot, w, spikes=2, mat='plate', name='leg'):
    h, k, f = A(*hip), A(*knee), A(*foot); d1, d2 = norm(k - h), norm(f - k); up1 = norm(np.cross(np.cross(d1, (0, 1, 0)), d1)); L1, L2 = np.linalg.norm(k - h), np.linalg.norm(f - k); bn, bm = f'l{i}L', f'm{i}L'
    add(seg_([h, h + d1 * L1 * .35 + up1 * L1 * .07, h + d1 * L1 * .8 + up1 * L1 * .05, k + d1 * w * .5], [w * .62, w, w * .82, w * .55], bn, name + 'a', mat, up=tuple(up1)), 1); add(blade([tuple(k - d1 * w * 1.6 + up1 * w * .7), tuple(k + up1 * w * 1.1), tuple(k + d1 * w * 2.0 + up1 * w * 1.9)], [w * .42, w * .66, 0], .5, 7, tuple(np.cross(d1, up1)), mat, bn, name + 'k'), 1)
    o = norm(np.cross(np.cross(d2, (h - k)), d2)) * -1; add(seg_([k - d2 * w * .3, k + d2 * L2 * .28 + o * L2 * .05, k + d2 * L2 * .68 + o * L2 * .03, f], [w * .55, w * .78, w * .42, 0], bm, name + 'b', mat, 11, up=tuple(o)), 1)
    for s in range(spikes): t = .25 + .28 * s; q = k + d2 * L2 * t + o * w * .4; add(blade([tuple(q), tuple(q + o * w * .9 + d2 * w * .9), tuple(q + o * w * 1.5 + d2 * w * 2.4)], [w * .3, w * .3, 0], .5, 5, tuple(np.cross(d2, o)), 'horn', bm, name + 's'), 1)
def bugbones(L, body, extra=()):
    B = list(body)
    for i, (h, k, f, par) in enumerate(L):
        for s, q in (('L', 1), ('R', -1)): B += [(f'l{i}{s}', par, tuple(A(*h) * A(q, 1, 1))), (f'm{i}{s}', f'l{i}{s}', tuple(A(*k) * A(q, 1, 1)))]
    return B + list(extra)
def feet(L): return dict(feet=[[list(map(float, f)), i] for i, (h, k, f, p) in enumerate(L)])
