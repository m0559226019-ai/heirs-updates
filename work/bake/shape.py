# The land, drawn by hand: every hill, river, cliff and peak is placed for a reason.
# writes land.bin (heights, colours, masks) for the game and cliffs.json (where sculpted rock stands on the steep edges)
import numpy as np, json, gzip, cv2, re, numba as nb
from scipy import ndimage as ND
N = 1120; M = N + 1; S = 3500.; C = S / N; KM = 2.5; HF = 1.65
ax = -S / 2 + np.arange(M) * C; X, Z = np.meshgrid(ax, ax)          # X across, Z down (south)
ss = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
mix = lambda a, b, k: a + (b - a) * k
# the same small noises the game itself uses, so regions and roads agree with it
hs = lambda x, y: (lambda h: h - np.floor(h))(np.sin(x * 127.1 + y * 311.7) * 43758.5453)
def vn(x, y):
    i, j = np.floor(x), np.floor(y); u, v = x - i, y - j; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v)
    return mix(mix(hs(i, j), hs(i + 1, j), u), mix(hs(i, j + 1), hs(i + 1, j + 1), u), v)
fbm = lambda x, y: vn(x, y) * .55 + vn(x * 2.1 + 5, y * 2.1) * .3 + vn(x * 4.3, y * 4.3 + 9) * .15
def gn(x, y, s=0):
    i, j = np.floor(x), np.floor(y); p, q = x - i, y - j; u = p ** 3 * (p * (p * 6 - 15) + 10); v = q ** 3 * (q * (q * 6 - 15) + 10)
    def g(a, b, dx, dy): t = hs(a * 1.31 + 3.7 + s * 7.7, b * 1.17 - 8.2 + s * 3.1) * 6.2832; return np.cos(t) * dx + np.sin(t) * dy
    return mix(mix(g(i, j, p, q), g(i + 1, j, p - 1, q), u), mix(g(i, j + 1, p, q - 1), g(i + 1, j + 1, p - 1, q - 1), u), v) * 1.5
def soft(x, y, L, o=4, s=0):
    v, a, f = 0, .55, 1 / L
    for k in range(o): v = v + gn(x * f, y * f, s + k) * a; f *= 2.07; a *= .48; x, y = x * .8 + y * .6, y * .8 - x * .6
    return v
def ridged(x, y, L, o=5, s=0):
    v, a, f, q = 0, .56, 1 / L, 1
    for k in range(o): n = (1 - np.minimum(1, np.abs(gn(x * f, y * f, s + k)) * 1.25)) ** 2; v = v + n * a * q; q = np.minimum(1, n * 1.5); f *= 2.05; a *= .48; x, y = x * .8 + y * .6, y * .8 - x * .6
    return v
WX, WZ = X + soft(X, Z, 210, 3, 11) * 60, Z + soft(X, Z, 210, 3, 12) * 60   # nothing on this land is ruler straight
src = open('/home/claude/work/v10/land.js').read()
REG = {k: [float(a) * KM, float(b) * KM, *re.findall(r"#[0-9a-f]{6}", r), float(re.search(r"grass: ([.\d]+)", r)[1])] for k, a, b, r in re.findall(r"  (\w+): \{ n: '[^']+', x: (-?\d+), z: (-?\d+), (g1:.*?)\}", src)}
PL = {k: [float(a) * KM, float(b) * KM, float(r) * HF] for k, a, b, r in re.findall(r"(\w+): \{ n: '[^']+', x: (-?\d+), z: (-?\d+), r: (\d+) \}", src)}
ROADS = re.findall(r"\['(\w+)', '(\w+)'\]", src[src.index('export const ROADS'):src.index('const wts')]); RK = list(REG); ST = ['nag3', 'caravan', 'port', 'camp', 'abbey', 'lastfire']
x, z = X / KM, Z / KM; a_ = x + (fbm(x * .007 + 9, z * .007) - .5) * 190; b_ = z + (fbm(x * .007, z * .007 + 31) - .5) * 190
W = {k: np.exp(-((a_ - REG[k][0] / KM) ** 2 + (b_ - REG[k][1] / KM) ** 2) / 135 ** 2) + 1e-9 for k in RK}; tot = sum(W.values()); W = {k: W[k] / tot for k in RK}
def seg(px, pz, a, b): dx, dz = b[0] - a[0], b[1] - a[1]; t = np.clip(((px - a[0]) * dx + (pz - a[1]) * dz) / (dx * dx + dz * dz), 0, 1); return np.hypot(px - a[0] - dx * t, pz - a[1] - dz * t), t
rx, rz = X + (vn(X * .012, Z * .012) - .5) * 64, Z + (vn(X * .012 + 50, Z * .012) - .5) * 64; road = np.full((M, M), 999.)
for a, b in ROADS: road = np.minimum(road, seg(rx, rz, PL[a], PL[b])[0])
place = np.full((M, M), 9e9)
for k, (px, pz, r) in PL.items(): place = np.minimum(place, np.hypot(X - px, Z - pz) - (r or 92 * HF))

# ---------------------------------------------------------------- building stones
def bluff(cx, cz, h, r, face, long=1.35, sharp=.10):
    """a green hill that climbs gently and breaks off in a cliff on one side"""
    f = np.radians(face); u = ((WX - cx) * np.sin(f) - (WZ - cz) * np.cos(f)) / r; v = ((WX - cx) * np.cos(f) + (WZ - cz) * np.sin(f)) / (r * long)
    lip = .42 + soft(X, Z, 60, 3, 21) * .22; back = ss(-1.25, lip - .1, u); side = 1 - ss(.45, 1., np.abs(v) + soft(X, Z, 90, 2, 22) * .12); return h * back ** 1.25 * side * (1 - ss(lip, lip + sharp * 90 / r, u))
def mesa(cx, cz, h, r, steps=2, sx=1., rot=0, s=31):
    """a table of rock with ledges"""
    c, n = np.cos(rot), np.sin(rot); d = np.hypot(((X - cx) * c + (Z - cz) * n) / sx, (Z - cz) * c - (X - cx) * n) + soft(X, Z, 110, 3, s) * r * .30; o = 0
    for k in range(steps): q = r * (1 - k * .27); o = o + h / steps * (1 - ss(q, q + 7 + h / steps * .12, d))
    return o + (1 - ss(0, r, d)) * h * .05
def pillar(cx, cz, h, r, s=41): d = np.hypot(X - cx, Z - cz) + soft(X, Z, 34, 3, s) * r * .5; return h * (.86 * (1 - ss(r * .72, r * 1.10 + 4, d)) + .14 * (1 - ss(r, r * 2.1, d)))
def mountain(cx, cz, h, r, s=51, sx=1., rot=0, knee=.45):
    """one great peak: buttresses run down from the top, ravines between them"""
    c, n = np.cos(rot), np.sin(rot); dx, dz = ((WX - cx) * c + (WZ - cz) * n) / sx, (WZ - cz) * c - (WX - cx) * n; d = np.hypot(dx, dz) / r; an = np.arctan2(dz, dx); ribs = np.zeros_like(d)
    for k, a in ((5, .5), (9, .3), (17, .16)): ribs += a * np.abs(np.sin(an * k / 2 + s * k + soft(X, Z, 160, 3, s + k) * 2.4 + d * 1.1))
    d = d * (1 + (ribs - .45) * .42 * ss(.04, .35, d)); k = np.clip(1 - d, 0, 1); return h * (k ** 1.9 * (1 - knee) + k ** 1.05 * knee) * (.86 + .22 * ridged(X, Z, 190, 4, s))

H = np.zeros((M, M)); up = lambda o, k=1.: np.maximum(H, o * k)
# ---------------------------------------------------------------- the valley of dew: wide meadows, slanted bluffs, a river through the middle
V = 9 + soft(X, Z, 420, 4, 1) * 11 + soft(X, Z, 120, 2, 2) * 2.2
for q in ((170, -60, 34, 120, 205), (-175, 20, 30, 105, 150), (255, 215, 46, 150, 250), (-60, -270, 52, 165, 190), (330, -230, 74, 190, 215), (-330, 190, 38, 120, 120), (60, 430, 40, 150, 160), (-420, 480, 44, 140, 60), (330, 470, 58, 170, 300), (440, -40, 50, 140, 260)): V += bluff(*q)
# ---------------------------------------------------------------- the desert: a canyon between banded tables, dunes to the south, the star's wound
D = 15 + soft(X, Z, 380, 3, 3) * 9; dune = np.abs(np.sin(X * .0205 + Z * .006 + soft(X, Z, 260, 3, 4) * 3.1)); D += (1 - dune) ** 1.5 * 17 * ss(260, 620, Z + X * .1)
for i, q in enumerate(((880, -40, 92, 120, 3, 1.5, .4), (1120, -160, 124, 150, 4, 1.2, 1.), (760, 205, 60, 78, 2, 1., 0), (1240, 300, 84, 92, 3, 1.3, 2.), (640, -130, 78, 92, 3, 1., .9), (1290, 130, 70, 70, 2, 1.6, .2), (920, 560, 66, 84, 3, 1.4, 1.2), (1180, 760, 88, 110, 3, 1.2, .5), (700, 700, 48, 60, 2, 1., 0), (1010, 250, 44, 42, 2, 1., 0))): D += mesa(*q, s=60 + i)
cr = np.hypot(X - PL['crater'][0], Z - PL['crater'][1]); cr2 = cr * (1 + soft(X, Z, 90, 3, 70) * .16); D = mix(D, 12., 1 - ss(70, 120, cr2)); D += 46 * np.exp(-((cr2 - 128) / 24) ** 2)
# ---------------------------------------------------------------- the glass coast: white headlands over bays and islands
sea = -12 + soft(X, Z, 500, 3, 5) * 4; K = sea.copy(); isl = lambda cx, cz, a, b, rot, h: (lambda c, n: h * (1 - ss(.55, 1.05, np.hypot(((X - cx) * c + (Z - cz) * n) / a, ((Z - cz) * c - (X - cx) * n) / b) + soft(X, Z, 130, 4, 6) * .42)))(np.cos(rot), np.sin(rot))
for q in ((275, 1120, 330, 190, .25, 21), (590, 1365, 190, 150, .6, 21), (-150, 1475, 250, 170, -.2, 24), (-560, 1180, 210, 130, .5, 20), (130, 860, 420, 130, .1, 20), (820, 1120, 190, 120, -.5, 22), (-420, 1560, 130, 90, 0, 19), (980, 1480, 150, 110, .9, 22), (-900, 1480, 240, 120, .3, 21)): K = np.maximum(K, sea + isl(*q))
for q in ((640, 1410, 46, 100, 140), (-230, 1520, 50, 120, 200), (400, 1040, 30, 90, 60), (-600, 1150, 44, 100, 250), (860, 1090, 52, 90, 120), (1000, 1500, 60, 80, 160), (-940, 1500, 48, 90, 210)): K += bluff(*q)
stacks = [(430, 1270, 34, 13), (480, 1300, 48, 16), (455, 1340, 26, 10), (-20, 1290, 40, 14), (-60, 1330, 30, 11), (700, 1210, 52, 17), (-360, 1360, 44, 15), (180, 1340, 30, 10), (760, 1300, 36, 12)]
for a, b, h, r in stacks: K = np.maximum(K, sea + pillar(a, b, h + 12, r))
# ---------------------------------------------------------------- the land of the red tower: curved terraces, a forest of stone needles
t = 2.2 + ss(-500, -1500, X) * 2.6 + soft(X, Z, 420, 4, 7) * 3.4; f = np.floor(t); T_ = 12 + (f + ss(.70, .97, t - f)) * 13 + soft(X, Z, 90, 2, 8) * 1.6
for i, (a, b, h, r) in enumerate([(-1090, -60, 120, 34), (-1035, -110, 86, 26), (-1150, -130, 150, 40), (-1010, 20, 64, 20), (-1400, 300, 110, 34), (-1460, 220, 140, 40), (-1440, 400, 78, 26), (-1010, 560, 90, 32), (-960, 640, 126, 38), (-1060, 660, 70, 24), (-900, 590, 58, 20), (-760, 300, 62, 24), (-700, 560, 84, 30), (-1180, 820, 112, 40), (-1290, 760, 74, 28), (-640, 90, 70, 26), (-1420, -200, 130, 46), (-1260, 560, 96, 28), (-1540, 700, 120, 44), (-870, -140, 92, 30), (-800, -60, 58, 20)]): T_ += pillar(a, b, h, r, 80 + i)
# ---------------------------------------------------------------- the plateau of ice: the tallest peak in the land, seen from everywhere, and a frozen basin
I = 54 + soft(X, Z, 480, 4, 9) * 16; I += ss(-620, -1500, Z) * 24
for q in ((-560, -600, 470, 430, 91, 1.15, .5), (-980, -640, 300, 300, 92, 1.3, -.4), (150, -760, 250, 260, 93, 1., .3), (-620, -1380, 300, 290, 94, 1.5, .1), (330, -1180, 250, 240, 95, 1., 1.), (-1180, -1180, 330, 320, 96, 1.2, .8), (-120, -1560, 260, 260, 97, 1.5, 0)): I = np.maximum(I, 40 + mountain(*q)) if 0 else np.maximum(I, 34 + mountain(q[0], q[1], q[2], q[3], q[4], q[5], q[6]))
lk = np.hypot((X + 560) / 1.35, Z + 1080) + soft(X, Z, 120, 3, 14) * 46; I = mix(I, 58., 1 - ss(100, 190, lk))
# ---------------------------------------------------------------- the heart of the eclipse: a broken plate, black fangs leaning round the wound
cell = np.full((M, M), 9e9); c2 = cell.copy(); lift = np.zeros((M, M)); g = 150.; gi, gj = np.floor(WX / g), np.floor(WZ / g)
for i in range(-1, 2):
    for j in range(-1, 2):
        cx, cz = gi + i, gj + j; px, pz = (cx + .15 + .7 * hs(cx, cz)) * g, (cz + .15 + .7 * hs(cx + 41, cz - 7)) * g; d = np.hypot(WX - px, WZ - pz); n = d < cell; c2 = np.where(n, cell, np.minimum(c2, d)); lift = np.where(n, hs(cx + 9, cz + 3), lift); cell = np.where(n, d, cell)
E = 16 + lift * 46 - 20 * (1 - ss(5, 24, c2 - cell)) + soft(X, Z, 100, 3, 15) * 4; hx, hz = PL['heart'][:2]; hd = np.hypot(X - hx, Z - hz); E = mix(E, 20., 1 - ss(150, 230, hd))
for i in range(13):
    an = i / 13 * 6.283 + .2; rr = 262 + (i % 3) * 26; E += pillar(hx + np.cos(an) * rr, hz + np.sin(an) * rr, 92 + (i * 37 % 5) * 24, 27 + (i * 7 % 4) * 5, 120 + i)
E = np.maximum(E, 20 + mountain(1560, -700, 300, 300, 98, 1.1, .7)); E = np.maximum(E, 20 + mountain(760, -1480, 280, 290, 99, 1.4, 0))

H = W['valley'] * V + W['desert'] * D + W['coast'] * K + W['tower'] * T_ + W['frost'] * I + W['void'] * E
# the greatest peaks are not thinned where two lands meet
for q in ((-560, -600, 455, 420, 91, 1.15, .5), (150, -760, 235, 240, 93, 1., .3), (-980, -640, 290, 290, 92, 1.3, -.4), (700, -470, 205, 230, 100, 1.2, 1.1), (-700, 860, 190, 230, 101, 1.2, .5), (820, 940, 200, 220, 102, 1.3, 2.)): mm = mountain(*q); H = np.maximum(H, np.where(mm > 0, mm + 12 * np.clip(mm / 14, 0, 1) - 14 * (1 - np.clip(mm / 10, 0, 1)), -99))
# the rim of the world: one long range on three sides, the open sea on the fourth
e = np.maximum(np.maximum(np.abs(X), -Z), np.where(W['coast'] > .35, 0, Z)) + soft(X, Z, 380, 3, 16) * 130; rim = ss(1440, 1720, e) * (1 - np.clip(W['coast'] * 1.6, 0, 1)); H = np.maximum(H, H * (1 - rim) + rim * (110 + 300 * ridged(X, Z, 300, 5, 17)))

# ---------------------------------------------------------------- water: from the ice down to the lake, and on to the sea
def curve(P, n=60):
    P = np.array(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); o = []
    for i in range(1, len(Q) - 2):
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5 * ((2 * Q[i]) + (-Q[i - 1] + Q[i + 1]) * t + (2 * Q[i - 1] - 5 * Q[i] + 4 * Q[i + 1] - Q[i + 2]) * t * t + (-Q[i - 1] + 3 * Q[i] - 3 * Q[i + 1] + Q[i + 2]) * t ** 3))
    return np.array(o + [P[-1]])
def far(c):
    im = np.ones((M, M), np.uint8); cv2.polylines(im, [np.round((c + S / 2) / C * 16).astype(np.int32)], False, 0, 1, shift=4); return ND.distance_transform_edt(im) * C
RIV = [([(-130, -420), (-95, -330), (-170, -235), (-120, -130), (-140, -20), (-105, 70), (-150, 180), (-237, 330)], 11), ([(-237, 470), (-150, 600), (-190, 720), (-80, 820), (-60, 960), (-130, 1060), (-240, 1240)], 16), ([(470, -330), (420, -260), (470, -160), (400, -70), (330, 40), (200, 30), (90, -40), (-20, -60), (-120, -60)], 7)]
river = np.full((M, M), 9e9)
for c, w in RIV: river = np.minimum(river, far(curve(c)) - w + soft(X, Z, 40, 2, 18) * 4)
lake = PL['lake']; ld = np.hypot(X - lake[0], Z - lake[1]) + soft(X, Z, 170, 3, 19) * 46; lx, lz = lake[:2]
H = mix(H, np.minimum(H, 3.2 + np.maximum(0, ld - 150) * .10), 1 - ss(150, 320, ld)); H = mix(H, -10., 1 - ss(88 * HF - 52, 88 * HF + 6, ld))
# the river's own valley: meadows slope to it, then a low bank, then water
H = mix(H, np.minimum(H, 2.6 + np.maximum(0, river) * .13), 1 - ss(60, 190, river)); H = mix(H, -2.6 - .0 * H, 1 - ss(-4, 5, river))

# ---------------------------------------------------------------- towns sit low and level; roads find the easy way
B = ND.gaussian_filter(H, 26 / C)
PY = {}
for k, (px, pz, r) in PL.items():
    i, j = int((px + S / 2) / C), int((pz + S / 2) / C); y = max(4.6, float(B[j, i])); y = dict(heart=20., crater=12., nag3=11., port=5.5, light=34., isle=10.).get(k, y); PY[k] = y
    if r: d = np.hypot(X - px, Z - pz) + soft(X, Z, 60, 2, 20) * r * .25; H = mix(H, y, 1 - ss(r * 1.02, r * 1.02 + 46, d))
# every lord has level ground to fight on
rp = open('/home/claude/work/v10/rpg.js').read(); rp = rp[rp.index('const BEAST = {'):rp.index('const HOME0')]; DEN = {}
for k, g, px, pz in re.findall(r"(\w+): \{ m: '\w+', g: '(\w+)', n: '[^']*', x: (-?[\d.]+), z: (-?[\d.]+)", rp):
    px, pz = float(px) * KM, float(pz) * KM
    if max(abs(px), abs(pz)) > 1700: continue
    r = 46 if k in ('kirin', 'fenix') else 27; DEN[k] = (px, pz); i, j = int((px + S / 2) / C), int((pz + S / 2) / C); y = max(4., float(np.median(B[max(0, j - 9):j + 10, max(0, i - 9):i + 10]))); d = np.hypot(X - px, Z - pz) + soft(X, Z, 50, 2, 23) * r * .3; H = mix(H, y, (1 - ss(r, r + 42, d)) * (place > 0))
    place = np.minimum(place, d - r)
print(len(DEN), 'dens')
wr = np.exp(-(np.maximum(0, road) / 9) ** 2); base = np.maximum(H, 3.4)
for s in (34, 20): t1 = ND.gaussian_filter(base * wr, s / C) / (ND.gaussian_filter(wr, s / C) + 1e-9); base = mix(base, t1, 1 - ss(9, 60, road))
kr = (1 - ss(5, 44, road)) * ss(-4, 12, river); ford = (1 - ss(4, 10, road)) * (river < 12) * (ld > 88 * HF); H = np.where((ld < 88 * HF), H, mix(H, np.maximum(base, 2.6), kr))

H = mix(H, np.maximum(H, -.12), ford)
@nb.njit(fastmath=True)
def wear(h, keep, n, seed):
    np.random.seed(seed); M = h.shape[0]; B = [(x, y, 2.6 - np.hypot(x, y)) for y in range(-2, 3) for x in range(-2, 3) if 2.6 - np.hypot(x, y) > 0]; bw = sum([b[2] for b in B])
    for _ in range(n):
        x = 3 + np.random.random() * (M - 8); y = 3 + np.random.random() * (M - 8); dx = dy = c = 0.; v = w = 1.
        for _t in range(80):
            i, j = int(x), int(y); u, q = x - i, y - j; a, b, e, f = h[j, i], h[j, i + 1], h[j + 1, i], h[j + 1, i + 1]; gx = (b - a) * (1 - q) + (f - e) * q; gy = (e - a) * (1 - u) + (f - b) * u; z = a * (1 - u) * (1 - q) + b * u * (1 - q) + e * (1 - u) * q + f * u * q
            if z < .5: break
            dx = dx * .25 - gx * .75; dy = dy * .25 - gy * .75; l = np.hypot(dx, dy)
            if l < 1e-6: break
            dx /= l; dy /= l; X = x + dx; Y = y + dy
            if X < 3 or Y < 3 or X > M - 5 or Y > M - 5: break
            I, J = int(X), int(Y); U, Q = X - I, Y - J; Z = h[J, I] * (1 - U) * (1 - Q) + h[J, I + 1] * U * (1 - Q) + h[J + 1, I] * (1 - U) * Q + h[J + 1, I + 1] * U * Q; d = Z - z; cap = max(-d / 3.1, .02) * v * w * 7
            if c > cap or d > 0:
                m = min(d, c) if d > 0 else (c - cap) * .3; c -= m; s = keep[j, i]; h[j, i] += m * (1 - u) * (1 - q) * s; h[j, i + 1] += m * u * (1 - q) * s; h[j + 1, i] += m * (1 - u) * q * s; h[j + 1, i + 1] += m * u * q * s
            else:
                m = min((cap - c) * .30, -d); c += m
                for bx, by, g in B: h[j + by, i + bx] -= m * g / bw * keep[j + by, i + bx]
            v = np.sqrt(max(.01, v * v - d * .55)); w *= .975; x, y = X, Y
keep = np.clip(np.minimum(np.minimum(road - 9, place * .8), river + 2) / 50, 0, 1) * (1 - .75 * np.clip(W['tower'] + W['desert'] + W['coast'] + W['void'], 0, 1)) * (.25 + .75 * ss(40, 130, H)); H = H.astype(np.float64); wear(H, keep, 420000, 7)
H = np.where(H > 14, H, ND.gaussian_filter(H, .6))

# ---------------------------------------------------------------- colour: big quiet fields of it, warm where the sun lies
gz_, gx_ = np.gradient(H, C); sl = np.hypot(gx_, gz_); hx_ = lambda c: np.array([int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]) ** 2.2
G = dict(valley=('#5f9a48', '#a3c25c', '#b4aea4', 1), desert=('#d8a274', '#efcb9c', '#dc9a74', .08), coast=('#6ba866', '#b2cc78', '#c4cccb', .75), tower=('#b08a48', '#d9b566', '#cc8068', .8), frost=('#b9cfe2', '#e6eff7', '#8fa8c2', .05), void=('#5c4a86', '#8268b2', '#54406f', .3))
n = np.clip(.5 + soft(X, Z, 260, 4, 24) * .9, 0, 1); n2 = soft(X, Z, 48, 3, 25); col = np.zeros((M, M, 3)); rk = col.copy(); gr = np.zeros((M, M))
for k in RK: a, b, r, q = G[k]; w = W[k][..., None]; col += w * mix(hx_(a), hx_(b), np.clip(n + n2 * .25, 0, 1)[..., None]); rk += w * hx_(r); gr += W[k] * q
snow = ss(165, 215, H + n2 * 40) * (1 - W['desert'] - W['void'] * .8 - W['tower'] * .6).clip(0, 1); col = mix(col, hx_('#eef4fb'), snow[..., None]); rk = mix(rk, hx_('#a4b4c8'), (snow * .6)[..., None])
# hollows are deeper green, crests lighter
cur = ND.gaussian_filter(H, 10) - H; col *= (1 - np.clip(cur / 26, -.16, .20))[..., None]
rock = ss(.66, 1.08, sl); sh = (1 - ss(.5, 2.7, H + n2)) * (1 - ss(.5, .9, sl)); rd = 1 - ss(2.6, 7, road); vil = np.zeros((M, M)); pav = vil.copy()
for q in ST: d = np.hypot(X - PL[q][0], Z - PL[q][1]) / PL[q][2]; vil = np.maximum(vil, 1 - ss(.45, .85, d)); pav = np.maximum(pav, 1 - ss(.40, .66, d))
pt = ss(.42, .62, fbm(X * .09 + 3, Z * .09)); tr = np.maximum(np.maximum(rd, vil * (.35 + .65 * (1 - pt))), pav * .95) * (1 - sh); col = mix(col, hx_('#ecd8a8'), (sh * .92)[..., None])
oc = np.maximum(0, ND.gaussian_filter(H, 5) - H); ao = np.clip(1 - oc / 9 * .42, .42, 1)
PATHK = dict(valley=.16, desert=.42, coast=.25, tower=.40, frost=.40, void=.92); pk = sum(W[k] * PATHK[k] for k in RK); u8 = lambda v: np.clip(np.round(v * 255), 0, 255).astype(np.uint8); g_ = lambda v: np.clip(v, 0, 1) ** .4545
Dc = np.dstack([u8(g_(col)), u8(ao)]); Dr = np.dstack([u8(g_(rk)), u8(pk)]); Dw = np.dstack([u8(tr), u8(np.clip(W['desert'] * 1.5 - .25 + sh * 1.2, 0, 1)), u8(np.clip(np.maximum(W['frost'] * 1.6 - .3, snow), 0, 1)), u8(pav)])
am = u8(np.clip(gr * (1 - rock * 1.4) * (1 - sh * 1.5) * (1 - rd * .96) * (1 - vil * (.96 - .80 * pt * (1 - pav))) * (1 - snow) * (.78 + n), 0, 1) * (H > .6)); reg = np.argmax(np.stack([W[k] for k in RK]), 0).astype(np.uint8)
y = np.zeros(64, np.float32)
for i, k in enumerate(PL): y[i] = PY[k] if k != 'lake' else -10
open('/home/claude/work/v10/m/land.bin', 'wb').write(gzip.compress(H.astype(np.float32).tobytes() + Dc.tobytes() + Dr.tobytes() + Dw.tobytes() + am.tobytes() + reg.tobytes() + y.tobytes(), 9))
np.savez('/tmp/shape.npz', H=H, sl=sl, road=road, place=place, river=river, ld=ld, reg=reg, rock=rock)
# ---------------------------------------------------------------- a picture from above
im = mix(col, rk, rock[..., None]); im = g_(mix(im, hx_('#d8b47c'), (tr * .7)[..., None])); L = np.clip(.95 - (gx_ + gz_) * .38, .35, 1.4); im = im * L[..., None]; w = H < 0; dp = np.clip(-H / 12, 0, 1)[..., None]; im = np.where(w[..., None], mix(np.array([.42, .74, .78]), np.array([.13, .38, .58]), dp), im); im = (np.clip(im, 0, 1) * 255).astype(np.uint8)[..., ::-1].copy()
for k, (px, pz, r) in PL.items(): cv2.circle(im, (int((px + S / 2) / C), int((pz + S / 2) / C)), 5, (40, 40, 230), 2)
cv2.imwrite('/tmp/map.jpg', im); print('heights', H.min().round(1), H.max().round(1), {k: round(v, 1) for k, v in PY.items()}); print('steep', (sl > 1.1).mean().round(3), 'road slope', np.percentile(sl[road < 3], [50, 95, 99.5]).round(2))
