"""Fine armour and jewels for people: cut to the body they already have, worn on their own bones.  python3 gear.py NAME [-l]"""
from kit import *
import paint, gzip, struct, json, trimesh, importlib
from trimesh.ray.ray_pyembree import RayMeshIntersector
from fenix import quill
G_ = '/home/claude/work/v10/m/'
SILVER = [(0, '#23263a'), (.25, '#636a8c'), (.5, '#a4aecb'), (.75, '#dbe3f6'), (1, '#ffffff')]; GOLDEN = [(0, '#5a2a08'), (.25, '#a8641c'), (.5, '#e2a238'), (.75, '#ffd070'), (1, '#fff2c0')]; BRONZE = [(0, '#2a140c'), (.25, '#6a3a20'), (.5, '#a86a3c'), (.75, '#dca468'), (1, '#ffe4b8')]; BLACKG = [(0, '#0c0a10'), (.25, '#2a2430'), (.5, '#5a4c58'), (.75, '#b08a5c'), (1, '#ffdf9c')]; ROSEG = [(0, '#4a1c1c'), (.25, '#a05a4c'), (.5, '#e0a08c'), (.75, '#ffd4c0'), (1, '#fff4ec')]
class Person:
    def __init__(s, n):
        d = gzip.decompress(open(G_ + n + '.bin', 'rb').read()); k = struct.unpack('<I', d[:4])[0]; h = json.loads(d[4:4 + k]); b = 4 + k; g = lambda q, t: np.frombuffer(d, t, h['at'][q][1], b + h['at'][q][0]); lo, hi = A(*h['lo']), A(*h['hi']); s.V = lo + g('p', np.uint16).reshape(-1, 3) / 65535. * (hi - lo); s.F = g('i', np.uint32 if h.get('big') or len(s.V) > 65535 else np.uint16).reshape(-1, 3).astype(np.int64); J = g('j', np.uint8).reshape(-1, 4); W = g('w', np.uint8).reshape(-1, 4); s.nm = [q[0] for q in h['bones']]; s.top = J[np.arange(len(J)), W.argmax(1)]; s.kd = g('c', np.uint8).reshape(-1, 4)[:, 1] * 255 // 255 // 8 if 0 else (g('c', np.uint8).reshape(-1, 4)[:, 1] // 8)
        s.B = [(q[0], None if q[1] < 0 else h['bones'][q[1]][0], tuple(q[2:5])) for q in h['bones']]; s.J = {q[0]: A(*q[2:5]) for q in h['bones']}; s.rc = {}
    def ray(s, bones):
        k = tuple(bones)
        if k not in s.rc: ok = np.isin(s.top, [s.nm.index(b) for b in bones if b in s.nm]) & (s.kd < 2); f = s.F[ok[s.F].all(1)]; s.rc[k] = RayMeshIntersector(trimesh.Trimesh(s.V, f, process=False), scale_to_box=False)
        return s.rc[k]
class On(Sleeve):
    """a sleeve on somebody's own clothes: how far out the cloth stands at every place along the limb"""
    def __init__(s, who, P, bones, up=(1, 0, 0), reach=.30, n=60, m=64, soft=1.5, rmin=.02):
        from scipy.ndimage import gaussian_filter
        s.P = crom(A(*P), n); s.T, s.U, _ = frames(s.P, up); s.W = np.cross(s.U, s.T); s.W *= np.sign(s.W[:, 0].sum() or 1) if abs(s.W[:, 0].sum()) > 1e-3 else 1; s.n, s.m = n, m; an = np.linspace(-np.pi, np.pi, m, endpoint=False); s.an = an; d = np.cos(an)[None, :, None] * s.U[:, None] + np.sin(an)[None, :, None] * s.W[:, None]; O = (s.P[:, None] + d * reach).reshape(-1, 3); D = -d.reshape(-1, 3); loc, ir, _ = who.ray(bones).intersects_location(O, D, multiple_hits=False); r = np.full(len(O), np.nan); r[ir] = reach - np.linalg.norm(loc - O[ir], axis=1); r = np.where(r < rmin, np.nan, r).reshape(n, m); med = np.nanmedian(r, axis=1); med = np.where(np.isnan(med), np.nanmedian(r), med); r = np.where(np.isnan(r), med[:, None], r); r = np.minimum(r, med[:, None] * 1.9); s.R = gaussian_filter(r, soft, mode=('nearest', 'wrap')); s.len = np.linalg.norm(np.diff(s.P, axis=0), axis=1).sum()
class Kit_:
    """what a tailor of armour needs at hand"""
    def __init__(s, n): s.w = Person(n); s.J = s.w.J; s.L = []; s.add = put(s.L); s.rng = np.random.default_rng(sum(map(ord, n))); J = s.J; mid = lambda a, b, k: tuple(J[a] * (1 - k) + J[b] * k); s.mid = mid
    def arm(s): J = s.J; return On(s.w, [tuple(J['arL'] - A(.03, 0, 0)), s.mid('arL', 'foL', .5), tuple(J['foL'])], ['arL', 'clL', 'foL'], up=(.55, .6, 0), reach=.22)
    def fore(s): return On(s.w, [s.mid('foL', 'haL', .05), s.mid('foL', 'haL', .5), s.mid('foL', 'haL', .96)], ['foL', 'haL'], up=(.7, .5, -.2), reach=.18)
    def shin(s): J = s.J; f = J['ftL']; return On(s.w, [tuple(J['shL']), s.mid('shL', 'ftL', .5), tuple(f + A(0, .02, .01))], ['shL', 'ftL'], up=(0, 0, 1), reach=.2)
    def thigh(s): return On(s.w, [s.mid('thL', 'shL', .15), s.mid('thL', 'shL', .55), tuple(s.J['shL'])], ['thL', 'shL'], up=(.5, 0, .8), reach=.24)
    def trunk(s): J = s.J; return On(s.w, [tuple(J['hips'] + A(0, -.06, 0)), tuple(J['spine']), tuple(J['chest']), tuple(J['neck'] + A(0, -.05, 0))], ['hips', 'spine', 'chest', 'clL', 'clR'], up=(0, 0, 1), reach=.34)
    def bl(s, P, w, bn, nm, both=1, th=.24, up=(0, 1, .2), mat='plate', n=12, **x): return s.add(blade([tuple(A(*p)) for p in P], w, th, n, up, mat, bn, nm), both, **x)
    def tl(s, S, u0, u1, a, w, lift, bn, nm, both=1, mat='plate', nu=9, nv=9, tip=2.3, keel=.008, thick=.005, rim=.0035, trim=.0045, rmax=.012, gems=0, **x): return s.add(tile(S, u0, u1, a, w, lift, nu, nv, tip=tip, keel=keel, thick=thick, rim=rim, mat=mat, bone=bn, name=nm, **{k: x.pop(k) for k in ('shift', 'belly') if k in x}), both, trim=trim, rmax=rmax, gems=gems, **x)
    def gem(s, p, r, bn, both=1, sc=(1, 1.4, .6), nm='gem', mat='core'): return s.add(ball(tuple(A(*p)), r, 14, 9, mat, bn, nm, sc), both)
    def chain(s, P, w, bn, both=1, n=14, nm='chain'): return s.add(sweep([tuple(A(*p)) for p in P], [w] * len(P), n=n, sides=5, mat='gold', bone=bn, name=nm), both)
    def ribbon(s, r, d, l, w, bn, both=1, side=None, bend=(0, -.05, -.1), sw=.10, seg=14, barbs=0, nm='ribbon', mat='cloth', prof=(.55, .85, 1, .98, .9, .66, 0), flex=None):
        t = tongue(tuple(A(*r)), d, l, w, bend, side, sw, seg, .10, barbs, mat, bn, nm, s.rng, prof=prof)
        for q in (t if isinstance(t, list) else [t]): q.x['flex'] = (.55 * l if flex is None else flex)
        return s.add(t, both)
    def wingpad(s, tiers, both=1, bn='clL', nm='pauld', root=(0, 0, 0), sp=1.):
        """shoulder blades: [(height, out, back, length, width)] one sword under another"""
        a = s.J['arL'] + A(*root)
        for i, (y, rise, back_, l, w) in enumerate(tiers): o = a + A(-.02, y, .0); s.bl([o, o + A(l * .36, rise * .35, .010), o + A(l * .72, rise * .62 - .01, -back_ * .35), o + A(l, rise, -back_)], [w * .62, w, w * .78, 0], bn, f'{nm}{i}', both, .20, (-.15, .42, .9), 'plate', 14)
    def star(s, c, r, bn, both=0, n=8, k=.40, up=(0, 0, 1), mat='gold', nm='star', long=1.5):
        """a star cut from thin blades"""
        up = norm(A(*up)); e1 = norm(np.cross((0, 1, 0), up)) if abs(up[1]) < .9 else A(1, 0, 0); e2 = np.cross(up, e1)
        for i in range(n): a = i / n * 6.2832; d = e2 * np.cos(a) + e1 * np.sin(a); l = r * (long if i % (n // 4) == 0 else 1); s.bl([A(*c) + d * r * .10, A(*c) + d * l * .40, A(*c) + d * l], [r * .10, r * .20, 0], bn, nm, both, .35, tuple(up), mat, 6)
    def rays(s, O, R, n, lens, bn='head', w=.012, mats=('gold', 'crystal'), arc=None, tilt=0., rings=1, r=.0045, nm='ray'):
        M = rotm((1, 0, 0), tilt); O = A(*O); [s.add(place(ring(R * q, r * (1 if q == 1 else .6), 72, 6, 1, 'gold', bn, f'halo'), M, O), 0, rep=12) for q in ((1,) if rings == 1 else (1, .86))]
        for i in range(n):
            a = i / n * 6.2832
            if arc is not None and np.cos(a) < arc: continue
            j = i % len(lens); d = A(np.sin(a), np.cos(a), 0); l = lens[j]; s.add(place(blade([tuple(d * R * .99), tuple(d * (R + l * .42)), tuple(d * (R + l))], [w * .4, w, 0], .3, 6, (0, 0, 1), mats[0] if j else mats[1], bn, nm), M, O), 0, hard=1)
def clothbrush(P):
    def f(i, sd):
        a, b = i.ab[:, 0], i.ab[:, 1]; y = np.abs((b * 2) % 1 - .5) * 2; n = noise(i.P * 2.2, 5, 4); wv = noise(i.P * 130, 1, 1); fo = np.sin(y * 7 + n * 5) * .5 + .5; c = ramp(np.clip(.06 + .78 * a + (n - .5) * .45 + fo * .14, 0, 1), P.CL); hem = ss(.80, .87, y) * ss(.02, .08, a); gc, gr = paint.gold(i, i.P * 3); c = mixc(c, gc, hem); mt = ss(.06, .03, np.abs(((a * 9) % 1) - .5) + y * .22) * (1 - hem); c = mixc(c, gc, mt * .8); return .0012 * fo + .0004 * wv + .0012 * hem, c, .62 - .3 * hem, .92 * np.maximum(hem, mt * .8), P.__dict__.get('ce', .0) * ss(.7, 1, a) * (.5 + n)
    return f
def fitout(n, size=2048, dens={}, tint=(.24, .20, .36)):
    K = Kit_(n); importlib.import_module('gears').WEAR[n](K); P = K.P; paint.GOLD[:] = getattr(K, 'metal', GOLDEN); cb = clothbrush(P)
    def extra(k, i, sd):
        if i.mat == 'cloth': return cb(i, sd)
        f = getattr(K, 'extra', None); return f(k, i, sd) if f else None
    if '-l' in sys.argv:
        import view; q = Part(K.w.V, K.w.F, None, 'hide'); W_ = [q]
        for p in K.L: q = Part(p.V, p.F, None, p.mat); W_.append(q); p.x.get('both') and W_.append(q.mirror())
        view.PAINT.update(hide=(.13, .13, .16), plate=(.40, .34, .62), feather=(.40, .22, .70), membrane=(.5, .3, .5), crystal=(.4, .8, 1.), claw=(.05, .05, .06), bone=(.7, .64, .55), cloth=(.6, .25, .3), gold=(.8, .6, .2)); view.parts(W_, [(.45, .05), (1.5, .05), (0, .0), (2.7, .1)], f'/tmp/g_{n}.png', at=(0, 1.0, 0), dist=5.4, W=470, H=640); return
    Z = 3.; B = [(a, b, tuple(A(*q) * Z)) for a, b, q in K.w.B]
    for p in K.L:
        p.V = p.V * Z
        for k in ('trim', 'rmax'):
            if k in p.x: p.x[k] *= Z
        for k, v in list(p.x.items()):
            if k in ('border', 'lo', 'sz') and v is not None: p.x[k] = np.asarray(v) * Z
        if getattr(p, 'st', None) is not None and p.x.get('top') is not None: p.st = p.st * Z
    build('g_' + n, B, [], K.L, None, paintall(P, None, extra), dens=dict(dict(plate=1.1, gold=.9, core=1.4), **dens), size=size, tint=tint, lod='.60,.28,.10', lift=.10)
if __name__ == '__main__': fitout(sys.argv[1])
