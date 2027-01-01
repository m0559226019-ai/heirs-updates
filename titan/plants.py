"""Wild plants, modelled leaf by leaf and photographed onto one sheet: 4 x 3 pictures with their own shade."""
from sculpt import *; import cv2, view
from bake import ramp, hexc, noise
R = np.random.default_rng(12)
class Pl:
    def __init__(s): s.V, s.F, s.C, s.n = [], [], [], 0
    def add(s, V, F, C): s.V.append(V); s.F.append(np.asarray(F) + s.n); s.C.append(np.broadcast_to(C, (len(V), 3))); s.n += len(V)
    def leaf(s, P, w, c0, c1, fold=.25, n=9, tw=0., prof=(.25, .8, 1, .8, .45, 0), up=(0, 1, 0), vein=.12):
        """a leaf or petal along a line, folded on its middle, colour from root to tip"""
        Q = crom(P, n); T, U, W = frames(Q, up); u = np.linspace(0, 1, n); r = np.interp(u, np.linspace(0, 1, len(prof)), prof) * w; a = tw * u; W2 = W * np.cos(a)[:, None] + U * np.sin(a)[:, None]; U2 = np.cross(W2, T); v = np.array([-1, -.5, 0, .5, 1]); V = (Q[:, None] + W2[:, None] * (r[:, None] * v[None])[..., None] - U2[:, None] * (r[:, None] * np.abs(v)[None] * fold)[..., None]).reshape(-1, 3); c = ramp(np.repeat(u, 5), [(0, c0), (1, c1)]) ** 2.2; c *= (1 - vein * (np.tile(v, n) == 0) + .10 * np.tile(np.abs(v), n))[:, None] * R.uniform(.88, 1.12); s.add(V, gridF(n, 5), c)
    def stem(s, P, r, c0, c1, n=10): p = sweep(P, r, n=n, sides=5, cap=False); u = np.repeat(np.linspace(0, 1, n), 6); s.add(p.V, p.F, ramp(u, [(0, c0), (1, c1)]) ** 2.2)
    def ball(s, c, r, col, sc=(1, 1, 1)): p = ball(c, r, 10, 7, sc=sc); s.add(p.V, p.F, hexc(col) ** 2.2 * R.uniform(.9, 1.1))
    def flower(s, c, d, r, n, col0, col1, eye='#ffd24a', cup=.35, w=.42, er=.16, prof=(.3, .75, 1, .95, .6, .15)):
        d = norm(A(*d)); a = norm(np.cross(d, A(.3, .1, 1))); b = np.cross(d, a); o = R.uniform(0, 6)
        for i in range(n): q = o + i * 2 * np.pi / n + R.uniform(-.08, .08); e = a * np.cos(q) + b * np.sin(q); s.leaf([c + e * r * .10, c + e * r * .55 + d * r * cup * .7, c + e * r + d * r * cup * (.7 + R.uniform(-.3, .3))], r * w, col0, col1, .18, 6, prof=prof, up=d)
        if er: s.ball(c + d * r * .05, r * er, eye, (1, .7, 1))
    def shot(s, W=512, H=512, span=1.0):
        V, F, C = np.vstack(s.V), np.vstack(s.F), np.vstack(s.C); k = 2; N = vnorm(V, F); N = np.where((N * A(0, .5, 1)).sum(1, keepdims=True) < 0, -N, N); N = norm(N * .55 + A(0, 1, .5)); eye = (0, span / 2 + 3, 28.); bg = (255, 0, 255); rc = view.scene(V, F); f = np.degrees(2 * np.arctan(span / 2 / 28.2)); at = (0, span / 2 - .01, 0); im = view.look(V, F, eye, at, W * k, H * k, f, col=C, N=N, sun=(.3, .9, .5), ao=14, bg=(0, 0, 0), rc=rc, gloss=np.zeros(len(V)), flip=False); m = view.look(V, F, eye, at, W * k, H * k, f, col=np.ones_like(C) * 9, N=N, ao=0, bg=(0, 0, 0), rc=rc); a = (m.max(2) > 30).astype(np.float32); c = im.astype(np.float32); a2 = cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA); c2 = cv2.resize(c * a[..., None], (W, H), interpolation=cv2.INTER_AREA) / np.maximum(a2, 1e-3)[..., None]
        for _ in range(24): w = cv2.blur((a2 > .02).astype(np.float32), (5, 5)) if _ == 0 else w; 
        u = (a2 > .3).astype(np.float32); q = c2 * u[..., None]
        for _ in range(8): b, z = cv2.blur(q, (9, 9)), cv2.blur(u, (9, 9)); e = (u == 0) & (z > 0); q[e] = b[e] / z[e][:, None]; u[e] = 1
        return np.dstack([np.where(u[..., None] > 0, q, 60), np.clip(a2 * 1.15, 0, 1) * 255]).clip(0, 255).astype(np.uint8)
G0, G1 = '#2c5a26', '#9ccb4e'
def blades(p, n, h, c0=G0, c1=G1, w=.016, sp=.16, lean=.35):
    for _ in range(n): a = R.uniform(0, 6.28); r = R.uniform(0, sp); b = A(np.cos(a) * r, 0, np.sin(a) * r); d = A(np.cos(a), 0, np.sin(a)) * lean * R.uniform(.3, 1.3); l = h * R.uniform(.6, 1.1); p.leaf([b, b + d * l * .3 + A(0, l * .55, 0), b + d * l + A(0, l * R.uniform(.75, .98), 0)], w * R.uniform(.7, 1.3), c0, c1, .5, 8, prof=(.8, 1, .9, .7, .4, 0))
def bell():
    p = Pl(); blades(p, 14, .42)
    for k in range(5): x = (k - 2) * .13 + R.uniform(-.03, .03); z = R.uniform(-.1, .1); h = R.uniform(.72, .97); t = A(x * 1.25, h, z); p.stem([(x * .6, 0, z * .6), (x, h * .5, z), t], [.007, .006, .003], G0, '#6f9a58'); m = 13; [p.flower(A(x * .6, 0, z * .6) * (1 - q) + t * q + A(np.cos(i * 2.4), 0, np.sin(i * 2.4)) * .030 * (1.35 - q), (np.cos(i * 2.4), .35, np.sin(i * 2.4)), .052 * (1.25 - .8 * (q - .4)), 5, '#3a55d8', '#9fc4ff', '#eef4ff', .5, .46, .18) for i in range(m) for q in [.42 + .56 * i / (m - 1)]]
    return p
def daisy(c0='#f3f6ff', c1='#ffffff', eye='#ffc22e', n=9, hh=(.45, .85), r=.085, pn=11, w=.24):
    p = Pl(); blades(p, 18, .40)
    for i in range(n): x = (i - (n - 1) / 2) * .82 / n + R.uniform(-.03, .03); z = R.uniform(-.15, .15); h = R.uniform(*hh); t = A(x, h, z); p.stem([(x * .5, 0, z * .5), (x * .9, h * .55, z), t], [.006, .005, .004], G0, '#86ad54'); p.leaf([(x * .6, h * .25, z), (x * .6 + .06, h * .42, z), (x * .6 + .12, h * .44, z)], .018, G0, G1); p.flower(t, (R.uniform(-.35, .35), .7, .8), r * R.uniform(.8, 1.15), pn, c0, c1, eye, .10, w, .24)
    return p
def cosmos(): return daisy('#b14be0', '#f3b4ff', '#ffe27a', 8, (.5, .9), .10, 8, .40)
def butter(): return daisy('#ffae12', '#ffe25a', '#d8860a', 14, (.3, .72), .058, 6, .48)
def fern():
    p = Pl()
    for i in range(11): a = (i / 11) * 6.28 + R.uniform(-.2, .2); d = A(np.cos(a), 0, np.sin(a)); L = R.uniform(.36, .50); Q = crom([d * .02, d * L * .45 + A(0, L * 1.15, 0), d * L + A(0, L * 1.05, 0)], 15); p.stem(Q, .004, '#3c6a2a', '#8fbf4a', 12); s = norm(np.cross(d, (0, 1, 0))); [p.leaf([Q[j], Q[j] + (s * g + d * .45) * .10 * np.sin(np.pi * j / 15) ** .7 * .55 + A(0, .012, 0), Q[j] + (s * g + d * .55) * .11 * np.sin(np.pi * j / 15) ** .7 - A(0, .012, 0)], .017, '#2f6a2a', '#a6d650', .2, 5) for j in range(2, 15) for g in (-1, 1)]
    return p
def plume(c0='#7a8a3a', c1='#e6d79a', h0='#cfae6a', h1='#fff2c8', n=9):
    p = Pl(); blades(p, 30, .62, c0, c1, .012, .14, .5)
    for i in range(n): a = R.uniform(0, 6.28); d = A(np.cos(a), 0, np.sin(a)) * R.uniform(.05, .30); h = R.uniform(.75, .98); Q = crom([(0, 0, 0), d * .5 + A(0, h * .7, 0), d * 1.3 + A(0, h, 0)], 20); p.stem(Q, .004, c0, h0, 12); [p.leaf([Q[j], Q[j] + (norm(A(R.normal(), .8, R.normal())) + T_ * .6) * .035, Q[j] + (norm(A(R.normal(), .5, R.normal())) + T_ * 1.4) * .055], .006, h0, h1, .1, 4) for j in range(12, 20) for T_ in [norm(Q[min(19, j + 1)] - Q[j - 1])] for _ in range(7)]
    return p
def lily():
    p = Pl(); blades(p, 14, .45, '#5a3a22', '#c8904a')
    for i in range(5): x = (i - 2) * .17 + R.uniform(-.03, .03); z = R.uniform(-.1, .1); h = R.uniform(.55, .82); t = A(x, h, z); p.stem([(x * .5, 0, z * .5), (x, h * .5, z), t], .006, '#4a3a20', '#8a6a34'); [p.leaf([t, t + A(np.cos(a), .55, np.sin(a)) * .10, t + A(np.cos(a) * 1.15, .20, np.sin(a) * 1.15) * .14], .017, '#a80c14', '#ff5a3a', .3, 8) for a in np.linspace(0, 6.28, 9)[:-1]]; [p.stem([t, t + A(np.cos(a), .9, np.sin(a)) * .10, t + A(np.cos(a) * 1.3, 1.25, np.sin(a) * 1.3) * .14], .002, '#ff7a4a', '#ffd9a0', 7) for a in np.linspace(.3, 6.5, 13)[:-1]]
    return p
def agave():
    p = Pl(); [p.leaf([A(0, 0, 0), A(np.cos(a) * l * .4, l * (.55 + .3 * k), np.sin(a) * l * .4), A(np.cos(a) * l * (1 - k * .5), l * (.55 + .6 * k), np.sin(a) * l * (1 - k * .5))], .052, '#5a7a4a', '#d8e0a0', .55, 9, prof=(.8, 1, 1, .8, .45, 0)) for i in range(26) for a in [i * 2.399] for k in [i / 26] for l in [R.uniform(.42, .56)]]; h = .95; p.stem([(0, .1, 0), (.02, .6, 0), (.05, h, 0)], .008, '#8a7a3a', '#d8b060'); [p.ball(A(.02 + q * .03, .62 + q * .33, 0) + A(np.cos(i * 2.4), .1, np.sin(i * 2.4)) * .05 * (1.2 - q), .018, '#ffb040') for i in range(22) for q in [i / 21]]; return p
def frostbush():
    p = Pl()
    def br(o, d, l, k): e = o + d * l + A(0, l * .15, 0); p.stem([o, (o + e) / 2 + A(*R.normal(size=3)) * l * .06, e], [.006 * k, .005 * k, .003 * k], '#8a7a7a', '#e8ecf4', 6); 
    def grow(o, d, l, k, n):
        e = o + d * l + A(0, l * .15, 0); br(o, d, l, k)
        if n: [grow(e, norm(d + A(*R.normal(size=3)) * .55 + A(0, .25, 0)), l * R.uniform(.62, .82), k * .7, n - 1) for _ in range(3)]
        else: [p.leaf([e, e + v * .02, e + v * .045], .009, '#c8d4ea', '#ffffff', .2, 4) for _ in range(5) for v in [norm(A(*R.normal(size=3)) + A(0, .5, 0))]]
    [grow(A(0, 0, 0), norm(A(np.cos(a) * .7, 1, np.sin(a) * .7)), .26, 1.2, 3) for a in np.linspace(0, 6.28, 7)[:-1]]; return p
def iceflower(): return daisy('#5ab4f0', '#e8fbff', '#ffffff', 7, (.35, .7), .10, 6, .34)
def voidbloom():
    p = Pl(); blades(p, 16, .5, '#2a1a4a', '#8a5ad0')
    for i in range(6): x = (i - 2.5) * .15; z = R.uniform(-.1, .1); h = R.uniform(.45, .9); t = A(x * 1.15, h, z); p.stem([(x * .4, 0, z), (x, h * .6, z), t], .006, '#2a1a4a', '#7a4ac0'); p.flower(t, (0, -.8, .5), .11, 7, '#7a2ae0', '#ff9af0', '#fff0ff', -.6, .36, .28)
    return p
def reed():
    p = Pl(); blades(p, 34, .95, '#2f5a2c', '#a8cc5a', .013, .16, .16)
    for i in range(5): x = (i - 2) * .10; h = R.uniform(.72, .95); p.stem([(x * .6, 0, 0), (x, h * .6, 0), (x * 1.1, h, 0)], .005, '#4a7a34', '#a08a4a'); q = sweep([(x * 1.08, h * .80, 0), (x * 1.09, h * .88, 0), (x * 1.1, h * .97, 0)], [.018, .021, .012], n=7, sides=8); p.add(q.V, q.F, hexc('#8a4a1e') ** 2.2)
    return p
if __name__ == '__main__':
    L = [bell, daisy, cosmos, butter, fern, plume, lily, agave, frostbush, iceflower, voidbloom, reed]; T_ = [f().shot() for f in L]; im = np.vstack([np.hstack(T_[i:i + 4]) for i in range(0, 12, 4)]); cv2.imwrite('/home/claude/titan/out/plants.png', im); a = im[..., 3:] / 255.; cv2.imwrite('/tmp/pl.jpg', cv2.resize((im[..., :3] * a + (150, 120, 90) * (1 - a)).astype(np.uint8), (1200, 900), interpolation=cv2.INTER_AREA)); print(im.shape)
