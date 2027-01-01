import sys
from rig import *
import k2parts as KP
from k2body import *
from kirin_body import head, hp
Q = '-q' in sys.argv
hw = lambda p: tuple(hx(hp(p)[0]))
BONES = [('hips', None, (0, 2.10, -.86)), ('spine', 'hips', (0, 2.06, -.36)), ('chest', 'spine', (0, 2.06, .20)), ('neck', 'chest', (0, 2.22, .78)), ('neck1', 'neck', (0, 2.66, 1.04)), ('neck2', 'neck1', (0, 3.12, 1.10)), ('neck3', 'neck2', (0, 3.60, 1.06)), ('head', 'neck3', (0, 4.02, 1.12)), ('jaw', 'head', hw((0, 2.43, 1.04))), ('halo', 'neck1', (0, 3.42, .30))]
for s, q in (('L', 1), ('R', -1)): BONES += [(n + s, p if p in ('chest', 'hips', 'head') else p + s, (x * q, y, z)) for n, p, (x, y, z) in [('ear', 'head', hw((.150, 2.780, .965))), ('fsc', 'chest', (.12, 2.36, .30)), ('fth', 'fsc', (.235, 1.92, .54)), ('fsh', 'fth', (.268, 1.46, .16)), ('fpa', 'fsh', (.27, .82, .435)), ('fft', 'fpa', (.27, .30, .378)), ('bth', 'hips', (.15, 2.08, -.86)), ('bsh', 'bth', (.272, 1.44, -.56)), ('bpa', 'bsh', (.262, .93, -1.27)), ('bft', 'bpa', (.262, .32, -1.15))]]
for s, q in (('L', 1), ('R', -1)): BONES += [(n + s, p if p == 'hips' else p + s, (x * q, y, z)) for n, p, (x, y, z) in [('wg0', 'fsc', (.20, 2.30, .52)), ('wg1', 'fsc', (.24, 2.16, .46)), ('wg2', 'fsc', (.27, 1.98, .38)), ('hw', 'hips', (.18, 2.18, -.88))]]
BONES += [(f'tl{i}', f'tl{i - 1}' if i else 'hips', p) for i, p in enumerate([(0, 2.06, -1.10), (0, 2.16, -1.46), (0, 2.06, -1.88), (0, 1.84, -2.28), (0, 1.75, -2.74), (0, 1.93, -3.17), (0, 2.36, -3.44)])]
def start(n, V):  # which bone moves which muscle
    y, z = V[:, 1], V[:, 2]; tri = lambda c, v: [np.interp(v, c, np.eye(len(c))[i]) for i in range(len(c))]
    if n == 'trunk':
        k = ss(.56, .84, z) * ss(1.95, 2.25, y) + ss(2.55, 2.75, y); k = np.clip(k, 0, 1); a, b, c = tri([-.90, -.34, .26], z); d = tri([2.30, 2.76, 3.24, 3.72], y); return {'hips': a * (1 - k), 'spine': b * (1 - k), 'chest': c * (1 - k), 'neck': d[0] * k, 'neck1': d[1] * k, 'neck2': d[2] * k, 'neck3': d[3] * k}
    if n == 'fth': k = ss(1.82, 2.10, y); return {'fscL': k, 'fthL': 1 - k}
    if n in ('fpa', 'bpa'): k = ss(.26, .31, y); return {n + 'L': k, n[0] + 'ftL': 1 - k}
    if n == 'bth': k = ss(1.94, 2.22, y) * .8; return {'hips': k, 'bthL': 1 - k}
    if n == 'tl': L_ = [A(*b[2]) for b in BONES if b[0].startswith('tl')]; C_ = np.array([(p + q) / 2 for p, q in zip(L_, L_[1:] + [A(*TL[-1])])]); D = np.linalg.norm(V[:, None] - C_[None], axis=2); w = np.exp(-(D / .24) ** 2) + 1e-9; w /= w.sum(1, keepdims=True); k = ss(-1.0, -1.12, z); o = {f'tl{i}': w[:, i] * k for i in range(7)}; o['hips'] = 1 - k; return o
    return {n + 'L': 1.}
CR = [(0, '#2c0409'), (.22, '#5e0810'), (.48, '#a01019'), (.74, '#cf1f22'), (.90, '#ee5030'), (1, '#ff9a62')]; HD = [(0, '#1a0306'), (.3, '#3c0710'), (.6, '#6a0e16'), (.85, '#98231f'), (1, '#c84a30')]; HN = [(0, '#1a0a0a'), (.28, '#54200f'), (.52, '#a05418'), (.76, '#eaa63e'), (1, '#fff0b8')]; FL = [(0, '#74140e'), (.10, '#8c1a14'), (.20, '#d9562a'), (.34, '#f3a86a'), (.50, '#f3dcb4'), (.74, '#fcf0d4'), (1, '#fffdf2')]
def flow(P, N): y, z = P[:, 1], P[:, 2]; d = np.tile(A(0, -.1, -1.), (len(P), 1)); leg = ss(1.9, 1.5, y) * ss(.12, .20, P[:, 0]); d = d * (1 - leg)[:, None] + A(0, -1, -.25) * leg[:, None]; nk = ss(.50, .85, z) * ss(2.0, 2.3, y); return norm(d * (1 - nk)[:, None] + A(0, -1, -.1) * nk[:, None])
def brush(k, i):
    p = i.p; mt = i.mat; sd = sum(map(ord, k)) % 97
    if k == 'body':
        P = i.P; R = lambda P: np.clip(.030 - .008 * ss(1.5, .8, P[:, 1]), .018, .05) * (1.5 if Q else 1); o = list(scales(i, p, R, flow, HD, kind=dict(tilt=.34, dome=.12))); lava = noise(P, 3.1, 4, 9); v = ss(.024, .004, np.abs(lava - .5)) * ss(1.75, .8, P[:, 1]) * ss(.45, .6, noise(P, 2, 2, 4)); o[1] = mixc(o[1], hexc('#ff6a1c'), v * .85); o[4] = v * .8; return o
    if k in ('headskin', 'jawskin'):
        P = i.P; R = lambda P: np.clip(.017 + .020 * ss(1.35, 1.0, P[:, 2]), .015, .036) * (1.4 if Q else 1); o = list(scales(i, p, R, lambda P, N: np.tile(A(0, .25, -1), (len(P), 1)), HD, kind=dict(tilt=.16, dome=.10, wd=.80), cloudy=.25, edgek=.30)); lip = ss(.12, .02, np.abs(P[:, 1] - (2.36 if k == 'headskin' else 2.245)) - .012); nose = ss(1.82, 1.96, P[:, 2]); n = noise(P, 60, 3); f = np.clip(nose + lip * .55, 0, 1); o[1] = mixc(o[1], ramp(.25 + n * .45, HD), f * .85); o[0] = o[0] * (1 - f) + f * .002 * (n - .5); o[2] = o[2] * (1 - f) + f * .24
        pal = ss(.0, -.5, i.N[:, 1]) * ss(.10, .06, P[:, 0]) if k == 'headskin' else ss(.3, .7, i.N[:, 1]) * ss(.09, .05, P[:, 0]); o[1] = mixc(o[1], hexc('#3a0a12'), pal * .9); sock = np.exp(-(np.linalg.norm((P - hp((.150, 2.695, 1.268))[0]) * [1, 1.15, .8], axis=1) / .10) ** 4); o[1] = mixc(o[1], hexc('#120206'), sock * .92); o[4] = np.maximum(o[4], np.exp(-(np.linalg.norm((P - hp((.150, 2.695, 1.268))[0]) * [1, 1.6, .8], axis=1) / .11) ** 2) * .25); return o
    if mt == 'plate' and p.x.get('top'):
        big = k in ('pauldron', 'cuisse'); leafy = k.startswith('leaf'); return leafplate(i, CR, sd) if leafy else lacquer(i, CR, sd, trim=.017 if big else .012, rmax=.050 if big else .030, gems=1 if big else 0, glow=.6 if big else .35, wear=.35)
    if mt == 'plate': return bladework(i, CR, sd)
    if mt == 'bone': return ivory(i, seed=sd)
    if mt == 'horn': return horn(i, HN, seed=sd % 13, tip=.62)
    if mt == 'flame': return strands(i, FL, int(k[-1]), glow=.35, g0=.5, freq=15)
    if mt == 'gold': return goldwork(i, {'whisker': 40}.get(k, 9), sd % 11, .16 if k in ('bandwork', 'ray2') else 0)
    if mt == 'hoof': return hoof(i, seed=len(k))
    if mt == 'tooth': return tooth(i)
    if mt == 'eye': P = i.P - i.P.mean(0); q = np.linalg.norm(P * [0, 1.5, .62], axis=1) / .045; return OUT(i, 0, ramp(np.clip(q, 0, 1.2) / 1.2, [(0, '#ffffff'), (.40, '#fff0a0'), (.72, '#ffb020'), (1, '#e04a08')]), .06, 0, 1)
    if mt == 'core': a = i.ab[:, 0]; return OUT(i, 0, ramp(a, [(0, '#d8380a'), (.5, '#ff9a24'), (1, '#fff0b0')]), .15, 0, .95)
    if mt == 'hide': n = noise(i.P, 40, 3); a = i.ab[:, 0]; return OUT(i, .002 * n, ramp(np.clip(n * .5 + .15 + .4 * a, 0, 1), HD), .5, 0, 0)
    raise SystemExit('no brush for ' + k + ' ' + mt)
if __name__ == '__main__':
    S_ = 2048 if Q else 4096; M = Model('kirin', BONES, S_, S_, warp=KP.world); c = body(); H, J = head(); M.add(half(c, 7000, 'body'))
    for k_, n_, t_ in ((H, 'head', 2600), (J, 'jaw', 1000)): q = half(k_, t_, n_ + 'skin'); q.bone = n_; q.x['hd'] = 1; M.add(q)
    for p in KP.parts(c, H, J):
        if p.name in ('band', 'collar', 'halo'): p.x['rep'] = {'halo': 16}.get(p.name, 4); p.x['key'] = 'bandwork'
        if p.name == 'whisker': p.x['flex'] = 1.
        M.add(p, p.x['both'])
    say('built', len(M.L)); M.layout(dict(body=.85, headskin=1.9, jawskin=1.7, mask=2.0, brow=2., cheek=1.9, cheek2=1.7, jawg=1.6, plate=1.3, pauldron=1.7, cuisse=1.6, leaf00=2.2, bone=1.25, flame=1.1, gold=1.0, whisker=.3, bandwork=1.6, eye=2.4, core=1.2, hoof=1.5, tooth=1.5, horn=1.1, wing0=1.3), strips=6); M.raster(); M.occlusion(12 if Q else 26, 2); compose(M, brush); finish(M, start, '/home/claude/titan/out', dict(eyes=[[q * v for q, v in zip((sx, 1, 1), hw((.162, 2.700, 1.285)))] for sx in (1, -1)])); d = M.maps['rgb']; cv2.imwrite('/tmp/atlas.jpg', cv2.resize((d[..., ::-1] * 255).astype(np.uint8), (1100, 1100), interpolation=cv2.INTER_AREA), [1, 88])
