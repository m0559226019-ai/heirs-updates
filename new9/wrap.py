"""Unrolling cloth into clean rectangles, so patterns keep one scale and every garment gets the pixels it needs."""
from kit9 import *
from wear import *
import wear, vb
from kit2 import Zones, torso, legs, arms
def split(p, d):  # cut along d = 0 and keep both sides, their edges apart
    return p.clip(d), p.clip(-d)
def roll_torso(p, yc, Rm=.17, zc=0., front=True):  # u: angle from the front (seam at the back) or from the back; v: height, bending over the shoulders
    a, b = split(p, p.v[:, 0].astype(float) + 1e-7); out = []
    for q, s in ((a, 1), (b, -1)):
        r = np.hypot(q.v[:, 0], q.v[:, 2] - zc); an = np.abs(np.arctan2(np.abs(q.v[:, 0]) + 1e-9, (q.v[:, 2] - zc) * (1 if front else -1))) / np.pi; y = q.v[:, 1]; e = np.arctan2(np.maximum(y - yc, 0), np.maximum(r, .02)); v = np.where(y > yc, yc + Rm * e, y); q.uv = np.stack([.5 + s * an * .5, -v], 1).astype(F); out.append(q)
    return join(out)
def roll_limb(p, L, seam=np.pi):  # round an arm or a leg; the seam on the inner side
    r = p.v - L.A; f = r @ L.f; a, b = split(p, f + 1e-7); out = []
    for q, s in ((a, 1), (b, -1)): r = q.v - L.A; an = np.abs(np.arctan2(np.abs(r @ L.f) + 1e-9, r @ L.o)); q.uv = np.stack([.5 + s * an / (2 * np.pi), r @ L.d], 1).astype(F); q.f['t'] = (r @ L.d).astype(F); q.f['an'] = (s * an).astype(F); out.append(q)
    return join(out)
def kasab(i, S, e, w, ground, gold='#e0ac50', dot='#a82c3e', q=.026):  # a woven border between two gold lines: eight-petalled stars and lozenges
    i.put(ss(w + .0007, w - .0007, e), ground); i.put(ss(.0050, .0040, e) + band(e - .0082, .0009) + band(e - w + .0010, .0016) + band(e - w + .0058, .0007), gold, 1); m = w / 2 + .001; x = (S / q) % 1 - .5; y = (e - m) / q; r = np.hypot(x, y); a = np.arctan2(y, x); g = np.abs(y) * q < w / 2 - .007
    i.put(ss(.03, -.03, r - .36 * (.60 + .40 * np.abs(((a / (np.pi / 4)) % 1) * 2 - 1))) * g, gold, 1); i.put(ss(.03, -.03, r - .13) * g, dot); x2 = ((S / q + .5) % 1) - .5; i.put(ss(.17, .11, np.abs(x2) * 1.7 + np.abs(y)) * g, gold, 1); return i
def chart(i, x, y, R, k=1., gold='#e0ac50', glow='#59f0dc', core=1):  # a star chart: rings, ticks, an octagram, and the broken star in its heart
    r = np.hypot(x, y) / R; a = np.arctan2(y, x); w = .0011 / R; ln = lambda d, t=1.: ss(w * t * 1.35, w * t * .5, np.abs(d)); g = ln(r - 1, 2.6) + ln(r - .93, .9) + ln(r - .70, 1.5) + ln(r - .655, .7); tick = np.abs(((a / (2 * np.pi) * 72) % 1) - .5) / 72 * 2 * np.pi * r; g = g + ss(w * 1.2, w * .4, tick) * (r > .93) * (r < 1.) + ss(w * 1.9, w * .7, np.abs(((a / (2 * np.pi) * 8 + .5) % 1) - .5) / 8 * 2 * np.pi * r) * (r > .70) * (r < .93); t = np.pi / 8
    for kk, sh in ((3, 0), (2, t)): d = r * np.cos(((a + sh) % (2 * t)) - t) - .655 * np.cos(np.pi * kk / 8); g = g + ln(d, 1.2) * (r < .655)
    i.put(g * k, gold, 1)
    if core: s8 = starN(x, y, R * .34, 8, .48); i.put(ss(.0012, -.0012, s8) * k, '#ffe2a0', 1); i.put(ss(.0012, -.0012, starN(x, y, R * .20, 4, .26)) * k, glow, 0, 1.)
    return i
def fold(i, f, k=.34, hi=.16, seed=0, wr=None):  # borrowed painter's folds plus a few long ones of our own
    return shade(i, f, k, hi)
def drape(U, V, n, ph=0., pw=1.):  # soft vertical folds of hanging cloth: -1 hollow .. 1 ridge
    return np.sin(U * np.pi * 2 * n + ph + .7 * np.sin(V * 2.6 + ph)) * ss(.0, .35, V)**pw
